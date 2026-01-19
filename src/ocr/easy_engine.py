"""
EasyOCR引擎实现
作为备用引擎，当PaddleOCR置信度低时使用
"""

import time
from typing import List
from loguru import logger

from .base import OCREngine, OCRResult, OCRResponse


class EasyOCREngine(OCREngine):
    """EasyOCR引擎"""
    
    def __init__(
        self,
        use_gpu: bool = False,
        lang: List[str] = None
    ):
        """
        初始化EasyOCR引擎
        
        Args:
            use_gpu: 是否使用GPU
            lang: 语言列表，默认['ch_sim', 'en']（简体中文+英文）
        """
        if lang is None:
            lang = ['ch_sim', 'en']
        
        # EasyOCR使用语言列表，不是单个语言代码
        super().__init__(use_gpu, lang='multi')
        self.device = "gpu:0" if use_gpu else "cpu"
        self.languages = lang
        self._reader = None
        self._initialize()
        
    def _initialize(self):
        """初始化EasyOCR"""
        try:
            import easyocr
            
            self._reader = easyocr.Reader(
                self.languages,
                gpu=self.use_gpu,
                verbose=False
            )
            
            logger.info(
                f"EasyOCR引擎初始化成功 "
                f"(GPU={self.use_gpu}, Lang={','.join(self.languages)})"
            )
            
        except Exception as e:
            logger.error(f"EasyOCR引擎初始化失败: {e}")
            raise
    
    def recognize(self, image_path: str) -> OCRResponse:
        """
        识别图片中的文字
        
        Args:
            image_path: 图片路径
            
        Returns:
            OCRResponse: 识别结果
        """
        start_time = time.time()
        
        try:
            # 执行OCR识别
            result = self._reader.readtext(image_path)
            
            # 解析结果
            ocr_results = []
            full_text_parts = []
            confidences = []
            
            for detection in result:
                # detection格式: (bbox, text, confidence)
                bbox = detection[0]  # [[x1,y1], [x2,y2], [x3,y3], [x4,y4]]
                text = detection[1]
                confidence = detection[2]
                
                # 转换bbox格式为 (x1, y1, x2, y2)
                x_coords = [point[0] for point in bbox]
                y_coords = [point[1] for point in bbox]
                bbox_tuple = (
                    int(min(x_coords)),
                    int(min(y_coords)),
                    int(max(x_coords)),
                    int(max(y_coords))
                )
                
                ocr_results.append(OCRResult(
                    text=text,
                    confidence=confidence,
                    bbox=bbox_tuple
                ))
                
                full_text_parts.append(text)
                confidences.append(confidence)
            
            # 计算平均置信度
            avg_confidence = sum(confidences) / len(confidences) if confidences else 0.0
            
            # 拼接完整文本
            full_text = '\n'.join(full_text_parts)
            
            processing_time = time.time() - start_time
            
            logger.info(
                f"EasyOCR识别完成: "
                f"文本行数={len(ocr_results)}, "
                f"平均置信度={avg_confidence:.2f}, "
                f"耗时={processing_time:.2f}s"
            )
            
            return OCRResponse(
                results=ocr_results,
                full_text=full_text,
                avg_confidence=avg_confidence,
                engine_name="EasyOCR",
                processing_time=processing_time
            )
            
        except Exception as e:
            logger.error(f"EasyOCR识别失败: {e}")
            raise
    
    def is_available(self) -> bool:
        """检查引擎是否可用"""
        return self._reader is not None
