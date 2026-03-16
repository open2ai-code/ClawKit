#!/usr/bin/env python3
"""
测试脚本，用于验证各个模块的语法正确性
"""

import sys
import os

# 添加 src 目录到 Python 路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

print("开始验证模块语法...")

# 验证各个模块
try:
    import system_check
    print("✅ system_check 模块验证通过")
except Exception as e:
    print(f"❌ system_check 模块验证失败: {e}")

try:
    import installer
    print("✅ installer 模块验证通过")
except Exception as e:
    print(f"❌ installer 模块验证失败: {e}")

try:
    import api_config
    print("✅ api_config 模块验证通过")
except Exception as e:
    print(f"❌ api_config 模块验证失败: {e}")

try:
    import skills
    print("✅ skills 模块验证通过")
except Exception as e:
    print(f"❌ skills 模块验证失败: {e}")

try:
    import helper
    print("✅ helper 模块验证通过")
except Exception as e:
    print(f"❌ helper 模块验证失败: {e}")

try:
    import utils
    print("✅ utils 模块验证通过")
except Exception as e:
    print(f"❌ utils 模块验证失败: {e}")

try:
    import clawkit
    print("✅ clawkit 模块验证通过")
except Exception as e:
    print(f"❌ clawkit 模块验证失败: {e}")

print("验证完成！")
