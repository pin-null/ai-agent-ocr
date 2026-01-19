"""
OCR引擎基类
定义OCR引擎的统一接口
"""

from abc import ABC, abstractmethod
from typing import List, Dict, Tuple
from dataclasses import dataclass


@dataclass
class OCRResult:
    """OCR识别结果"""
    text: str  # 识别的文本
    confidence: float  # 置信度 (0-1)
    bbox: Tuple[int, int, int, int]  # 边界框 (x1, y1, x2, y2)
    
    
@dataclass
class OCRResponse:
    """OCR识别响应"""
    results: List[OCRResult]  # 所有识别结果
    full_text: str  # 完整文本（所有结果拼接）
    avg_confidence: float  # 平均置信度
    engine_name: str  # 使用的引擎名称
    processing_time: float  # 处理时间（秒）


class OCREngine(ABC):
    """OCR引擎基类"""
    
    def __init__(self, use_gpu: bool = False, lang: str = "ch"):
        """
        初始化OCR引擎
        
        Args:
            use_gpu: 是否使用GPU
            lang: 语言代码 (ch=中文, en=英文)
        """
        self.use_gpu = use_gpu
        self.lang = lang
        self.engine_name = self.__class__.__name__
        
    @abstractmethod
    def recognize(self, image_path: str) -> OCRResponse:
        """
        识别图片中的文字
        
        Args:
            image_path: 图片路径
            
        Returns:
            OCRResponse: 识别结果
        """
        pass
    
    @abstractmethod
    def is_available(self) -> bool:
        """
        检查引擎是否可用
        
        Returns:
            bool: 是否可用
        """
        pass
    
    def __str__(self) -> str:
        return f"{self.engine_name}(gpu={self.use_gpu}, lang={self.lang})"
