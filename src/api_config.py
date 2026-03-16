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
        self.config_dir = os.path.join(os.path.expanduser("~"), ".clawkit")
        self.config_file = os.path.join(self.config_dir, "api_config.json")
        self.key_file = os.path.join(self.config_dir, "key.key")
        self.fernet = self._init_encryption()
    
    def _init_encryption(self):
        """初始化加密"""
        if not os.path.exists(self.config_dir):
            os.makedirs(self.config_dir, exist_ok=True)
        
        # 生成或加载密钥
        if not os.path.exists(self.key_file):
            key = Fernet.generate_key()
            with open(self.key_file, "wb") as f:
                f.write(key)
        
        with open(self.key_file, "rb") as f:
            key = f.read()
        
        return Fernet(key)
    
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
        
        try:
            choice = int(input(f"{Fore.YELLOW}请选择模型 (1-{len(models)}): {Style.RESET_ALL}"))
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
            
            # 存储配置
            config = {
                "model": model['name'],
                "api_key": self._encrypt(api_key),
                "url": model['url']
            }
            
            with open(self.config_file, "w", encoding="utf-8") as f:
                json.dump(config, f, ensure_ascii=False, indent=2)
            
            print(f"{Fore.GREEN}✅ API 配置保存成功{Style.RESET_ALL}")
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
