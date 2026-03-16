# ClawKit 编译打包教程

## 目录
- [Windows 编译步骤](#windows-编译步骤)
- [macOS 编译步骤](#macos-编译步骤)
- [Linux 编译步骤](#linux-编译步骤)
- [数字签名教程](#数字签名教程)
- [常见问题解决](#常见问题解决)

## Windows 编译步骤

### 1. 环境准备
- Python 3.8+
- pip
- Git

### 2. 安装依赖
```bash
# 安装项目依赖
pip install -r requirements.txt

# 安装打包工具
pip install pyinstaller
```

### 3. 执行打包脚本
```bash
# 运行 Windows 打包脚本
python scripts/build_win.py
```

### 4. 输出产物
编译完成后，可执行文件位于 `dist/ClawKit_Win_vX.X.exe`

## macOS 编译步骤

### 1. 环境准备
- Python 3.8+
- pip
- Git
- Xcode Command Line Tools

### 2. 安装依赖
```bash
# 安装项目依赖
pip install -r requirements.txt

# 安装打包工具
pip install py2app
```

### 3. 执行打包脚本
```bash
# 运行 macOS 打包脚本
python scripts/build_mac.py
```

### 4. 输出产物
编译完成后，应用位于 `dist/ClawKit_macOS_vX.X.app`

## Linux 编译步骤

### 1. 环境准备
- Python 3.8+
- pip
- Git

### 2. 安装依赖
```bash
# 安装项目依赖
pip install -r requirements.txt

# 安装打包工具
pip install pyinstaller
```

### 3. 执行打包脚本
```bash
# 运行 Linux 打包脚本
python scripts/build_linux.py
```

### 4. 输出产物
编译完成后，可执行文件位于 `dist/ClawKit_Linux_vX.X`

## 数字签名教程

### Windows 数字签名
1. 购买或申请代码签名证书
2. 使用 signtool 工具签名
```bash
signtool sign /f certificate.pfx /p password /t http://timestamp.digicert.com ClawKit_Win_vX.X.exe
```

### macOS 数字签名
1. 注册 Apple Developer 账号
2. 使用 codesign 工具签名
```bash
codesign --deep --force --verbose --sign "Developer ID Application: Your Name" ClawKit_macOS_vX.X.app
```

## 常见问题解决

### 1. 打包失败 - 缺少依赖
**解决方法**：确保所有依赖都已正确安装，特别是 `pyinstaller` 或 `py2app`

### 2. 运行时提示缺少模块
**解决方法**：在打包脚本中添加缺失的模块到 `packages` 列表

### 3. 杀毒软件误报
**解决方法**：
- 添加数字签名
- 将可执行文件添加到杀毒软件白名单
- 向杀毒软件厂商提交误报反馈

### 4. 体积过大
**解决方法**：
- 优化依赖，只包含必要的模块
- 使用 UPX 压缩可执行文件

### 5. 运行时权限问题
**解决方法**：
- Windows：以管理员身份运行
- macOS：在系统设置中允许来自 unidentified developers 的应用
- Linux：确保文件有执行权限 (`chmod +x ClawKit_Linux_vX.X`)
