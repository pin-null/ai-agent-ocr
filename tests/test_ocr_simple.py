"""
简化的OCR测试脚本
用于快速验证OCR引擎是否正常工作
"""

import sys
from pathlib import Path

# 添加项目根目录到路径
sys.path.insert(0, str(Path(__file__).parent.parent))

print("=" * 70)
print("  简化OCR测试")
print("=" * 70)

# 步骤1: 测试导入
print("\n【步骤1】测试导入模块...")
try:
    from src.ocr.paddle_engine import PaddleOCREngine
    print("✅ 成功导入 PaddleOCREngine")
except Exception as e:
    print(f"❌ 导入失败: {e}")
    sys.exit(1)

# 步骤2: 测试初始化（最简单的方式）
print("\n【步骤2】测试初始化 PaddleOCR...")
try:
    # 使用最简单的参数
    engine = PaddleOCREngine()
    print("✅ PaddleOCR引擎初始化成功")
    print(f"   - use_gpu: {engine.use_gpu}")
    print(f"   - lang: {engine.lang}")
    print(f"   - 引擎可用: {engine.is_available()}")
except Exception as e:
    print(f"❌ 初始化失败: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

# 步骤3: 测试EasyOCR
print("\n【步骤3】测试初始化 EasyOCR...")
try:
    from src.ocr.easy_engine import EasyOCREngine
    print("✅ 成功导入 EasyOCREngine")
    
    # 初始化（可能需要下载模型）
    print("   正在初始化（首次使用会下载模型，请稍候）...")
    easy_engine = EasyOCREngine()
    print("✅ EasyOCR引擎初始化成功")
    print(f"   - use_gpu: {easy_engine.use_gpu}")
    print(f"   - 引擎可用: {easy_engine.is_available()}")
except Exception as e:
    print(f"⚠️  EasyOCR初始化失败（可能是网络问题）: {e}")
    print("   这不影响PaddleOCR的使用")

# 步骤4: 测试协调器
print("\n【步骤4】测试主从协调器...")
try:
    from src.ocr.coordinator import OCRCoordinator
    print("✅ 成功导入 OCRCoordinator")
    
    coordinator = OCRCoordinator()
    print("✅ 主从协调器初始化成功")
    
    status = coordinator.get_status()
    print(f"\n协调器状态:")
    print(f"  - 主引擎: {status['primary_engine']}")
    print(f"  - 主引擎可用: {status['primary_available']}")
    print(f"  - 备用引擎: {status['fallback_engine']}")
    print(f"  - 备用引擎可用: {status['fallback_available']}")
    
except Exception as e:
    print(f"❌ 协调器初始化失败: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

# 总结
print("\n" + "=" * 70)
print("🎉 所有测试通过！OCR引擎已准备就绪")
print("=" * 70)
print("\n下一步:")
print("  1. 准备一张增值税发票图片")
print("  2. 运行: python tests/test_ocr.py <图片路径>")
print("  3. 查看识别结果")
print("")
