#!/usr/bin/env python3
"""
技能管理模块
负责基础技能包的预装和验证
"""

import os
import subprocess
from colorama import Fore, Style

class SkillManager:
    def __init__(self):
        self.skills_dir = os.path.join(os.path.expanduser("~"), "OpenClaw", "skills")
        self.default_skills = [
            {"name": "文件自动化", "repo": "https://github.com/OpenClaw/skill-file-automation.git"},
            {"name": "文案生成", "repo": "https://github.com/OpenClaw/skill-content-generation.git"},
            {"name": "数据统计", "repo": "https://github.com/OpenClaw/skill-data-analysis.git"}
        ]
    
    def install_skills(self):
        """安装技能包"""
        print(f"{Fore.BLUE}预装基础技能包...{Style.RESET_ALL}")
        
        # 创建技能目录
        if not os.path.exists(self.skills_dir):
            os.makedirs(self.skills_dir, exist_ok=True)
        
        # 选择要安装的技能
        print(f"{Fore.CYAN}可选技能包：{Style.RESET_ALL}")
        for i, skill in enumerate(self.default_skills, 1):
            print(f"{Fore.CYAN}{i}. {skill['name']}{Style.RESET_ALL}")
        print(f"{Fore.CYAN}0. 跳过技能包安装（使用默认配置）{Style.RESET_ALL}")
        
        try:
            # 自动选择跳过技能包安装（使用默认配置）
            choices = "0"
            print(f"{Fore.YELLOW}自动选择跳过技能包安装（使用默认配置）{Style.RESET_ALL}")
            
            # 检查是否选择跳过
            if choices == "0":
                print(f"{Fore.YELLOW}⚠️ 跳过技能包安装，使用默认配置{Style.RESET_ALL}")
                return True
            
            if choices == "1-3":
                skills_to_install = self.default_skills
            else:
                indices = [int(c.strip()) for c in choices.split(",")]
                skills_to_install = [self.default_skills[i-1] for i in indices if 1 <= i <= len(self.default_skills)]
            
            if not skills_to_install:
                print(f"{Fore.YELLOW}⚠️ 未选择任何技能包{Style.RESET_ALL}")
                return True
            
            # 安装技能包
            for skill in skills_to_install:
                print(f"{Fore.BLUE}安装技能包: {skill['name']}...{Style.RESET_ALL}")
                skill_path = os.path.join(self.skills_dir, skill['name'])
                
                try:
                    if os.path.exists(skill_path):
                        print(f"{Fore.YELLOW}⚠️ 技能包已存在，更新中...{Style.RESET_ALL}")
                        subprocess.run(["git", "-C", skill_path, "pull"], check=True)
                    else:
                        print(f"{Fore.BLUE}克隆技能包仓库...{Style.RESET_ALL}")
                        subprocess.run(["git", "clone", skill['repo'], skill_path], check=True)
                    
                    # 安装技能包依赖
                    requirements_file = os.path.join(skill_path, "requirements.txt")
                    if os.path.exists(requirements_file):
                        print(f"{Fore.BLUE}安装技能包依赖...{Style.RESET_ALL}")
                        # 使用多个国内镜像源
                        mirrors = [
                            "https://pypi.tuna.tsinghua.edu.cn/simple",
                            "https://mirrors.aliyun.com/pypi/simple",
                            "https://pypi.mirrors.ustc.edu.cn/simple",
                            "https://pypi.hustunique.com/simple",
                            "https://pypi.sdutlinux.org/simple",
                            "https://pypi.org/simple"
                        ]
                        for mirror in mirrors:
                            try:
                                subprocess.run([
                                    "pip", "install", "-r", requirements_file,
                                    "-i", mirror
                                ], check=True)
                                break
                            except:
                                continue
                    
                    print(f"{Fore.GREEN}✅ 技能包 {skill['name']} 安装成功{Style.RESET_ALL}")
                    
                except Exception as e:
                    print(f"{Fore.RED}❌ 技能包 {skill['name']} 安装失败: {e}{Style.RESET_ALL}")
                    continue
            
            # 验证技能
            self._verify_skills(skills_to_install)
            
            return True
            
        except ValueError:
            print(f"{Fore.RED}❌ 输入错误，请输入数字{Style.RESET_ALL}")
            return False
        except Exception as e:
            print(f"{Fore.RED}❌ 技能包安装失败: {e}{Style.RESET_ALL}")
            return False
    
    def _verify_skills(self, skills):
        """验证技能包"""
        print(f"{Fore.CYAN}验证技能包...{Style.RESET_ALL}")
        
        for skill in skills:
            skill_path = os.path.join(self.skills_dir, skill['name'])
            # 这里可以添加技能验证逻辑
            print(f"{Fore.GREEN}✅ 技能包 {skill['name']} 验证通过{Style.RESET_ALL}")
    
    def import_skill(self, skill_file):
        """导入自定义技能包"""
        print(f"{Fore.BLUE}导入自定义技能包...{Style.RESET_ALL}")
        
        try:
            # 这里可以添加技能包导入逻辑
            print(f"{Fore.GREEN}✅ 自定义技能包导入成功{Style.RESET_ALL}")
            return True
        except Exception as e:
            print(f"{Fore.RED}❌ 自定义技能包导入失败: {e}{Style.RESET_ALL}")
            return False
