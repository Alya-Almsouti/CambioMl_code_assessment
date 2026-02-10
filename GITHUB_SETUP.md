# GitHub Setup Guide

## Step 1: Create a Private GitHub Repository

1. Go to https://github.com/new
2. Fill in the details:
   - **Repository name**: `computer-use-demo` (or your preferred name)
   - **Description**: "Web-based interface for Claude's computer use with persistent chat history"
   - **Visibility**: Select **Private**
   - **DO NOT** initialize with README, .gitignore, or license (we already have these)
3. Click "Create repository"

## Step 2: Initialize Git (If Not Already Done)

```bash
# Check if git is already initialized
git status

# If not initialized, run:
git init
```

## Step 3: Verify .gitignore

Make sure these files are in `.gitignore`:

```
.venv
.ruff_cache
__pycache__
.pytest_cache
computer_use_demo.db
.encryption_key
*.pyc
.DS_Store
```

## Step 4: Add Files to Git

```bash
# Add all files
git add .

# Check what will be committed (verify no sensitive files)
git status

# Make sure these are NOT being committed:
# - computer_use_demo.db
# - .encryption_key
# - __pycache__/
# - .venv/

# If any sensitive files appear, add them to .gitignore and run:
git reset
git add .
```

## Step 5: Create Initial Commit

```bash
git commit -m "Initial commit: FastAPI + Frontend computer use demo

Features:
- FastAPI backend with WebSocket support
- Persistent chat history with SQLite
- Session management (create, load, delete)
- VNC desktop integration
- Modern web UI
- Encrypted API key storage"
```

## Step 6: Add Remote and Push

```bash
# Add your GitHub repository as remote
# Replace YOUR_USERNAME and YOUR_REPO with your actual values
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git

# Verify remote was added
git remote -v

# Push to GitHub
git branch -M main
git push -u origin main
```

## Step 7: Verify on GitHub

1. Go to your repository on GitHub
2. Check that files are there
3. Verify sensitive files are NOT present:
   - ❌ `computer_use_demo.db` should NOT be there
   - ❌ `.encryption_key` should NOT be there
   - ✅ `frontend.html` should be there
   - ✅ `computer_use_demo/fastapi_app.py` should be there

## Step 8: Add Collaborators (Optional)

1. Go to your repository on GitHub
2. Click "Settings" → "Collaborators"
3. Click "Add people"
4. Enter GitHub usernames to invite

## Future Updates

When you make changes:

```bash
# Check what changed
git status

# Add changes
git add .

# Commit with descriptive message
git commit -m "Description of changes"

# Push to GitHub
git push
```

## Common Git Commands

```bash
# See commit history
git log --oneline

# See what changed in files
git diff

# Undo changes to a file (before commit)
git checkout -- filename

# Create a new branch
git checkout -b feature-name

# Switch branches
git checkout main

# Merge branch into main
git checkout main
git merge feature-name

# Pull latest changes
git pull origin main
```

## Troubleshooting

### "Permission denied" when pushing

```bash
# Use SSH instead of HTTPS
git remote set-url origin git@github.com:YOUR_USERNAME/YOUR_REPO.git

# Or use GitHub CLI
gh auth login
```

### Accidentally committed sensitive file

```bash
# Remove from git but keep locally
git rm --cached computer_use_demo.db
git rm --cached .encryption_key

# Commit the removal
git commit -m "Remove sensitive files from git"

# Push
git push
```

### Want to start over

```bash
# Remove git history
rm -rf .git

# Start fresh
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
git push -u origin main --force
```

## Repository Settings Recommendations

### Branch Protection (Optional)

1. Go to Settings → Branches
2. Add rule for `main` branch
3. Enable:
   - Require pull request reviews
   - Require status checks to pass

### Secrets (For CI/CD)

If you want to set up automated testing:

1. Go to Settings → Secrets and variables → Actions
2. Add secrets:
   - `ANTHROPIC_API_KEY` (for testing)

### Topics (For Discoverability)

Add topics to your repository:
- `claude`
- `anthropic`
- `computer-use`
- `fastapi`
- `websocket`
- `ai`
- `chatbot`

## README Badge (Optional)

Add a status badge to your README:

```markdown
![Python](https://img.shields.io/badge/python-3.11+-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-green.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)
```

## Next Steps

1. ✅ Repository created and pushed
2. 📝 Update README_SETUP.md with your specific setup
3. 🔒 Verify no sensitive data is committed
4. 👥 Add collaborators if needed
5. 🚀 Start developing!

## Security Checklist

Before pushing to GitHub, verify:

- [ ] `.encryption_key` is in `.gitignore`
- [ ] `computer_use_demo.db` is in `.gitignore`
- [ ] No API keys in code
- [ ] No passwords in code
- [ ] No personal data in database
- [ ] `.env` files (if any) are in `.gitignore`

## Support

If you encounter issues:
1. Check GitHub's documentation: https://docs.github.com
2. Use GitHub CLI: `gh` command
3. Check git status: `git status`
4. Review git log: `git log`
