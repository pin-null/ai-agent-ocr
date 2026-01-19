"""
OCR引擎主从协调器
实现主引擎+备用引擎的协调逻辑
"""

from typing import Optional
from loguru import logger

from .base import OCRResponse
from .paddle_engine import PaddleOCREngine
from .easy_engine import EasyOCREngine


class OCRCoordinator:
    """OCR引擎协调器 - 实现主从方案A"""
    
    def __init__(
        self,
        use_gpu: bool = False,
        confidence_threshold: float = 0.85,
        enable_handwriting: bool = True,
        enable_fallback: bool = True
    ):
        """
        初始化OCR协调器
        
        Args:
            use_gpu: 是否使用GPU
            confidence_threshold: 置信度阈值，低于此值时使用备用引擎
            enable_handwriting: 是否启用手写体识别
            enable_fallback: 是否启用备用引擎（EasyOCR）
        """
        self.use_gpu = use_gpu
        self.confidence_threshold = confidence_threshold
        self.enable_handwriting = enable_handwriting
        self.enable_fallback = enable_fallback
        
        # 初始化主引擎（PaddleOCR）
        logger.info("初始化主引擎（PaddleOCR）...")
        self.primary_engine = PaddleOCREngine(
            use_gpu=use_gpu,
            lang='ch',
            enable_handwriting=enable_handwriting
        )
        
        # 初始化备用引擎（EasyOCR）
        self.fallback_engine = None
        if enable_fallback:
            logger.info("初始化备用引擎（EasyOCR）...")
            try:
                self.fallback_engine = EasyOCREngine(
                    use_gpu=use_gpu,
                    lang=['ch_sim', 'en']
                )
            except Exception as e:
                logger.warning(f"备用引擎初始化失败，将仅使用主引擎: {e}")
        
        logger.info(
            f"OCR协调器初始化完成 "
            f"(阈值={confidence_threshold}, 手写体={enable_handwriting}, "
            f"备用引擎={'启用' if enable_fallback else '禁用'})"
        )
    
    def recognize(
        self,
        image_path: str,
        detect_handwriting: bool = False
    ) -> OCRResponse:
        """
        识别图片中的文字（主从协调）
        
        Args:
            image_path: 图片路径
            detect_handwriting: 是否检测并使用手写体模型
            
        Returns:
            OCRResponse: 识别结果
        """
        logger.info(f"开始识别: {image_path}")
        
        # 第一步：使用主引擎（PaddleOCR）识别
        logger.info("使用主引擎（PaddleOCR）识别...")
        primary_result = self.primary_engine.recognize(
            image_path,
            use_handwriting=detect_handwriting
        )
        
        logger.info(
            f"主引擎识别完成: "
            f"平均置信度={primary_result.avg_confidence:.2f}, "
            f"阈值={self.confidence_threshold}"
        )
        
        # 第二步：判断是否需要使用备用引擎
        if primary_result.avg_confidence >= self.confidence_threshold:
            # 置信度高，直接返回主引擎结果
            logger.info("✅ 主引擎置信度高，直接使用主引擎结果")
            return primary_result
        
        # 置信度低，尝试使用备用引擎
        if not self.enable_fallback or not self.fallback_engine:
            logger.warning(
                f"⚠️ 主引擎置信度低({primary_result.avg_confidence:.2f})，"
                f"但备用引擎未启用，返回主引擎结果"
            )
            return primary_result
        
        logger.info(
            f"⚠️ 主引擎置信度低({primary_result.avg_confidence:.2f})，"
            f"启用备用引擎（EasyOCR）..."
        )
        
        # 第三步：使用备用引擎（EasyOCR）识别
        try:
            fallback_result = self.fallback_engine.recognize(image_path)
            
            logger.info(
                f"备用引擎识别完成: "
                f"平均置信度={fallback_result.avg_confidence:.2f}"
            )
            
            # 比较两个引擎的结果，选择置信度更高的
            if fallback_result.avg_confidence > primary_result.avg_confidence:
                logger.info(
                    f"✅ 备用引擎置信度更高 "
                    f"({fallback_result.avg_confidence:.2f} > "
                    f"{primary_result.avg_confidence:.2f})，使用备用引擎结果"
                )
                return fallback_result
            else:
                logger.info(
                    f"✅ 主引擎置信度仍然更高，使用主引擎结果"
                )
                return primary_result
                
        except Exception as e:
            logger.error(f"备用引擎识别失败: {e}，返回主引擎结果")
            return primary_result
    
    def recognize_with_handwriting_detection(
        self,
        image_path: str
    ) -> OCRResponse:
        """
        识别图片，自动检测手写体区域
        
        Args:
            image_path: 图片路径
            
        Returns:
            OCRResponse: 识别结果
        """
        # 先用普通模型识别
        result = self.recognize(image_path, detect_handwriting=False)
        
        # 如果置信度低且启用了手写体识别，尝试手写体模型
        if (result.avg_confidence < self.confidence_threshold and 
            self.enable_handwriting):
            logger.info("尝试使用手写体模型重新识别...")
            handwriting_result = self.primary_engine.recognize(
                image_path,
                use_handwriting=True
            )
            
            # 比较结果
            if handwriting_result.avg_confidence > result.avg_confidence:
                logger.info(
                    f"✅ 手写体模型效果更好 "
                    f"({handwriting_result.avg_confidence:.2f} > "
                    f"{result.avg_confidence:.2f})"
                )
                return handwriting_result
        
        return result
    
    def is_available(self) -> bool:
        """检查协调器是否可用"""
        return self.primary_engine.is_available()
    
    def get_status(self) -> dict:
        """获取协调器状态"""
        return {
            "primary_engine": str(self.primary_engine),
            "primary_available": self.primary_engine.is_available(),
            "fallback_engine": str(self.fallback_engine) if self.fallback_engine else None,
            "fallback_available": self.fallback_engine.is_available() if self.fallback_engine else False,
            "confidence_threshold": self.confidence_threshold,
            "handwriting_enabled": self.enable_handwriting,
            "fallback_enabled": self.enable_fallback,
        }
