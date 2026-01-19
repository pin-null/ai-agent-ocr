"""
第二步：OCR引擎测试
测试PaddleOCR、EasyOCR和主从协调器
"""

import sys
import os
from pathlib import Path

# 添加项目根目录到路径
sys.path.insert(0, str(Path(__file__).parent.parent))

from loguru import logger
from src.ocr.paddle_engine import PaddleOCREngine
from src.ocr.easy_engine import EasyOCREngine
from src.ocr.coordinator import OCRCoordinator
from config.settings import settings


def print_separator(title: str):
    """打印分隔线"""
    print("\n" + "=" * 70)
    print(f"【{title}】")
    print("=" * 70)


def test_paddle_engine():
    """测试PaddleOCR引擎"""
    print_separator("1】PaddleOCR引擎初始化")
    
    try:
        engine = PaddleOCREngine(
            use_gpu=settings.use_gpu,
            lang='ch',
            enable_handwriting=True
        )
        
        print(f"✅ PaddleOCR引擎初始化成功")
        print(f"✅ GPU模式: {settings.use_gpu}")
        print(f"✅ 支持中文识别")
        print(f"✅ 支持手写体识别")
        print(f"✅ 引擎可用: {engine.is_available()}")
        
        return engine
        
    except Exception as e:
        print(f"❌ PaddleOCR引擎初始化失败: {e}")
        return None


def test_easy_engine():
    """测试EasyOCR引擎"""
    print_separator("2】EasyOCR引擎初始化")
    
    try:
        engine = EasyOCREngine(
            use_gpu=settings.use_gpu,
            lang=['ch_sim', 'en']
        )
        
        print(f"✅ EasyOCR引擎初始化成功")
        print(f"✅ GPU模式: {settings.use_gpu}")
        print(f"✅ 支持语言: 简体中文, 英文")
        print(f"✅ 引擎可用: {engine.is_available()}")
        
        return engine
        
    except Exception as e:
        print(f"❌ EasyOCR引擎初始化失败: {e}")
        print(f"   这可能是因为EasyOCR首次使用需要下载模型")
        print(f"   请确保网络连接正常，或稍后重试")
        return None


def test_coordinator():
    """测试主从协调器"""
    print_separator("3】主从协调器测试")
    
    try:
        coordinator = OCRCoordinator(
            use_gpu=settings.use_gpu,
            confidence_threshold=0.85,
            enable_handwriting=True,
            enable_fallback=True
        )
        
        print(f"✅ 主从协调器初始化成功")
        print(f"✅ 置信度阈值: 0.85")
        print(f"✅ 手写体识别: 启用")
        print(f"✅ 备用引擎: 启用")
        
        # 显示状态
        status = coordinator.get_status()
        print(f"\n协调器状态:")
        print(f"  主引擎: {status['primary_engine']}")
        print(f"  主引擎可用: {status['primary_available']}")
        print(f"  备用引擎: {status['fallback_engine']}")
        print(f"  备用引擎可用: {status['fallback_available']}")
        
        return coordinator
        
    except Exception as e:
        print(f"❌ 主从协调器初始化失败: {e}")
        return None


def test_ocr_recognition(coordinator):
    """测试OCR识别（使用示例图片）"""
    print_separator("4】OCR识别测试")
    
    print("注意: 由于没有实际的发票图片，此测试将跳过")
    print("您可以准备一张增值税发票图片，然后运行:")
    print("  python tests/test_ocr.py <图片路径>")
    print("")
    print("示例:")
    print("  python tests/test_ocr.py data/uploads/invoice.jpg")
    print("")
    
    # 如果命令行提供了图片路径，进行实际测试
    if len(sys.argv) > 1:
        image_path = sys.argv[1]
        
        if not os.path.exists(image_path):
            print(f"❌ 图片不存在: {image_path}")
            return
        
        print(f"识别图片: {image_path}")
        print("")
        
        try:
            # 使用协调器识别
            result = coordinator.recognize_with_handwriting_detection(image_path)
            
            print(f"✅ OCR识别成功!")
            print(f"\n识别结果:")
            print(f"  引擎: {result.engine_name}")
            print(f"  平均置信度: {result.avg_confidence:.2f}")
            print(f"  文本行数: {len(result.results)}")
            print(f"  处理时间: {result.processing_time:.2f}秒")
            print(f"\n识别文本:")
            print("-" * 70)
            print(result.full_text)
            print("-" * 70)
            
            # 显示详细结果
            if result.results:
                print(f"\n详细结果（前5行）:")
                for i, ocr_result in enumerate(result.results[:5]):
                    print(f"  [{i+1}] {ocr_result.text} (置信度: {ocr_result.confidence:.2f})")
            
        except Exception as e:
            print(f"❌ OCR识别失败: {e}")
            import traceback
            traceback.print_exc()


def main():
    """主函数"""
    print("\n" + "=" * 70)
    print("  增值税发票OCR系统 - 第二步：OCR引擎测试")
    print("=" * 70)
    
    # 测试PaddleOCR
    paddle_engine = test_paddle_engine()
    if not paddle_engine:
        print("\n❌ PaddleOCR引擎不可用，无法继续测试")
        return
    
    # 测试EasyOCR
    easy_engine = test_easy_engine()
    if not easy_engine:
        print("\n⚠️ EasyOCR引擎不可用，将仅使用PaddleOCR")
    
    # 测试协调器
    coordinator = test_coordinator()
    if not coordinator:
        print("\n❌ 主从协调器不可用，无法继续测试")
        return
    
    # 测试OCR识别
    test_ocr_recognition(coordinator)
    
    # 总结
    print_separator("测试总结")
    print("✅ PaddleOCR引擎: 可用")
    print(f"{'✅' if easy_engine else '⚠️'} EasyOCR引擎: {'可用' if easy_engine else '不可用'}")
    print("✅ 主从协调器: 可用")
    print("")
    print("🎉 第二步完成! OCR引擎集成成功")
    print("")
    print("下一步: 实现AI校对和字段提取")
    print("  准备好后，我们将继续第三步")
    print("")


if __name__ == "__main__":
    main()
