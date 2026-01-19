"""
发票数据模型
定义增值税发票的数据结构
"""

from dataclasses import dataclass,field
from typing import Optional,Dict
from datetime import datetime

@dataclass
class FieldData:
    """单个字段的数据"""
    value : Optional[str] = None #字段值
    confidence : float = 0.0 #置信度
    source : str = "ocr" #数据来源: ocr, ai_corrected, manual
    bbox : Optional[tuple] = None   #在图片中的位置

    def __str__(self):
        return  f"{self.value} （置信度:{self.confidence:.2f})"

@dataclass
class InvoiceData:
    """增值税发票完整数据"""

    # 基本信息
    invoice_code: FieldData = field(default_factory=FieldData)  # 发票代码
    invoice_number: FieldData = field(default_factory=FieldData)  # 发票号码
    invoice_date: FieldData = field(default_factory=FieldData)  # 开票日期

    # 购买方信息
    buyer_name: FieldData = field(default_factory=FieldData)  # 购买方名称
    buyer_tax_id: FieldData = field(default_factory=FieldData)  # 购买方税号
    buyer_address: FieldData = field(default_factory=FieldData)  # 购买方地址电话
    buyer_bank: FieldData = field(default_factory=FieldData)  # 购买方开户行及账号

    # 销售方信息
    seller_name: FieldData = field(default_factory=FieldData)  # 销售方名称
    seller_tax_id: FieldData = field(default_factory=FieldData)  # 销售方税号
    seller_address: FieldData = field(default_factory=FieldData)  # 销售方地址电话
    seller_bank: FieldData = field(default_factory=FieldData)  # 销售方开户行及账号

    # 金额信息
    total_amount: FieldData = field(default_factory=FieldData)  # 合计金额
    total_tax: FieldData = field(default_factory=FieldData)  # 合计税额
    total_with_tax: FieldData = field(default_factory=FieldData)  # 价税合计

    # 其他信息
    remarks: FieldData = field(default_factory=FieldData)  # 备注
    payee: FieldData = field(default_factory=FieldData)  # 收款人
    reviewer: FieldData = field(default_factory=FieldData)  # 复核人
    drawer: FieldData = field(default_factory=FieldData)  # 开票人

    # 元数据
    image_path: Optional[str] = None  # 原始图片路径
    processing_time: float = 0.0  # 处理耗时（秒）
    ocr_engine: str = ""  # 使用的OCR引擎
    created_at: datetime = field(default_factory=datetime.now)  # 创建时间

    def get_average_confidence(self) ->float:
        """计算所有字段的平均置信度"""
        confidences = []
        for field_name in self.get_field_names():
            field_data = getattr(self,field_name)
            if isinstance(field_data,FieldData) and field_data.value:confidences.append(field_data.confidence)

        return sum(confidences) / len(confidences) if confidences else 0.0

    def get_field_names(self) -> list:
        """获得所有字段名称"""
        return [
            'invoice_code', 'invoice_number', 'invoice_date',
            'buyer_name', 'buyer_tax_id', 'buyer_address', 'buyer_bank',
            'seller_name', 'seller_tax_id', 'seller_address', 'seller_bank',
            'total_amount', 'total_tax', 'total_with_tax',
            'remarks', 'payee', 'reviewer', 'drawer'
        ]

    def get_key_fields(self) -> list:
        """获取关键字段名称（用于判断是否需要人工审核）"""
        return [
            'invoice_code', 'invoice_number', 'invoice_date',
            'buyer_name', 'buyer_tax_id',
            'seller_name', 'seller_tax_id',
            'total_amount', 'total_tax', 'total_with_tax'
        ]

    def is_complete(self) -> bool:
        """检查关键字段是否完整"""
        for field_name in self.get_key_fields():
            field_data = getattr(self, field_name)
            if not field_data.value:
                return False
        return True

    def validate_amounts(self) -> bool:
        """验证金额计算是否正确（金额 + 税额 = 价税合计）"""
        try:
            if not all([
                self.total_amount.value,
                self.total_tax.value,
                self.total_with_tax.value
            ]):
                return True  # 如果字段缺失，跳过验证

            amount = float(self.total_amount.value.replace('¥', '').replace(',', ''))
            tax = float(self.total_tax.value.replace('¥', '').replace(',', ''))
            total = float(self.total_with_tax.value.replace('¥', '').replace(',', ''))

            # 允许0.01的误差（浮点数精度问题）
            return abs((amount + tax) - total) < 0.01
        except (ValueError, AttributeError):
            return True  # 如果转换失败，跳过验证



    def to_dict(self) -> Dict:
        """转换为字典格式"""
        result = {}
        for field_name in self.get_field_names():
            field_data = getattr(self, field_name)
            result[field_name] = {
                'value': field_data.value,
                'confidence': field_data.confidence,
                'source': field_data.source
            }

        result['metadata'] = {
            'image_path': self.image_path,
            'processing_time': self.processing_time,
            'ocr_engine': self.ocr_engine,
            'created_at': self.created_at.isoformat(),
            'average_confidence': self.get_average_confidence(),
            'is_complete': self.is_complete(),
            'amounts_valid': self.validate_amounts()
        }

        return result
