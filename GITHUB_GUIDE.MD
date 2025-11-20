# 🐙 GitHub Setup Guide

Step-by-step instructions to push this project to GitHub.

---

## 📋 Prerequisites

1. **Git installed** - Check with: `git --version`
   - Not installed? Download from: https://git-scm.com/downloads

2. **GitHub account** - Create at: https://github.com/signup

3. **Project files ready** - Ensure these files are in your project folder:
   - ✅ README.md
   - ✅ requirements.txt
   - ✅ .gitignore
   - ✅ LICENSE
   - ✅ app.py (your main code)
   - ✅ validate.py

---

## 🚀 Step-by-Step Push to GitHub

### Step 1: Create Repository on GitHub

1. Go to https://github.com/new
2. Fill in:
   - **Repository name:** `energy-forecasting` (or your preferred name)
   - **Description:** `Energy consumption forecasting using hybrid ML approach - 8.39% MAPE`
   - **Public or Private:** Choose public (for portfolio) or private
   - ⚠️ **DO NOT** initialize with README (we already have one)
3. Click **"Create repository"**

### Step 2: Initialize Git in Your Project

Open terminal in your project folder and run:

```bash
# Navigate to your project
cd /path/to/energy-predictor

# Initialize git
git init

# Add all files
git add .

# Check what will be committed
git status
```

You should see:
```
On branch main
Changes to be committed:
  new file:   README.md
  new file:   requirements.txt
  new file:   app.py
  ...
```

### Step 3: Make First Commit

```bash
# Commit with a message
git commit -m "Initial commit: Energy forecasting model with 8.39% MAPE"
```

### Step 4: Connect to GitHub

Replace `yourusername` with your actual GitHub username:

```bash
# Add remote repository
git remote add origin https://github.com/yourusername/energy-forecasting.git

# Rename branch to main (if needed)
git branch -M main
```

### Step 5: Push to GitHub

```bash
# Push your code
git push -u origin main
```

**If prompted for credentials:**
- Username: Your GitHub username
- Password: Use a **Personal Access Token** (not your GitHub password)

---

## 🔑 Creating a Personal Access Token (PAT)

GitHub requires tokens instead of passwords for command-line access.

### Steps to Create Token:

1. Go to: https://github.com/settings/tokens
2. Click **"Generate new token"** → **"Generate new token (classic)"**
3. Settings:
   - **Note:** "Energy Forecasting Project"
   - **Expiration:** 90 days (or your preference)
   - **Scopes:** Check `repo` (full control of private repositories)
4. Click **"Generate token"**
5. **Copy the token immediately** (you won't see it again!)

### Using the Token:

When git asks for password, paste your token instead.

**Save it somewhere safe!** You'll need it for future pushes.

---

## 🔄 Daily Git Workflow

### After Making Changes:

```bash
# See what changed
git status

# Add changed files
git add .

# Commit with message
git commit -m "Describe your changes here"

# Push to GitHub
git push
```

### Example Workflow:

```bash
# You improved the model
git add app.py
git commit -m "Improved model accuracy to 8.2% MAPE"
git push

# You updated documentation
git add README.md
git commit -m "Updated results section with new metrics"
git push
```

---

## 📦 What Files Should You Commit?

### ✅ DO Commit:

- Source code (`.py` files)
- Documentation (`.md` files)
- Configuration (`requirements.txt`, `.gitignore`)
- Small data samples (< 1MB)
- LICENSE

### ❌ DON'T Commit:

- Large data files (> 10MB)
- Virtual environments (`venv/`)
- Cache files (`__pycache__/`)
- Passwords or API keys
- Personal notes
- Temporary files

**The `.gitignore` file handles this automatically!**

---

## 🎨 Making Your Repository Look Good

### 1. Add Topics (Tags)

On GitHub repository page:
1. Click ⚙️ (Settings icon) next to "About"
2. Add topics:
   - `machine-learning`
   - `time-series-forecasting`
   - `energy-forecasting`
   - `lightgbm`
   - `python`
   - `junction-hackathon`
3. Save changes

### 2. Update Repository Description

Add a concise description:
```
⚡ Energy consumption forecasting using hybrid ML approach. 
Achieved 8.39% MAPE (TOP 3 performance) on Junction 2025 challenge.
```

### 3. Add a Cover Image (Optional)

1. Create an image showing your results
2. Save as `cover.png` in project
3. Add to README:
   ```markdown
   ![Cover](cover.png)
   ```

### 4. Pin Repository

On your GitHub profile:
1. Go to your profile
2. Click "Customize your pins"
3. Select this repository
4. Add to pinned repos

---

## 🔧 Common Git Commands

### View History

```bash
# See commit history
git log --oneline

# See changes in last commit
git show
```

### Undo Changes

```bash
# Undo changes to a file (before commit)
git checkout -- filename.py

# Undo last commit (keep changes)
git reset --soft HEAD~1

# Undo last commit (discard changes) ⚠️ CAREFUL!
git reset --hard HEAD~1
```

### Branching (Advanced)

```bash
# Create new branch
git checkout -b feature/new-model

# Switch back to main
git checkout main

# Merge branch into main
git merge feature/new-model
```

---

## 🐛 Troubleshooting

### Error: "Repository not found"

**Fix:** Check the remote URL:
```bash
git remote -v
```
Should show:
```
origin  https://github.com/yourusername/energy-forecasting.git (fetch)
origin  https://github.com/yourusername/energy-forecasting.git (push)
```

If wrong:
```bash
git remote set-url origin https://github.com/yourusername/energy-forecasting.git
```

### Error: "Permission denied"

**Fix:** Likely a PAT issue:
1. Generate new Personal Access Token (see above)
2. Try pushing again
3. Use the new token as password

### Error: "Large file detected"

**Fix:** Don't commit large files:
```bash
# Remove from staging
git rm --cached largefile.csv

# Add to .gitignore
echo "largefile.csv" >> .gitignore

# Commit the change
git add .gitignore
git commit -m "Ignore large files"
```

### Error: "Merge conflict"

**Fix:** If you edited files on GitHub and locally:
```bash
# Pull changes first
git pull

# Resolve conflicts in editor
# Then commit
git add .
git commit -m "Resolved conflicts"
git push
```

---

## 📱 GitHub Desktop (Alternative)

Prefer a GUI? Use **GitHub Desktop**:

1. Download: https://desktop.github.com/
2. Install and sign in
3. Click "Add" → "Add Existing Repository"
4. Select your project folder
5. Use the GUI to commit and push

**Much easier for beginners!**

---

## ✅ Final Checklist

Before making repository public:

- [ ] README.md is complete and professional
- [ ] No passwords/API keys in code
- [ ] .gitignore is working (check `git status`)
- [ ] requirements.txt is accurate
- [ ] Code is commented and clean
- [ ] All tests pass
- [ ] LICENSE file included
- [ ] Repository description is clear
- [ ] Topics/tags are added

---

## 🎉 You're Done!

Your repository should now be live at:
```
https://github.com/yourusername/energy-forecasting
```

### Share it:

- ✅ Add to LinkedIn portfolio
- ✅ Share on Twitter/X with #MachineLearning
- ✅ Add to resume/CV
- ✅ Link in job applications

---

## 💡 Pro Tips

1. **Write good commit messages**
   - ❌ "Update"
   - ✅ "Fixed bias in group 391, reduced MAPE to 8.2%"

2. **Commit often**
   - Small, focused commits are better
   - Easier to track changes

3. **Use branches for experiments**
   - Keep main branch stable
   - Experiment in feature branches

4. **Update README regularly**
   - Keep results current
   - Document new features

5. **Respond to issues**
   - If people find bugs, fix them
   - Builds your reputation

---

**Ready to showcase your work! 🚀**

Questions? Check: https://docs.github.com/en