"""
PaddleOCR引擎实现
支持中文、英文、手写体识别

【修复版本】- 2025-12-07
1. 修复了 IndexError: string index out of range 错误
2. 增加了OCR结果格式验证
3. 增加了详细的调试日志
4. 增加了异常处理和错误恢复
"""

import time
from typing import Optional
from loguru import logger

from .base import OCREngine, OCRResult, OCRResponse


class PaddleOCREngine(OCREngine):
    """PaddleOCR引擎"""

    def __init__(
            self,
            use_gpu: bool = False,
            lang: str = "ch",
            enable_handwriting: bool = False
    ):
        """
        初始化PaddleOCR引擎

        Args:
            use_gpu: 是否使用GPU
            lang: 语言代码 (ch=中文, en=英文)
            enable_handwriting: 是否启用手写体识别
        """
        # 【重要】先设置device属性，再调用父类初始化
        self.device = "gpu:0" if use_gpu else "cpu"

        # 调用父类初始化
        super().__init__(use_gpu, lang)

        # 设置其他属性
        self.enable_handwriting = enable_handwriting
        self._ocr = None
        self._ocr_handwriting = None

        # 初始化OCR引擎
        self._initialize()

    def _initialize(self):
        """初始化PaddleOCR"""
        try:
            from paddleocr import PaddleOCR

            # 初始化普通OCR（新版PaddleOCR参数）
            self._ocr = PaddleOCR(
                use_angle_cls=True,  # 使用方向分类器
                lang=self.lang,
                device=self.device,  # 使用device参数替代use_gpu
                enable_mkldnn=True if not self.use_gpu else False,  # CPU模式启用MKL-DNN加速
                cpu_threads=4,  # CPU线程数
                show_log=False  # 关闭PaddleOCR的日志输出
            )
            logger.info(f"PaddleOCR引擎初始化成功 (Device={self.device}, Lang={self.lang})")

            # 如果启用手写体识别，初始化手写体模型
            if self.enable_handwriting:
                self._ocr_handwriting = PaddleOCR(
                    use_angle_cls=True,
                    lang=self.lang,
                    device=self.device,
                    enable_mkldnn=True if not self.use_gpu else False,
                    cpu_threads=4,
                    show_log=False
                )
                logger.info("PaddleOCR手写体引擎初始化成功")

        except Exception as e:
            logger.error(f"PaddleOCR引擎初始化失败: {e}")
            raise

    def recognize(
            self,
            image_path: str,
            use_handwriting: bool = False
    ) -> OCRResponse:
        """
        识别图片中的文字

        Args:
            image_path: 图片路径
            use_handwriting: 是否使用手写体模型

        Returns:
            OCRResponse: 识别结果
        """
        start_time = time.time()

        try:
            # 验证图片路径
            import os
            if not os.path.exists(image_path):
                logger.error(f"图片文件不存在: {image_path}")
                raise FileNotFoundError(f"图片文件不存在: {image_path}")

            # 选择使用的OCR引擎
            ocr_engine = self._ocr_handwriting if (use_handwriting and self._ocr_handwriting) else self._ocr

            # 执行OCR识别
            logger.debug(f"开始OCR识别: {image_path}")
            result = ocr_engine.ocr(image_path, cls=True)

            # 【关键修复】添加调试日志
            logger.debug(f"OCR原始结果类型: {type(result)}")
            if result:
                logger.debug(f"result长度: {len(result)}")
                if len(result) > 0:
                    logger.debug(f"result[0]类型: {type(result[0])}")
                    if result[0]:
                        logger.debug(f"result[0]长度: {len(result[0])}")

            # 解析结果
            ocr_results = []
            full_text_parts = []
            confidences = []

            # 【关键修复】增加结果验证
            if result and result[0]:
                # 验证result[0]是列表而不是字符串或其他类型
                if not isinstance(result[0], list):
                    logger.warning(f"OCR返回结果格式异常: 期望list,实际{type(result[0])}")
                    logger.warning(f"异常结果内容: {result[0]}")
                    # 返回空结果
                    return OCRResponse(
                        results=[],
                        full_text="",
                        avg_confidence=0.0,
                        engine_name=f"PaddleOCR{'(手写)' if use_handwriting else ''}",
                        processing_time=time.time() - start_time
                    )

                # 遍历识别结果
                for idx, line in enumerate(result[0]):
                    try:
                        # 【关键修复】验证line格式
                        if not isinstance(line, (list, tuple)) or len(line) < 2:
                            logger.warning(f"跳过异常行 {idx}: 格式不正确 - {type(line)}")
                            continue

                        # line格式: [bbox, (text, confidence)]
                        bbox = line[0]  # [[x1,y1], [x2,y2], [x3,y3], [x4,y4]]
                        text_info = line[1]  # (text, confidence)

                        # 【关键修复】验证text_info格式
                        if not isinstance(text_info, (list, tuple)) or len(text_info) < 2:
                            logger.warning(f"跳过异常行 {idx}: text_info格式不正确 - {type(text_info)}")
                            continue

                        text = text_info[0]
                        confidence = text_info[1]

                        # 【关键修复】验证数据类型
                        if not isinstance(text, str):
                            logger.warning(f"跳过异常行 {idx}: text不是字符串 - {type(text)}")
                            continue

                        if not isinstance(confidence, (int, float)):
                            logger.warning(f"跳过异常行 {idx}: confidence不是数字 - {type(confidence)}")
                            continue

                        # 转换bbox格式为 (x1, y1, x2, y2)
                        try:
                            x_coords = [point[0] for point in bbox]
                            y_coords = [point[1] for point in bbox]
                            bbox_tuple = (
                                int(min(x_coords)),
                                int(min(y_coords)),
                                int(max(x_coords)),
                                int(max(y_coords))
                            )
                        except (TypeError, IndexError, ValueError) as e:
                            logger.warning(f"跳过异常行 {idx}: bbox转换失败 - {e}")
                            # 使用默认bbox
                            bbox_tuple = (0, 0, 0, 0)

                        ocr_results.append(OCRResult(
                            text=text,
                            confidence=confidence,
                            bbox=bbox_tuple
                        ))

                        full_text_parts.append(text)
                        confidences.append(confidence)

                    except Exception as e:
                        logger.warning(f"解析行 {idx} 失败: {e}, 跳过该行")
                        continue

            # 计算平均置信度
            avg_confidence = sum(confidences) / len(confidences) if confidences else 0.0

            # 拼接完整文本
            full_text = '\n'.join(full_text_parts)

            processing_time = time.time() - start_time

            engine_name = f"PaddleOCR{'(手写)' if use_handwriting else ''}"

            logger.info(
                f"{engine_name}识别完成: "
                f"文本行数={len(ocr_results)}, "
                f"平均置信度={avg_confidence:.2%}, "
                f"耗时={processing_time:.2f}s"
            )

            return OCRResponse(
                results=ocr_results,
                full_text=full_text,
                avg_confidence=avg_confidence,
                engine_name=engine_name,
                processing_time=processing_time
            )

        except Exception as e:
            logger.error(f"PaddleOCR识别失败: {e}")
            import traceback
            logger.error(f"详细错误: {traceback.format_exc()}")
            raise

    def is_available(self) -> bool:
        """检查引擎是否可用"""
        return self._ocr is not None

    def recognize_region(
            self,
            image_path: str,
            bbox: tuple,
            use_handwriting: bool = False
    ) -> OCRResponse:
        """
        识别图片中指定区域的文字

        Args:
            image_path: 图片路径
            bbox: 区域边界框 (x1, y1, x2, y2)
            use_handwriting: 是否使用手写体模型

        Returns:
            OCRResponse: 识别结果
        """
        try:
            from PIL import Image

            # 裁剪图片
            img = Image.open(image_path)
            region = img.crop(bbox)

            # 保存临时文件
            import tempfile
            with tempfile.NamedTemporaryFile(suffix='.jpg', delete=False) as tmp:
                region.save(tmp.name)
                tmp_path = tmp.name

            # 识别裁剪区域
            result = self.recognize(tmp_path, use_handwriting=use_handwriting)

            # 删除临时文件
            import os
            os.remove(tmp_path)

            return result

        except Exception as e:
            logger.error(f"区域识别失败: {e}")
            raise
