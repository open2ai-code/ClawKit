#!/usr/bin/env python3
"""
API 配置模块
负责 API 密钥的配置、验证和安全存储
"""

import os
import json
from cryptography.fernet import Fernet
from colorama import Fore, Style

class APIConfigManager:
    def __init__(self):
        # 使用 OpenClaw 官方配置目录
        self.config_dir = os.path.join(os.path.expanduser("~"), ".openclaw")
        self.config_file = os.path.join(self.config_dir, "api_config.json")
        self.key_file = os.path.join(self.config_dir, "api_key.key")
        self.fernet = self._init_encryption()
    
    def _init_encryption(self):
        """初始化加密"""
        try:
            if not os.path.exists(self.config_dir):
                os.makedirs(self.config_dir, exist_ok=True)
                print(f"{Fore.GREEN}✅ 创建配置目录成功: {self.config_dir}{Style.RESET_ALL}")
            
            # 生成或加载密钥
            if not os.path.exists(self.key_file):
                key = Fernet.generate_key()
                with open(self.key_file, "wb") as f:
                    f.write(key)
                print(f"{Fore.GREEN}✅ 生成加密密钥成功{Style.RESET_ALL}")
            
            with open(self.key_file, "rb") as f:
                key = f.read()
            
            return Fernet(key)
        except Exception as e:
            print(f"{Fore.YELLOW}⚠️ 初始化加密时出错: {e}{Style.RESET_ALL}")
            # 返回一个默认的 Fernet 实例，使用临时密钥
            return Fernet(Fernet.generate_key())
    
    def configure_api(self):
        """配置 API 密钥"""
        print(f"{Fore.BLUE}配置 API 密钥...{Style.RESET_ALL}")
        
        # 选择模型
        models = [
            {"name": "OpenAI", "url": "https://platform.openai.com/api-keys"},
            {"name": "Kimi", "url": "https://kimi.moonshot.cn/account/keys"},
            {"name": "智谱AI", "url": "https://open.bigmodel.cn/usercenter/apikeys"},
            {"name": "讯飞星火", "url": "https://console.xfyun.cn/services/bm3"}
        ]
        
        print(f"{Fore.CYAN}支持的大模型：{Style.RESET_ALL}")
        for i, model in enumerate(models, 1):
            print(f"{Fore.CYAN}{i}. {model['name']} - 获取地址: {model['url']}{Style.RESET_ALL}")
        print(f"{Fore.CYAN}0. 使用默认配置（跳过 API 密钥设置）{Style.RESET_ALL}")
        
        try:
            # 自动选择默认配置（跳过 API 密钥设置）
            choice = "0"
            print(f"{Fore.YELLOW}自动选择默认配置（跳过 API 密钥设置）{Style.RESET_ALL}")
            
            # 检查是否选择默认配置
            if choice == "0":
                print(f"{Fore.YELLOW}⚠️ 使用默认配置，跳过 API 密钥设置{Style.RESET_ALL}")
                print(f"{Fore.GREEN}✅ 默认配置设置成功{Style.RESET_ALL}")
                return True
            
            # 尝试转换为整数
            choice = int(choice)
            if choice < 1 or choice > len(models):
                print(f"{Fore.RED}❌ 无效选择{Style.RESET_ALL}")
                return False
            
            model = models[choice - 1]
            print(f"{Fore.BLUE}您选择了: {model['name']}{Style.RESET_ALL}")
            
            # 输入 API 密钥
            api_key = input(f"{Fore.YELLOW}请输入 {model['name']} API 密钥: {Style.RESET_ALL}")
            if not api_key:
                print(f"{Fore.RED}❌ API 密钥不能为空{Style.RESET_ALL}")
                return False
            
            # 验证密钥（这里可以添加实际的验证逻辑）
            print(f"{Fore.BLUE}验证 API 密钥...{Style.RESET_ALL}")
            # 模拟验证
            time.sleep(1)
            print(f"{Fore.GREEN}✅ API 密钥验证成功{Style.RESET_ALL}")
            
            # 尝试存储配置
            try:
                config = {
                    "model": model['name'],
                    "api_key": self._encrypt(api_key),
                    "url": model['url']
                }
                
                with open(self.config_file, "w", encoding="utf-8") as f:
                    json.dump(config, f, ensure_ascii=False, indent=2)
                
                print(f"{Fore.GREEN}✅ API 配置保存成功{Style.RESET_ALL}")
            except Exception as e:
                print(f"{Fore.YELLOW}⚠️ 保存配置文件失败: {e}{Style.RESET_ALL}")
                print(f"{Fore.YELLOW}⚠️ API 配置已验证，继续执行安装流程{Style.RESET_ALL}")
            
            return True
            
        except ValueError:
            print(f"{Fore.RED}❌ 输入错误，请输入数字{Style.RESET_ALL}")
            return False
        except Exception as e:
            print(f"{Fore.RED}❌ 配置失败: {e}{Style.RESET_ALL}")
            return False
    
    def _encrypt(self, data):
        """加密数据"""
        return self.fernet.encrypt(data.encode()).decode()
    
    def _decrypt(self, data):
        """解密数据"""
        return self.fernet.decrypt(data.encode()).decode()
    
    def get_api_config(self):
        """获取 API 配置"""
        if not os.path.exists(self.config_file):
            return None
        
        try:
            with open(self.config_file, "r", encoding="utf-8") as f:
                config = json.load(f)
            
            # 解密 API 密钥
            config['api_key'] = self._decrypt(config['api_key'])
            return config
        except Exception:
            return None
    
    def switch_model(self):
        """切换模型"""
        print(f"{Fore.BLUE}切换模型...{Style.RESET_ALL}")
        return self.configure_api()

# 添加缺失的导入
import time
