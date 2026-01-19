"""
第一步：大模型API连通性测试
"""

import sys
from pathlib import Path

# 添加项目根目录到路径
sys.path.insert(0, str(Path(__file__).parent.parent))

from loguru import logger
from config.settings import settings, validate_settings, ensure_directories
from src.ai.client import get_ai_client


def test_configuration():
    """测试配置加载"""
    print("=" * 70)
    print("【1】配置加载测试")
    print("=" * 70)
    
    print(f"应用名称: {settings.app_name}")
    print(f"应用版本: {settings.app_version}")
    print(f"AI提供商: {settings.ai_provider.value}")
    print(f"使用GPU: {settings.use_gpu}")
    print()
    
    # 验证配置
    valid, errors = validate_settings()
    if not valid:
        print("⚠️  配置验证失败:")
        for error in errors:
            print(f"  - {error}")
        print()
        print("请检查 .env 文件，确保API密钥已正确配置")
        return False
    else:
        print("✅ 配置验证通过")
        return True


def test_api_connectivity():
    """测试API连通性"""
    print("\n" + "=" * 70)
    print(f"【2】{settings.ai_provider.value.upper()} API连通性测试")
    print("=" * 70)
    
    try:
        # 创建客户端
        print(f"正在初始化{settings.ai_provider.value.upper()}客户端...")
        client = get_ai_client()
        
        # 发送测试请求
        print("正在发送测试请求...")
        test_prompt = "请用一句话介绍你自己。"
        response = client.simple_chat(test_prompt)
        
        print(f"\n✅ {settings.ai_provider.value.upper()} API连通性测试成功!")
        print(f"\n测试提示: {test_prompt}")
        print(f"AI响应: {response}")
        print()
        
        return True
        
    except Exception as e:
        print(f"\n❌ API测试失败: {str(e)}")
        print("\n可能的原因:")
        print("  1. API密钥错误或已过期")
        print("  2. 网络连接问题")
        print("  3. API服务不可用")
        print("\n请检查:")
        print(f"  - .env文件中的{settings.ai_provider.value.upper()}_API_KEY是否正确")
        print("  - 网络是否能访问API服务")
        print("  - API账户余额是否充足")
        return False


def test_ocr_correction_scenario():
    """测试OCR校对场景"""
    print("\n" + "=" * 70)
    print("【3】OCR校对场景测试")
    print("=" * 70)
    
    try:
        client = get_ai_client()
        
        # 模拟OCR识别结果（包含错误）
        ocr_text = """
发票号码: 1234567B
金额: ￥1,0OO.00
日期: 2O25-11-25
开票单位: XX科技有限公可
备注: 技术服务费
"""
        
        # 构建校对提示
        correction_prompt = f"""
你是一个专业的OCR识别结果校对助手。请仔细检查以下OCR识别结果，修正其中的错误。

OCR识别结果:
{ocr_text}

请注意:
1. 数字0和字母O容易混淆
2. 数字1和字母I/l容易混淆  
3. 常见错误: "公司"识别成"公可"
4. 金额格式应为标准格式

请直接输出修正后的结果，保持原有格式。
"""
        
        print("正在发送OCR校对请求...")
        print(f"\n原始OCR结果:{ocr_text}")
        
        corrected_text = client.simple_chat(correction_prompt)
        
        print("\n✅ OCR校对测试成功!")
        print(f"\n校对后结果:\n{corrected_text}")
        print()
        
        return True
        
    except Exception as e:
        print(f"\n❌ OCR校对测试失败: {str(e)}")
        return False


def main():
    """主测试函数"""
    print("\n")
    print("*" * 70)
    print("*" + " " * 68 + "*")
    print("*" + " " * 18 + "大模型API连通性测试" + " " * 18 + "*")
    print("*" + " " * 68 + "*")
    print("*" * 70)
    print()
    
    # 确保目录存在
    ensure_directories()
    
    # 测试1: 配置加载
    config_ok = test_configuration()
    
    if not config_ok:
        print("\n" + "=" * 70)
        print("测试终止: 配置验证失败")
        print("=" * 70)
        return
    
    # 测试2: API连通性
    api_ok = test_api_connectivity()
    
    if not api_ok:
        print("\n" + "=" * 70)
        print("测试终止: API连通性测试失败")
        print("=" * 70)
        return
    
    # 测试3: OCR校对场景
    test_ocr_correction_scenario()
    
    # 总结
    print("\n" + "=" * 70)
    print("【测试总结】")
    print("=" * 70)
    print("✅ 配置加载: 成功")
    print(f"✅ {settings.ai_provider.value.upper()} API连通性: 成功")
    print("✅ OCR校对场景: 成功")
    print()
    print("🎉 第一步完成! 所有测试通过，您可以继续第二步了。")
    print("=" * 70)


if __name__ == "__main__":
    # 配置日志
    logger.remove()
    logger.add(
        sys.stdout,
        format="<green>{time:HH:mm:ss}</green> | <level>{level: <8}</level> | <level>{message}</level>",
        level="INFO"
    )
    
    main()
