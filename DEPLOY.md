# 部署到 GitHub

## 步骤

### 1. 在 GitHub 上创建新仓库
1. 登录 [GitHub](https://github.com)
2. 点击右上角 "+" 图标，选择 "New repository"
3. 输入仓库名称（例如：`markdown-formatter`）
4. 选择公开（Public）或私有（Private）
5. **不要**初始化 README、.gitignore 或 license 文件
6. 点击 "Create repository"

### 2. 添加远程仓库并推送
```bash
# 添加远程仓库（将 YOUR_USERNAME 和 REPO_NAME 替换为你的信息）
git remote add origin https://github.com/YOUR_USERNAME/REPO_NAME.git

# 推送代码到 GitHub
git push -u origin master
```

### 3. 验证
1. 刷新 GitHub 仓库页面
2. 应该能看到所有文件
3. 可以访问 `https://github.com/YOUR_USERNAME/REPO_NAME` 查看

## 后续使用

### 克隆仓库
```bash
git clone https://github.com/YOUR_USERNAME/REPO_NAME.git
cd REPO_NAME
```

### 更新代码
```bash
# 修改文件后
git add .
git commit -m "描述更改"
git push
```

## 注意事项
- 确保已安装 Git
- 首次推送可能需要 GitHub 身份验证
- 如果使用 SSH 密钥，可以使用 SSH URL：`git@github.com:YOUR_USERNAME/REPO_NAME.git`