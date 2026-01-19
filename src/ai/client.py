"""
AI客户端模块
支持DeepSeek和Kimi API
"""

from typing import List, Dict
from openai import OpenAI
from loguru import logger
from tenacity import retry, stop_after_attempt, wait_exponential

from config.settings import settings, AIProvider


class AIClient:
    """AI客户端基类"""
    
    def __init__(
        self,
        api_key: str,
        base_url: str,
        model: str,
        max_tokens: int = 2000,
        temperature: float = 0.1
    ):
        """
        初始化AI客户端
        
        Args:
            api_key: API密钥
            base_url: API基础URL
            model: 模型名称
            max_tokens: 最大token数
            temperature: 温度参数
        """
        self.api_key = api_key
        self.base_url = base_url
        self.model = model
        self.max_tokens = max_tokens
        self.temperature = temperature
        
        # 初始化OpenAI客户端
        self.client = OpenAI(
            api_key=self.api_key,
            base_url=self.base_url
        )
        
        logger.info(f"AI客户端初始化成功: {base_url}, 模型: {model}")
    
    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=2, max=10)
    )
    def chat(
        self,
        messages: List[Dict[str, str]],
        **kwargs
    ) -> str:
        """
        发送聊天请求
        
        Args:
            messages: 消息列表
            **kwargs: 其他参数
            
        Returns:
            AI响应内容
        """
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                max_tokens=kwargs.get('max_tokens', self.max_tokens),
                temperature=kwargs.get('temperature', self.temperature)
            )
            
            return response.choices[0].message.content
        
        except Exception as e:
            logger.error(f"AI API调用失败: {str(e)}")
            raise
    
    def simple_chat(self, prompt: str, **kwargs) -> str:
        """
        简单聊天（单轮对话）
        
        Args:
            prompt: 用户提示
            **kwargs: 其他参数
            
        Returns:
            AI响应
        """
        messages = [{"role": "user", "content": prompt}]
        return self.chat(messages, **kwargs)


def get_ai_client() -> AIClient:
    """
    获取AI客户端实例
    
    Returns:
        AI客户端
    """
    if settings.ai_provider == AIProvider.DEEPSEEK:
        return AIClient(
            api_key=settings.deepseek_api_key,
            base_url=settings.deepseek_base_url,
            model=settings.deepseek_model,
            max_tokens=settings.deepseek_max_tokens,
            temperature=settings.deepseek_temperature
        )
    elif settings.ai_provider == AIProvider.KIMI:
        return AIClient(
            api_key=settings.kimi_api_key,
            base_url=settings.kimi_base_url,
            model=settings.kimi_model,
            max_tokens=settings.kimi_max_tokens,
            temperature=settings.kimi_temperature
        )
    else:
        raise ValueError(f"不支持的AI提供商: {settings.ai_provider}")
