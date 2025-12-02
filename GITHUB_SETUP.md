# GitHub Setup Instructions

Follow these steps to push your project to GitHub:

## Step 1: Create a GitHub Repository

1. Go to https://github.com/new
2. Enter repository name: `task-manager-api` (or any name you prefer)
3. **Don't** initialize with README, .gitignore, or license (we already have these)
4. Click "Create repository"

## Step 2: Connect Local Repository to GitHub

After creating the repository, GitHub will show you commands. Use these:

```bash
# Add all files
git add .

# Create initial commit
git commit -m "Initial commit: Task Manager API"

# Add GitHub remote (replace YOUR_USERNAME with your GitHub username)
git remote add origin https://github.com/YOUR_USERNAME/task-manager-api.git

# Rename branch to main (if needed)
git branch -M main

# Push to GitHub
git push -u origin main
```

## Step 3: Verify

Visit your repository on GitHub to see your code!

## Future Updates

After making changes to your code:

```bash
# Check what changed
git status

# Add changed files
git add .

# Commit changes
git commit -m "Description of changes"

# Push to GitHub
git push
```

## Quick Commands Reference

```bash
# Check repository status
git status

# View commit history
git log

# Create new branch
git checkout -b feature-name

# Switch branches
git checkout main

# Pull latest changes (if working with others)
git pull origin main
```

## Need Help?

- GitHub Docs: https://docs.github.com/en/get-started
- Git Basics: https://git-scm.com/book/en/v2/Getting-Started-Git-Basics

