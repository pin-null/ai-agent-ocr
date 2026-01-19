"""
测试发票字段提取功能
"""

import sys
import os

# 添加项目根目录到路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.ocr.paddle_engine import PaddleOCREngine
from src.invoice import InvoiceExtractor
import json


def test_invoice_extraction():
    """测试发票提取"""
    
    print("=" * 70)
    print("测试发票字段提取")
    print("=" * 70)
    
    # 图片路径
    image_path = "/Users/Zhuanz/Downloads/invoice-ocr-system 2/data/test_images.png"
    
    if not os.path.exists(image_path):
        print(f"❌ 图片不存在: {image_path}")
        print("\n请确保图片路径正确:")
        print("  ~/invoice-ocr-system/data/test_images/test_images.png")
        return
    
    print(f"\n📷 图片路径: {image_path}")
    
    # 步骤1：初始化OCR引擎
    print("\n【步骤1】初始化OCR引擎...")
    try:
        ocr_engine = PaddleOCREngine(use_gpu=False, lang='ch')
        print("✅ OCR引擎初始化成功")
    except Exception as e:
        print(f"❌ OCR引擎初始化失败: {e}")
        return
    
    # 步骤2：识别图片
    print("\n【步骤2】识别发票图片...")
    print("   （首次运行会下载模型，请稍候...）")
    try:
        ocr_response = ocr_engine.recognize(image_path)
        print(f"✅ OCR识别完成")
        print(f"   - 识别文本行数: {len(ocr_response.results)}")
        print(f"   - 平均置信度: {ocr_response.avg_confidence:.2%}")
        print(f"   - 处理时间: {ocr_response.processing_time:.2f}秒")
    except Exception as e:
        print(f"❌ OCR识别失败: {e}")
        import traceback
        traceback.print_exc()
        return
    
    # 步骤3：显示识别的文本
    print("\n【步骤3】OCR识别结果:")
    print("-" * 70)
    for i, result in enumerate(ocr_response.results[:20], 1):  # 只显示前20行
        print(f"{i:2d}. {result.text:30s} (置信度: {result.confidence:.2%})")
    if len(ocr_response.results) > 20:
        print(f"... 还有 {len(ocr_response.results) - 20} 行")
    print("-" * 70)
    
    # 步骤4：提取发票字段
    print("\n【步骤4】提取发票字段...")
    try:
        extractor = InvoiceExtractor()
        invoice_data, needs_review = extractor.extract_with_confidence_threshold(
            ocr_response,
            threshold=0.85
        )
        print("✅ 字段提取完成")
    except Exception as e:
        print(f"❌ 字段提取失败: {e}")
        import traceback
        traceback.print_exc()
        return
    
    # 步骤5：显示提取结果
    print("\n【步骤5】提取结果:")
    print("=" * 70)
    print(invoice_data)
    print("=" * 70)
    
    # 步骤6：显示详细字段信息
    print("\n【步骤6】详细字段信息:")
    print("-" * 70)
    field_names = [
        ('发票代码', 'invoice_code'),
        ('发票号码', 'invoice_number'),
        ('开票日期', 'invoice_date'),
        ('购买方名称', 'buyer_name'),
        ('购买方税号', 'buyer_tax_id'),
        ('销售方名称', 'seller_name'),
        ('销售方税号', 'seller_tax_id'),
        ('合计金额', 'total_amount'),
        ('合计税额', 'total_tax'),
        ('价税合计', 'total_with_tax'),
    ]
    
    for display_name, field_name in field_names:
        field_data = getattr(invoice_data, field_name)
        if field_data.value:
            print(f"{display_name:12s}: {field_data.value:30s} (置信度: {field_data.confidence:.2%})")
        else:
            print(f"{display_name:12s}: {'[未提取]':30s}")
    print("-" * 70)
    
    # 步骤7：审核建议
    print("\n【步骤7】审核建议:")
    print(f"  是否需要人工审核: {'是 ⚠️' if needs_review else '否 ✅'}")
    print(f"  平均置信度: {invoice_data.get_average_confidence():.2%}")
    print(f"  数据完整性: {'完整 ✅' if invoice_data.is_complete() else '不完整 ⚠️'}")
    print(f"  金额验证: {'正确 ✅' if invoice_data.validate_amounts() else '异常 ⚠️'}")
    
    # 步骤8：保存结果
    print("\n【步骤8】保存结果...")
    output_file = "data/test_results/extraction_result.json"
    os.makedirs(os.path.dirname(output_file), exist_ok=True)
    
    try:
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(invoice_data.to_dict(), f, ensure_ascii=False, indent=2)
        print(f"✅ 结果已保存到: {output_file}")
    except Exception as e:
        print(f"⚠️  保存结果失败: {e}")
    
    print("\n" + "=" * 70)
    print("🎉 测试完成！")
    print("=" * 70)


if __name__ == "__main__":
    test_invoice_extraction()
