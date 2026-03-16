# ClawKit 使用指南

## 目录
- [什么是 ClawKit？](#什么是-clawkit)
- [系统要求](#系统要求)
- [安装步骤](#安装步骤)
- [使用流程](#使用流程)
- [API 配置指南](#api-配置指南)
- [技能包管理](#技能包管理)
- [常见问题排查](#常见问题排查)
- [卸载指南](#卸载指南)

## 什么是 ClawKit？

ClawKit 是一款 OpenClaw 一键安装工具，专为 0 基础用户设计，让您无需任何技术操作，仅通过简单的三步操作即可完成 OpenClaw 的部署：
1. 双击启动 ClawKit
2. 跟随引导完成配置
3. 完成部署并开始使用

## 系统要求

### Windows
- Windows 10/11 (64位)
- 至少 4GB 内存
- 至少 10GB 可用磁盘空间
- 互联网连接（在线安装模式）

### macOS
- macOS 10.15+
- 至少 4GB 内存
- 至少 10GB 可用磁盘空间
- 互联网连接（在线安装模式）

### Linux
- Ubuntu 20.04+
- 至少 4GB 内存
- 至少 10GB 可用磁盘空间
- 互联网连接（在线安装模式）

## 安装步骤

### Windows 安装
1. 下载 `ClawKit_Win_vX.X.exe` 文件
2. 双击运行该文件
3. 按照屏幕提示完成安装

### macOS 安装
1. 下载 `ClawKit_macOS_vX.X.app` 文件
2. 将应用拖入应用文件夹
3. 右键点击应用，选择「打开」
4. 按照屏幕提示完成安装

### Linux 安装
1. 下载 `ClawKit_Linux_vX.X` 文件
2. 打开终端，导航到下载目录
3. 运行命令：`chmod +x ClawKit_Linux_vX.X`
4. 运行命令：`./ClawKit_Linux_vX.X`
5. 按照屏幕提示完成安装

## 使用流程

### 1. 系统环境检测
运行 ClawKit 后，首先会进行系统环境检测：
- 检测操作系统版本是否兼容
- 检测 Python 3.8+ 是否安装
- 检测 Git 是否安装
- 检测端口 8000/9000 是否可用

### 2. OpenClaw 部署
- 选择在线安装模式（推荐）或离线安装模式
- ClawKit 会自动拉取 OpenClaw 源码并安装依赖
- 安装完成后会自动验证部署是否成功

### 3. API 密钥配置
- 选择您要使用的大模型（OpenAI、Kimi、智谱AI、讯飞星火等）
- 输入对应的 API 密钥
- ClawKit 会验证密钥有效性并安全存储

### 4. 技能包预装
- 选择您需要的技能包（文件自动化、文案生成、数据统计）
- ClawKit 会自动安装选中的技能包
- 安装完成后会验证技能包是否可用

### 5. 部署完成
- ClawKit 会显示部署结果
- 您可以通过浏览器访问 `http://localhost:8000` 开始使用 OpenClaw

## API 配置指南

### OpenAI
1. 访问 [OpenAI API Keys](https://platform.openai.com/api-keys)
2. 登录您的 OpenAI 账号
3. 点击「Create new secret key」
4. 复制生成的 API 密钥
5. 在 ClawKit 中粘贴该密钥

### Kimi
1. 访问 [Kimi API Keys](https://kimi.moonshot.cn/account/keys)
2. 登录您的 Kimi 账号
3. 点击「创建新密钥」
4. 复制生成的 API 密钥
5. 在 ClawKit 中粘贴该密钥

### 智谱AI
1. 访问 [智谱AI API Keys](https://open.bigmodel.cn/usercenter/apikeys)
2. 登录您的智谱AI 账号
3. 点击「创建 API Key」
4. 复制生成的 API 密钥
5. 在 ClawKit 中粘贴该密钥

### 讯飞星火
1. 访问 [讯飞星火 API 控制台](https://console.xfyun.cn/services/bm3)
2. 登录您的讯飞账号
3. 创建应用并获取 API 密钥
4. 在 ClawKit 中粘贴该密钥

## 技能包管理

### 预装技能包
ClawKit 提供以下预装技能包：
- **文件自动化**：自动处理文件操作，如批量重命名、格式转换等
- **文案生成**：根据需求生成各种类型的文案内容
- **数据统计**：对数据进行分析和统计，生成报表

### 自定义技能包
您可以通过以下步骤导入自定义技能包：
1. 准备好技能包文件
2. 在 ClawKit 中选择「导入技能包」
3. 选择技能包文件并按照提示完成安装

## 常见问题排查

### 1. 部署成功但无法访问
**可能原因**：端口被占用或服务未启动
**解决方法**：
- 运行 ClawKit 的故障排查功能
- 检查 8000/9000 端口是否被占用
- 重启 OpenClaw 服务

### 2. API 验证失败
**可能原因**：API 密钥无效或网络连接问题
**解决方法**：
- 检查 API 密钥是否正确
- 确保网络连接正常
- 尝试重新配置 API 密钥

### 3. 依赖安装失败
**可能原因**：网络连接问题或镜像源不可用
**解决方法**：
- 检查网络连接
- 尝试使用离线安装模式
- 运行 ClawKit 的故障排查功能

### 4. 系统版本不兼容
**可能原因**：操作系统版本低于要求
**解决方法**：
- 升级操作系统至兼容版本
- 或使用支持的操作系统

### 5. 权限不足
**可能原因**：没有足够的权限执行操作
**解决方法**：
- Windows：以管理员身份运行 ClawKit
- macOS：在系统设置中允许来自 unidentified developers 的应用
- Linux：使用 sudo 命令运行 ClawKit

## 卸载指南

### Windows 卸载
1. 运行 ClawKit.exe
2. 选择「卸载 OpenClaw」
3. 按照提示完成卸载

### macOS 卸载
1. 运行 ClawKit.app
2. 选择「卸载 OpenClaw」
3. 按照提示完成卸载
4. 将 ClawKit.app 拖入垃圾桶

### Linux 卸载
1. 运行 `./ClawKit_Linux_vX.X`
2. 选择「卸载 OpenClaw」
3. 按照提示完成卸载
4. 删除 ClawKit_Linux_vX.X 文件

## 售后支持

如果您在使用过程中遇到任何问题，请联系我们的售后支持：
- 微信：ClawKit-Support
- 邮箱：support@clawkit.com

我们将在 24 小时内回复您的问题。
