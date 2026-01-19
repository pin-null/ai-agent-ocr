"""
发票字段提取器
从OCR识别结果中提取增值税发票的各个字段
"""

import re
from typing import List, Optional, Tuple
from loguru import logger

from ..ocr.base import OCRResponse, OCRResult
from .models import InvoiceData, FieldData


class InvoiceExtractor:
    """增值税发票字段提取器"""
    
    def __init__(self):
        """初始化提取器"""
        # 定义关键字模式
        self.patterns = {
            'invoice_code': r'发票代码[:：]?\s*(\d{10,12})',
            'invoice_number': r'发票号码[:：]?\s*(\d{8})',
            'invoice_date': r'开票日期[:：]?\s*(\d{4}年\d{1,2}月\d{1,2}日)',
            'buyer_name': r'(?:购买方|名\s*称)[:：]?\s*([^\n]+)',
            'buyer_tax_id': r'(?:购买方)?纳税人识别号[:：]?\s*([A-Z0-9]{15,20})',
            'seller_name': r'(?:销售方|名\s*称)[:：]?\s*([^\n]+)',
            'seller_tax_id': r'(?:销售方)?纳税人识别号[:：]?\s*([A-Z0-9]{15,20})',
            'total_amount': r'(?:合计|金额)[:：]?\s*[¥￥]?\s*([\d,]+\.?\d*)',
            'total_tax': r'(?:税额|税\s*额)[:：]?\s*[¥￥]?\s*([\d,]+\.?\d*)',
            'total_with_tax': r'(?:价税合计|小写)[:：]?\s*[¥￥]?\s*([\d,]+\.?\d*)',
        }
        
        # 定义关键字列表（用于关键字匹配）
        self.keywords = {
            'invoice_code': ['发票代码', '代码'],
            'invoice_number': ['发票号码', '号码'],
            'invoice_date': ['开票日期', '日期'],
            'buyer_name': ['购买方', '名称'],
            'buyer_tax_id': ['纳税人识别号', '税号'],
            'seller_name': ['销售方', '名称'],
            'seller_tax_id': ['纳税人识别号', '税号'],
            'total_amount': ['合计', '金额'],
            'total_tax': ['税额'],
            'total_with_tax': ['价税合计', '小写'],
            'remarks': ['备注'],
            'payee': ['收款人'],
            'reviewer': ['复核'],
            'drawer': ['开票人'],
        }
    
    def extract(self, ocr_response: OCRResponse) -> InvoiceData:
        """
        从OCR结果中提取发票字段
        
        Args:
            ocr_response: OCR识别结果
            
        Returns:
            InvoiceData: 提取的发票数据
        """
        logger.info(f"开始提取发票字段，OCR文本行数: {len(ocr_response.results)}")
        
        invoice_data = InvoiceData()
        invoice_data.ocr_engine = ocr_response.engine_name
        invoice_data.processing_time = ocr_response.processing_time
        
        # 拼接完整文本用于正则匹配
        full_text = ocr_response.full_text
        
        # 方法1：使用正则表达式提取
        self._extract_by_regex(full_text, invoice_data, ocr_response.results)
        
        # 方法2：使用关键字+位置关系提取（补充方法1未提取到的字段）
        self._extract_by_keywords(ocr_response.results, invoice_data)
        
        # 方法3：特殊处理金额字段（确保格式正确）
        self._normalize_amounts(invoice_data)
        
        logger.info(
            f"字段提取完成，平均置信度: {invoice_data.get_average_confidence():.2%}, "
            f"数据完整: {invoice_data.is_complete()}"
        )
        
        return invoice_data
    
    def _extract_by_regex(
        self, 
        full_text: str, 
        invoice_data: InvoiceData,
        ocr_results: List[OCRResult]
    ):
        """使用正则表达式提取字段"""
        for field_name, pattern in self.patterns.items():
            match = re.search(pattern, full_text)
            if match:
                value = match.group(1).strip()
                
                # 查找对应的OCR结果以获取置信度和位置
                field_data = self._find_field_in_results(value, ocr_results)
                field_data.value = value
                
                setattr(invoice_data, field_name, field_data)
                logger.debug(f"正则提取 {field_name}: {value}")
    
    def _extract_by_keywords(
        self, 
        ocr_results: List[OCRResult], 
        invoice_data: InvoiceData
    ):
        """使用关键字+位置关系提取字段"""
        for i, result in enumerate(ocr_results):
            text = result.text.strip()
            
            # 检查是否包含关键字
            for field_name, keywords in self.keywords.items():
                if any(keyword in text for keyword in keywords):
                    # 检查当前字段是否已经提取
                    current_field = getattr(invoice_data, field_name)
                    if current_field.value:
                        continue  # 已经提取过，跳过
                    
                    # 尝试从当前行或下一行提取值
                    value = self._extract_value_near_keyword(
                        text, keywords, ocr_results, i
                    )
                    
                    if value:
                        field_data = FieldData(
                            value=value,
                            confidence=result.confidence,
                            source='ocr',
                            bbox=result.bbox
                        )
                        setattr(invoice_data, field_name, field_data)
                        logger.debug(f"关键字提取 {field_name}: {value}")
    
    def _extract_value_near_keyword(
        self,
        text: str,
        keywords: List[str],
        ocr_results: List[OCRResult],
        current_index: int
    ) -> Optional[str]:
        """从关键字附近提取值"""
        # 尝试从当前行提取（关键字后面的内容）
        for keyword in keywords:
            if keyword in text:
                # 去掉关键字，提取后面的内容
                parts = text.split(keyword, 1)
                if len(parts) > 1:
                    value = parts[1].strip().lstrip('：:').strip()
                    if value and value not in keywords:
                        return value
        
        # 尝试从下一行提取
        if current_index + 1 < len(ocr_results):
            next_text = ocr_results[current_index + 1].text.strip()
            if next_text and next_text not in self._get_all_keywords():
                return next_text
        
        return None
    
    def _find_field_in_results(
        self, 
        value: str, 
        ocr_results: List[OCRResult]
    ) -> FieldData:
        """在OCR结果中查找字段，获取置信度和位置"""
        for result in ocr_results:
            if value in result.text:
                return FieldData(
                    value=value,
                    confidence=result.confidence,
                    source='ocr',
                    bbox=result.bbox
                )
        
        # 如果没找到，返回默认值
        return FieldData(
            value=value,
            confidence=0.5,  # 默认置信度
            source='ocr'
        )
    
    def _normalize_amounts(self, invoice_data: InvoiceData):
        """规范化金额字段格式"""
        amount_fields = ['total_amount', 'total_tax', 'total_with_tax']
        
        for field_name in amount_fields:
            field_data = getattr(invoice_data, field_name)
            if field_data.value:
                # 移除货币符号和逗号
                normalized = field_data.value.replace('¥', '').replace('￥', '')
                normalized = normalized.replace(',', '').strip()
                
                # 确保是有效的数字
                try:
                    float(normalized)
                    field_data.value = normalized
                except ValueError:
                    logger.warning(f"金额字段 {field_name} 格式不正确: {field_data.value}")
    
    def _get_all_keywords(self) -> set:
        """获取所有关键字集合"""
        all_keywords = set()
        for keywords in self.keywords.values():
            all_keywords.update(keywords)
        return all_keywords
    
    def extract_with_confidence_threshold(
        self, 
        ocr_response: OCRResponse,
        threshold: float = 0.85
    ) -> Tuple[InvoiceData, bool]:
        """
        提取发票字段并检查是否需要人工审核
        
        Args:
            ocr_response: OCR识别结果
            threshold: 置信度阈值
            
        Returns:
            (InvoiceData, bool): 发票数据和是否需要人工审核
        """
        invoice_data = self.extract(ocr_response)
        
        # 检查是否需要人工审核
        needs_review = False
        
        # 1. 检查平均置信度
        if invoice_data.get_average_confidence() < threshold:
            logger.warning(
                f"平均置信度 {invoice_data.get_average_confidence():.2%} "
                f"低于阈值 {threshold:.2%}，需要人工审核"
            )
            needs_review = True
        
        # 2. 检查关键字段是否完整
        if not invoice_data.is_complete():
            logger.warning("关键字段不完整，需要人工审核")
            needs_review = True
        
        # 3. 检查金额计算是否正确
        if not invoice_data.validate_amounts():
            logger.warning("金额计算不正确，需要人工审核")
            needs_review = True
        
        return invoice_data, needs_review
