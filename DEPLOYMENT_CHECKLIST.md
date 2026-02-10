# Deployment Checklist

Use this checklist before deploying or pushing to GitHub.

## 🔒 Security Check

- [ ] `.encryption_key` is in `.gitignore`
- [ ] `computer_use_demo.db` is in `.gitignore`
- [ ] `.env` is in `.gitignore`
- [ ] No API keys in code
- [ ] No passwords in code
- [ ] No personal data in database
- [ ] API key set as environment variable

## 📁 Files Check

- [ ] All Python files present
- [ ] `frontend.html` present
- [ ] `start.sh` is executable (`chmod +x start.sh`)
- [ ] Documentation files present
- [ ] `.gitignore` configured correctly
- [ ] `docker-compose.yml` configured
- [ ] `requirements.txt` up to date

## 🧪 Testing Check

- [ ] Application runs locally
- [ ] Can create new session
- [ ] Can send messages
- [ ] Can load previous sessions
- [ ] Can delete sessions
- [ ] WebSocket connects properly
- [ ] Database persists data
- [ ] VNC viewer works (if needed)

## 🐳 Docker Check

- [ ] Docker image builds successfully
- [ ] `docker-compose up` works
- [ ] All ports accessible
- [ ] Environment variables passed correctly
- [ ] Volumes mounted properly
- [ ] Logs show no errors

## 📝 Documentation Check

- [ ] README_SETUP.md reviewed
- [ ] QUICK_START.md tested
- [ ] DOCKER_INSTALLATION.md accurate
- [ ] FILE_DESCRIPTIONS.md complete
- [ ] GITHUB_SETUP.md ready

## 🔧 Configuration Check

- [ ] API key configured
- [ ] Ports not conflicting
- [ ] Database path correct
- [ ] VNC ports configured (if using)
- [ ] CORS settings appropriate

## 🚀 Pre-Deployment

### Local Deployment

- [ ] Dependencies installed
- [ ] API key in environment
- [ ] `./start.sh` runs without errors
- [ ] Frontend accessible at localhost:3000
- [ ] Backend accessible at localhost:8000

### Docker Deployment

- [ ] Docker installed
- [ ] Docker Compose installed
- [ ] `.env` file created (if using)
- [ ] `docker-compose up -d` successful
- [ ] Frontend accessible at localhost:8080
- [ ] Backend accessible at localhost:8000

## 📤 GitHub Push Checklist

- [ ] Git initialized (`git init`)
- [ ] `.gitignore` configured
- [ ] Sensitive files NOT staged
- [ ] All code files staged
- [ ] Commit message written
- [ ] Remote repository created
- [ ] Remote added (`git remote add origin`)
- [ ] Pushed to GitHub (`git push -u origin main`)

## 🔍 Post-Push Verification

- [ ] Repository visible on GitHub
- [ ] No sensitive files in repository
- [ ] README displays correctly
- [ ] All documentation files present
- [ ] Repository set to private (if needed)

## 🌐 Production Deployment

- [ ] Server/cloud instance ready
- [ ] Docker installed on server
- [ ] API key configured on server
- [ ] Ports opened in firewall
- [ ] SSL certificate configured (if needed)
- [ ] Domain name configured (if needed)
- [ ] Backup strategy in place
- [ ] Monitoring configured

## 📊 Monitoring Check

- [ ] Logs accessible
- [ ] Error tracking configured
- [ ] Health check endpoint working
- [ ] Database backup scheduled
- [ ] Disk space monitored

## 🔄 Update Process

- [ ] Git workflow established
- [ ] Branching strategy defined
- [ ] Testing process documented
- [ ] Deployment process documented
- [ ] Rollback plan ready

## ✅ Final Verification

Run these commands to verify everything:

```bash
# Check git status
git status

# Verify no sensitive files
git ls-files | grep -E '(\.encryption_key|\.db|\.env)'
# Should return nothing

# Test local
./start.sh
curl http://localhost:8000/health

# Test Docker
docker-compose up -d
curl http://localhost:8000/health
docker-compose logs

# Check documentation
ls -la *.md
```

## 🎯 Deployment Commands

### Local Deployment

```bash
# 1. Set API key
export ANTHROPIC_API_KEY="your-key"

# 2. Install dependencies
pip install -r computer_use_demo/requirements.txt

# 3. Start
./start.sh
```

### Docker Deployment

```bash
# 1. Set API key
export ANTHROPIC_API_KEY="your-key"

# 2. Start
docker-compose up -d

# 3. Verify
docker-compose ps
docker-compose logs
```

### GitHub Push

```bash
# 1. Initialize
git init
git add .
git commit -m "Initial commit"

# 2. Add remote
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git

# 3. Push
git push -u origin main
```

## 🐛 Common Issues

### Issue: API Key Not Working

```bash
# Check if set
echo $ANTHROPIC_API_KEY

# Set it
export ANTHROPIC_API_KEY="your-key"

# Make permanent
echo 'export ANTHROPIC_API_KEY="your-key"' >> ~/.zshrc
source ~/.zshrc
```

### Issue: Port Already in Use

```bash
# Find process
lsof -i :8000
lsof -i :3000

# Kill process
kill -9 <PID>

# Or use different ports
```

### Issue: Docker Build Fails

```bash
# Clean build
docker-compose down
docker-compose build --no-cache
docker-compose up -d
```

### Issue: Database Locked

```bash
# Stop all processes
docker-compose down
pkill -f uvicorn

# Remove lock
rm computer_use_demo.db-journal

# Restart
docker-compose up -d
```

## 📋 Environment Variables

Required:
- `ANTHROPIC_API_KEY` - Your API key

Optional:
- `API_PROVIDER` - Default: anthropic
- `WIDTH` - Default: 1024
- `HEIGHT` - Default: 768

## 🎓 Best Practices

1. **Always test locally first**
2. **Use Docker for production**
3. **Keep secrets out of git**
4. **Backup database regularly**
5. **Monitor logs**
6. **Document changes**
7. **Use version tags**
8. **Test before pushing**

## ✨ Ready to Deploy?

If all checkboxes are checked, you're ready to:

- ✅ Run locally
- ✅ Run with Docker
- ✅ Push to GitHub
- ✅ Deploy to production

## 📞 Need Help?

Check these files:
- QUICK_START.md - Quick start guide
- README_SETUP.md - Detailed setup
- DOCKER_INSTALLATION.md - Docker help
- GITHUB_SETUP.md - GitHub guide
- PROJECT_SUMMARY.md - Overview

## 🎉 Success!

Once deployed, your application will be:
- ✅ Running and accessible
- ✅ Secure and encrypted
- ✅ Backed up on GitHub
- ✅ Ready for users

Good luck! 🚀
