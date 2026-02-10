"""
FastAPI backend for computer use demo with database persistence
Start with: uvicorn computer_use_demo.fastapi_app:app --reload
"""

import asyncio
import os
import sys
import uuid
from datetime import datetime
from typing import Any, Dict, List, Optional

from fastapi import Depends, FastAPI, HTTPException, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy.orm import Session as DBSession

from computer_use_demo.database import Message, Session, ToolExecution, get_db, init_db
from computer_use_demo.encryption import decrypt_api_key, encrypt_api_key
from computer_use_demo.loop import APIProvider, sampling_loop
from computer_use_demo.streamlit import MODEL_TO_MODEL_CONF, PROVIDER_TO_DEFAULT_MODEL_NAME
from computer_use_demo.tools import ToolResult
from computer_use_demo.vnc_manager import get_vnc_info

# Helper for immediate logging
def log(msg):
    """Print to both stdout and stderr for immediate visibility in Docker logs"""
    print(msg, file=sys.stdout, flush=True)
    print(msg, file=sys.stderr, flush=True)

# Initialize database
init_db()

app = FastAPI(title="Computer Use Demo API", version="1.0.0")

# Log on startup
@app.on_event("startup")
async def startup_event():
    log("[STARTUP] ========================================")
    log("[STARTUP] FastAPI Computer Use Demo Starting")
    log("[STARTUP] ========================================")
    log(f"[STARTUP] WebSocket endpoint: /sessions/{{session_id}}/stream")
    log(f"[STARTUP] API docs: /docs")
    log("[STARTUP] ========================================")

# CORS middleware for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class SessionCreate(BaseModel):
    api_key: Optional[str] = None
    provider: str = "anthropic"
    model: Optional[str] = None
    custom_system_prompt: Optional[str] = ""
    only_n_most_recent_images: Optional[int] = 3
    output_tokens: Optional[int] = None
    thinking_budget: Optional[int] = None
    token_efficient_tools_beta: Optional[bool] = False


class SessionResponse(BaseModel):
    session_id: str
    provider: str
    model: str
    tool_version: str
    max_output_tokens: int
    output_tokens: int
    has_thinking: bool
    created_at: str
    vnc_url: Optional[str] = None
    novnc_url: Optional[str] = None
    display: Optional[str] = None


class SessionUpdate(BaseModel):
    custom_system_prompt: Optional[str] = None
    only_n_most_recent_images: Optional[int] = None
    output_tokens: Optional[int] = None
    thinking_budget: Optional[int] = None
    token_efficient_tools_beta: Optional[bool] = None


class MessageCreate(BaseModel):
    content: str


class MessageResponse(BaseModel):
    message_id: int
    session_id: str
    role: str
    content: Any
    created_at: str


class MessagesListResponse(BaseModel):
    session_id: str
    messages: List[Dict[str, Any]]
    total: int


@app.get("/")
def read_root():
    return {
        "message": "Computer Use Demo API",
        "version": "1.0.0",
        "docs": "/docs",
        "endpoints": {
            "sessions": "POST /sessions",
            "get_session": "GET /sessions/{session_id}",
            "update_session": "PUT /sessions/{session_id}",
            "delete_session": "DELETE /sessions/{session_id}",
            "websocket": "WS /sessions/{session_id}/ws",
        }
    }


@app.get("/sessions")
def list_sessions(db: DBSession = Depends(get_db)):
    """Get all sessions ordered by last activity"""
    log("GET ALL SESSIONS ")
    sessions = db.query(Session).filter(Session.is_active == True).order_by(Session.last_activity.desc()).all()
    
    result = []
    for session in sessions:
        # Get first user message as preview
        first_message = db.query(Message).filter(
            Message.session_id == session.id,
            Message.role == "user"
        ).first()
        
        preview = "New session"
        if first_message and isinstance(first_message.content, list) and len(first_message.content) > 0:
            text = first_message.content[0].get("text", "").strip()
            if text:  # Only use if not empty
                preview = text[:50]
        
        result.append({
            "session_id": session.id,
            "created_at": session.created_at.isoformat(),
            "last_activity": session.last_activity.isoformat(),
            "preview": preview
        })
    
    return result


@app.get("/sessions/{session_id}/messages")
def get_session_messages(session_id: str, db: DBSession = Depends(get_db)):
    """Get all messages for a session"""
    session = db.query(Session).filter(Session.id == session_id).first()
    
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
    
    messages = db.query(Message).filter(Message.session_id == session_id).order_by(Message.created_at).all()
    
    return {
        "session_id": session_id,
        "messages": [
            {
                "role": msg.role,
                "content": msg.content,
                "created_at": msg.created_at.isoformat()
            }
            for msg in messages
        ]
    }


@app.post("/sessions", response_model=SessionResponse)
async def create_session(
    session_data: SessionCreate, 
    db: DBSession = Depends(get_db)
):
    """Create a new session with database persistence"""
    session_id = str(uuid.uuid4())
    
    # Get API key
    api_key = session_data.api_key or os.getenv("ANTHROPIC_API_KEY", "")
    api_key = encrypt_api_key(api_key)
    
    # Validate provider
    try:
        provider = APIProvider(session_data.provider)
    except ValueError:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid provider. Must be one of: {[p.value for p in APIProvider]}"
        )
    
    # Set default model
    model = session_data.model or PROVIDER_TO_DEFAULT_MODEL_NAME[provider]
    
    # Get model configuration
    model_conf = MODEL_TO_MODEL_CONF.get(model)
    if not model_conf:
        raise HTTPException(status_code=400, detail=f"Unknown model: {model}")
    
    # Validate API key for Anthropic
    if provider == APIProvider.ANTHROPIC and not api_key:
        raise HTTPException(
            status_code=400,
            detail="API key is required for Anthropic provider"
        )
    
    # Set output tokens
    output_tokens = session_data.output_tokens or model_conf.default_output_tokens
    thinking_budget = session_data.thinking_budget or (output_tokens // 2 if model_conf.has_thinking else None)
    
    # Get shared VNC info
    vnc_info = get_vnc_info()
    
    # Create session in database
    db_session = Session(
        id=session_id,
        api_key=api_key,
        provider=provider.value,
        model=model,
        tool_version=model_conf.tool_version,
        custom_system_prompt=session_data.custom_system_prompt or "",
        only_n_most_recent_images=session_data.only_n_most_recent_images or 3,
        output_tokens=output_tokens,
        thinking_budget=thinking_budget,
        token_efficient_tools_beta=session_data.token_efficient_tools_beta or False,
    )
    
    db.add(db_session)
    db.commit()
    db.refresh(db_session)
    
    return SessionResponse(
        session_id=db_session.id,
        provider=db_session.provider,
        model=db_session.model,
        tool_version=db_session.tool_version,
        max_output_tokens=model_conf.max_output_tokens,
        output_tokens=db_session.output_tokens,
        has_thinking=model_conf.has_thinking,
        created_at=db_session.created_at.isoformat(),
        vnc_url=vnc_info.vnc_url,
        novnc_url=vnc_info.novnc_url,
        display=vnc_info.display_env,
    )


@app.get("/sessions/{session_id}")
def get_session(session_id: str, db: DBSession = Depends(get_db)):
    """Get session details (without exposing API key)"""
    session = db.query(Session).filter(Session.id == session_id).first()
    
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
    
    model_conf = MODEL_TO_MODEL_CONF.get(session.model)
    
    return {
        "session_id": session.id,
        "provider": session.provider,
        "model": session.model,
        "tool_version": session.tool_version,
        "custom_system_prompt": session.custom_system_prompt,
        "only_n_most_recent_images": session.only_n_most_recent_images,
        "output_tokens": session.output_tokens,
        "thinking_budget": session.thinking_budget,
        "token_efficient_tools_beta": session.token_efficient_tools_beta,
        "max_output_tokens": model_conf.max_output_tokens if model_conf else None,
        "has_thinking": model_conf.has_thinking if model_conf else False,
        "created_at": session.created_at.isoformat(),
        "last_activity": session.last_activity.isoformat(),
        "is_active": session.is_active,
    }


# @app.get("/sessions/{session_id}/vnc")
# async def get_vnc_details(session_id: str, db: DBSession = Depends(get_db)):
#     """
#     Get VNC connection details (shared across all sessions)
    
#     Returns VNC connection information for the shared display
#     """
#     session = db.query(Session).filter(Session.id == session_id).first()
    
#     if not session:
#         raise HTTPException(status_code=404, detail="Session not found")
    
#     vnc_info = get_vnc_info()
    
#     return {
#         "session_id": session_id,
#         "display": vnc_info.display_env,
#         "vnc_port": vnc_info.vnc_port,
#         "vnc_url": vnc_info.vnc_url,
#         "novnc_url": vnc_info.novnc_url,
#         "width": vnc_info.width,
#         "height": vnc_info.height,
#         "note": "VNC display is shared across all sessions"
#     }


# @app.post("/sessions/{session_id}/vnc/reconnect")
# async def reconnect_vnc(session_id: str, db: DBSession = Depends(get_db)):
#     """
#     Get VNC reconnection info (VNC is shared, no per-session restart needed)
#     """
#     session = db.query(Session).filter(Session.id == session_id).first()
    
#     if not session:
#         raise HTTPException(status_code=404, detail="Session not found")
    
#     vnc_info = get_vnc_info()
    
#     return {
#         "message": "VNC connection info retrieved (shared display)",
#         "vnc_url": vnc_info.vnc_url,
#         "novnc_url": vnc_info.novnc_url,
#     }


@app.delete("/sessions/{session_id}")
async def delete_session(session_id: str, db: DBSession = Depends(get_db)):
    """Delete a session (VNC is shared, no cleanup needed)"""
    session = db.query(Session).filter(Session.id == session_id).first()
    
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
    
    session.is_active = False
    db.commit()
    
    return {"message": "Session deleted successfully"}


@app.websocket("/sessions/{session_id}/stream")
async def websocket_stream(websocket: WebSocket, session_id: str):
    """WebSocket endpoint for real-time streaming"""
    
    try:
        await websocket.accept()
        log(f'[WEBSOCKET] Connection accepted for session: {session_id}')
    except Exception as e:
        log(f'[WEBSOCKET] Failed to accept connection: {e}')
        raise
    
    # Get database session
    db = next(get_db())
    
    try:
        session = db.query(Session).filter(Session.id == session_id).first()
        if not session:
            log(f'[WEBSOCKET] Session not found in DB: {session_id}')
            await websocket.send_json({"type": "error", "message": "Session not found"})
            await websocket.close()
            return
        
        await websocket.send_json({"type": "connected", "session_id": session_id})
        
        while True:
            # Receive message from client
            log(f'[WEBSOCKET] Waiting for message from client...')
            data = await websocket.receive_json()
            if data.get("type") == "message":
                content = data.get("content", "")
                
                # Save user message
                user_message = Message(
                    session_id=session_id,
                    role="user",
                    content=[{"type": "text", "text": content}]
                )
                db.add(user_message)
                db.commit()
                
                await websocket.send_json({
                    "type": "message_received",
                    "content": content
                })
                
                # Get conversation history
                messages = db.query(Message).filter(Message.session_id == session_id).order_by(Message.created_at).all()
                conversation = []
                for msg in messages:
                    conversation.append({
                        "role": msg.role,
                        "content": msg.content
                    })
                
                # Callbacks for streaming
                def output_callback(content):
                    asyncio.create_task(websocket.send_json({
                        "type": "agent_output",
                        "content": content
                    }))
                
                def tool_output_callback(result: ToolResult, tool_id: str):
                    asyncio.create_task(websocket.send_json({
                        "type": "tool_result",
                        "tool_id": tool_id,
                        "output": result.output,
                        "error": result.error,
                        "has_image": bool(result.base64_image),
                        "base64_image": result.base64_image
                    }))
                    
                    # Save to database
                    tool_exec = ToolExecution(
                        session_id=session_id,
                        tool_use_id=tool_id,
                        tool_name="unknown",
                        output=result.output,
                        error=result.error,
                        base64_image=result.base64_image,
                        system=result.system
                    )
                    db.add(tool_exec)
                    db.commit()
                
                def api_response_callback(request, response, error):
                    pass
                
                # Run agent loop
                try:
                    await websocket.send_json({"type": "processing_start"})
                    log(f'[WEBSOCKET] going to sampling loop with {len(conversation)} messages')
                    
                    # Store the original conversation length
                    original_length = len(conversation)
                    
                    updated_messages = await sampling_loop(
                        model=session.model,
                        provider=APIProvider(session.provider),
                        system_prompt_suffix=session.custom_system_prompt,
                        messages=conversation,
                        output_callback=output_callback,
                        tool_output_callback=tool_output_callback,
                        api_response_callback=api_response_callback,
                        api_key=decrypt_api_key(session.api_key),
                        only_n_most_recent_images=session.only_n_most_recent_images,
                        max_tokens=session.output_tokens,
                        tool_version=session.tool_version,
                        thinking_budget=session.thinking_budget,
                        token_efficient_tools_beta=session.token_efficient_tools_beta,
                    )
                    
                    log(f'[WEBSOCKET] Agent loop completed, got {len(updated_messages)} messages')
                    
                    # Save new messages (only the ones added by the agent)
                    new_messages = updated_messages[original_length:]
                    log(f'[WEBSOCKET] Saving {len(new_messages)} new messages')
                    
                    for msg in new_messages:
                        db_msg = Message(
                            session_id=session_id,
                            role=msg["role"],
                            content=msg["content"]
                        )
                        db.add(db_msg)
                    
                    session.last_activity = datetime.utcnow()
                    db.commit()
                    log(f'[WEBSOCKET] Messages saved to DB')
                    
                    await websocket.send_json({"type": "processing_complete"})
                    log(f'[WEBSOCKET] Sent processing_complete')
                    
                except Exception as e:
                    log(f'[WEBSOCKET] Error in agent loop: {e}')
                    await websocket.send_json({
                        "type": "error",
                        "message": str(e)
                    })
            
    except WebSocketDisconnect:
        log(f'[WEBSOCKET] Client disconnected: {session_id}')
    except Exception as e:
        log(f'[WEBSOCKET] Unexpected error: {e}')
        try:
            await websocket.send_json({"type": "error", "message": str(e)})
        except:
            pass
    finally:
        log(f'[WEBSOCKET] Cleaning up connection for: {session_id}')
        db.close()

if __name__ == "__main__":
    import uvicorn
    log('[STARTUP] Starting FastAPI server on 0.0.0.0:8000')
    log('[WEBSOCKET] WebSocket endpoint available at: /sessions/{session_id}/stream')
    uvicorn.run(app, host="0.0.0.0", port=8000)


