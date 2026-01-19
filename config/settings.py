"""
配置管理模块
"""

import os
from enum import Enum
from pathlib import Path
from typing import Optional
from pydantic_settings import BaseSettings
from pydantic import Field
from dotenv import load_dotenv

# 加载环境变量
env_path = Path(__file__).parent.parent / ".env"
load_dotenv(env_path, override=True)


class AIProvider(str, Enum):
    """AI提供商枚举"""
    DEEPSEEK = "deepseek"
    KIMI = "kimi"


class Settings(BaseSettings):
    """应用配置类"""
    
    # ==================== 应用基础配置 ====================
    app_name: str = Field(default="Invoice-OCR-System")
    app_version: str = Field(default="1.0.0")
    debug: bool = Field(default=False)
    
    # ==================== AI提供商配置 ====================
    ai_provider: AIProvider = Field(default=AIProvider.DEEPSEEK)
    
    # ==================== DeepSeek配置 ====================
    deepseek_api_key: Optional[str] = Field(default=None)
    deepseek_base_url: str = Field(default="https://api.deepseek.com/v1")
    deepseek_model: str = Field(default="deepseek-chat")
    deepseek_max_tokens: int = Field(default=2000)
    deepseek_temperature: float = Field(default=0.1)
    
    # ==================== Kimi配置 ====================
    kimi_api_key: Optional[str] = Field(default=None)
    kimi_base_url: str = Field(default="https://api.moonshot.cn/v1")
    kimi_model: str = Field(default="moonshot-v1-8k")
    kimi_max_tokens: int = Field(default=2000)
    kimi_temperature: float = Field(default=0.1)
    
    # ==================== OCR配置 ====================
    use_gpu: bool = Field(default=False)
    gpu_id: int = Field(default=0)
    ocr_confidence_threshold: float = Field(default=0.85)
    
    # ==================== AI校对配置 ====================
    ai_correction_weight: float = Field(default=0.5)
    diff_threshold: float = Field(default=0.3)
    
    # ==================== 日志配置 ====================
    log_level: str = Field(default="INFO")
    log_file: str = Field(default="logs/app.log")
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False
        extra = "allow"


# 创建全局配置实例
settings = Settings()


def validate_settings() -> tuple[bool, list[str]]:
    """
    验证配置有效性
    
    Returns:
        (是否有效, 错误列表)
    """
    errors = []
    
    # 检查AI提供商配置
    if settings.ai_provider == AIProvider.DEEPSEEK:
        if not settings.deepseek_api_key or settings.deepseek_api_key == "sk-your-deepseek-api-key-here":
            errors.append("DeepSeek API密钥未配置")
    elif settings.ai_provider == AIProvider.KIMI:
        if not settings.kimi_api_key or settings.kimi_api_key == "sk-your-kimi-api-key-here":
            errors.append("Kimi API密钥未配置")
    
    return len(errors) == 0, errors


def ensure_directories():
    """确保必要的目录存在"""
    directories = [
        "logs",
        "data/uploads",
        "data/outputs",
        "data/review_queue"
    ]
    
    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)
