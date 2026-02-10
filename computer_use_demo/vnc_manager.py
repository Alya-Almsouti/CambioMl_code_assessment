"""
VNC Manager for shared VNC display across all sessions.

All sessions share a single VNC display.
"""

import os
from typing import Optional


class VNCConnectionInfo:
    """VNC connection information for the shared display"""
    
    def __init__(self):
        # Use environment variables or defaults matching Streamlit setup
        self.display = os.getenv("DISPLAY", ":1")
        self.vnc_port = int(os.getenv("VNC_PORT", "5900"))
        self.novnc_port = int(os.getenv("NOVNC_PORT", "6080"))
        self.width = int(os.getenv("WIDTH", "1024"))
        self.height = int(os.getenv("HEIGHT", "768"))
    
    @property
    def display_env(self) -> str:
        """Get DISPLAY environment variable value"""
        return self.display
    
    @property
    def vnc_url(self) -> str:
        """Get direct VNC connection URL"""
        return f"vnc://localhost:{self.vnc_port}"
    
    @property
    def novnc_url(self) -> str:
        """Get noVNC web viewer URL"""
        return f"http://localhost:{self.novnc_port}/vnc.html?autoconnect=true&resize=scale"


# Global VNC connection info
_vnc_info: Optional[VNCConnectionInfo] = None


def get_vnc_info() -> VNCConnectionInfo:
    """
    Get the shared VNC connection information.
    
    All sessions use the same VNC display.
    The VNC server should already be running (started by Docker or manually).
    """
    global _vnc_info
    if _vnc_info is None:
        _vnc_info = VNCConnectionInfo()
    return _vnc_info
