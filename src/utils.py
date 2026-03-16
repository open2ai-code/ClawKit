#!/usr/bin/env python3
"""
工具模块
包含日志记录和错误处理功能
"""

import os
import logging
from datetime import datetime

class Logger:
    """日志记录器"""
    def __init__(self):
        self.log_dir = os.path.join(os.path.expanduser("~"), ".clawkit", "logs")
        os.makedirs(self.log_dir, exist_ok=True)
        
        log_file = os.path.join(self.log_dir, f"clawkit_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log")
        
        # 配置日志
        logging.basicConfig(
            filename=log_file,
            level=logging.DEBUG,
            format='%(asctime)s - %(levelname)s - %(message)s'
        )
        
        self.logger = logging.getLogger("ClawKit")
    
    def info(self, message):
        """记录信息日志"""
        self.logger.info(message)
    
    def error(self, message):
        """记录错误日志"""
        self.logger.error(message)
    
    def debug(self, message):
        """记录调试日志"""
        self.logger.debug(message)
    
    def get_log_file(self):
        """获取日志文件路径"""
        # 这里可以返回最新的日志文件
        pass

class ErrorHandler:
    """错误处理器"""
    def __init__(self):
        self.logger = Logger()
    
    def handle_error(self, error):
        """处理错误"""
        error_message = f"发生错误: {str(error)}"
        self.logger.error(error_message)
        
        # 打印错误信息
        from colorama import Fore, Style
        print(f"{Fore.RED}❌ {error_message}{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}⚠️ 详细错误信息已记录到日志文件{Style.RESET_ALL}")
    
    def export_logs(self):
        """导出日志"""
        # 这里可以添加日志导出逻辑
        pass

class VersionManager:
    """版本管理器"""
    def __init__(self):
        self.version = "1.0"
        self.edition = "Basic"  # Basic/Pro/Enterprise
    
    def get_version(self):
        """获取版本信息"""
        return f"ClawKit v{self.version} ({self.edition})"
    
    def check_update(self):
        """检查更新"""
        # 这里可以添加版本检查逻辑
        pass
