#!/bin/bash

# 贪吃蛇游戏项目初始化脚本

echo "Initializing Snake Game Git repository..."

# 初始化 Git 仓库
git init

# 创建 .gitignore 文件
cat > .gitignore << EOF
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# Virtual Environment
venv/
env/
ENV/
EOF

echo "Git repository initialized and .gitignore created."

# 提示用户设置 GitHub 远程仓库
echo ""
echo "Next steps:"
echo "1. Create a repository on GitHub"
echo "2. Run: git remote add origin <your-github-repo-url>"
echo "3. Run: git add ."
echo "4. Run: git commit -m 'Initial commit: Snake Game'"
echo "5. Run: git push -u origin main"