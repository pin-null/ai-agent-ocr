# Kimi视觉能力确认

## ✅ 确认结论

**Kimi API 确实支持图片输入！**

我已经访问Kimi官方文档并确认，Kimi提供了专门的视觉模型（Vision Models）。

---

## 📊 Kimi视觉模型列表

根据Kimi官方文档（https://platform.moonshot.cn/docs/guide/use-kimi-vision-model），以下模型支持图片输入：

| 模型名称 | 上下文长度 | 支持图片 | 说明 |
|---------|-----------|---------|------|
| `moonshot-v1-8k-vision-preview` | 8K | ✅ 是 | 8K上下文视觉模型 |
| `moonshot-v1-32k-vision-preview` | 32K | ✅ 是 | 32K上下文视觉模型 |
| `moonshot-v1-128k-vision-preview` | 128K | ✅ 是 | 128K上下文视觉模型 |
| `kimi-latest` | - | ✅ 是 | 最新版本（支持图片理解） |

---

## 💡 Kimi视觉模型能力

Kimi视觉模型能够理解：
- ✅ 图片文字（OCR）
- ✅ 图片颜色
- ✅ 物体形状
- ✅ 图片内容描述
- ✅ 图片中的结构化信息提取

**这正是我们发票OCR项目需要的能力！**

---

## 🔧 使用方法

### Python示例

```python
import os
import base64
from openai import OpenAI

client = OpenAI(
    api_key=os.environ.get("MOONSHOT_API_KEY"),
    base_url="https://api.moonshot.cn/v1",
)

# 读取图片
image_path = "invoice.jpg"
with open(image_path, "rb") as f:
    image_data = f.read()

# 编码为base64
image_url = f"data:image/jpeg;base64,{base64.b64encode(image_data).decode('utf-8')}"

# 发送请求
completion = client.chat.completions.create(
    model="moonshot-v1-8k-vision-preview",
    messages=[
        {"role": "system", "content": "你是Kimi。"},
        {
            "role": "user",
            "content": [
                {
                    "type": "image_url",
                    "image_url": {
                        "url": image_url,
                    },
                },
                {
                    "type": "text",
                    "text": "请提取这张增值税发票的关键信息：发票号、金额、日期、开票单位、备注",
                },
            ],
        },
    ],
)

print(completion.choices[0].message.content)
```

### 关键要点

1. **content格式**: 从`str`变为`List[Dict]`
2. **图片编码**: 使用base64编码
3. **多部分内容**: 图片和文字分别作为不同的part
4. **模型选择**: 必须使用vision-preview系列模型

---

## 💰 价格对比

| 提供商 | 模型 | 价格（每百万tokens） | 支持图片 |
|--------|------|---------------------|---------|
| DeepSeek | deepseek-chat | ¥0.28（输入）<br>¥0.42（输出） | ❌ 否 |
| Kimi | moonshot-v1-8k-vision-preview | ¥12（输入）<br>¥12（输出） | ✅ 是 |

**价格差异**: Kimi比DeepSeek贵约**40倍**

---

## 🎯 对您项目的影响

### 方案调整建议

既然Kimi支持图片输入，我们有两种方案：

#### 方案A: 纯Kimi视觉方案（最简单）

**架构**:
```
发票图片 → Kimi Vision API → 结构化结果
```

**优势**:
- ✅ 最简单（跳过OCR引擎）
- ✅ 直接从图片提取信息
- ✅ 可以进行视觉验证
- ✅ 准确率可能更高

**劣势**:
- ⚠️ 成本高（约¥0.012/张发票）
- ⚠️ 依赖API稳定性
- ⚠️ 无法离线使用

---

#### 方案B: 混合方案（推荐，性价比最高）

**架构**:
```
发票图片 → OCR识别 → 文本 → DeepSeek校对 → 结果
                              ↓
                    置信度低时 → Kimi Vision → 结果
```

**优势**:
- ✅ 成本低（大部分用DeepSeek）
- ✅ 准确率高（OCR + AI校对）
- ✅ Kimi作为兜底方案
- ✅ 灵活可控

**成本估算**:
- 90%的发票用DeepSeek: ¥0.001/张
- 10%的发票用Kimi: ¥0.012/张
- **平均成本**: 约¥0.002/张

---

#### 方案C: 纯DeepSeek方案（最省钱）

**架构**:
```
发票图片 → OCR识别 → 文本 → DeepSeek校对 → 结果
```

**优势**:
- ✅ 成本最低（¥0.001/张）
- ✅ 简单可靠

**劣势**:
- ⚠️ 无视觉验证能力
- ⚠️ 依赖OCR质量

---

## 📝 我的最终建议

### 推荐：**方案B（混合方案）**

**理由**:
1. **性价比最高**: 日常用DeepSeek（便宜），困难情况用Kimi（准确）
2. **准确率有保障**: OCR + AI校对 + Kimi兜底
3. **灵活可控**: 可以根据置信度动态选择
4. **符合您的需求**: 98%准确率 + 成本可控

### 实现策略

```python
def process_invoice(image_path):
    # 第一步：OCR识别
    ocr_result = ocr_coordinator.recognize(image_path)
    
    # 第二步：判断置信度
    if ocr_result.avg_confidence >= 0.90:
        # 高置信度：使用DeepSeek文本校对
        corrected = deepseek_corrector.correct(ocr_result.text)
        return corrected
    else:
        # 低置信度：使用Kimi视觉直接识别
        kimi_result = kimi_vision.extract(image_path)
        return kimi_result
```

---

## ✅ 项目配置更新

### 环境变量配置

```bash
# .env文件

# 主要AI提供商（用于文本校对）
AI_PROVIDER=deepseek
DEEPSEEK_API_KEY=sk-your-deepseek-key

# Kimi配置（用于视觉识别）
KIMI_API_KEY=sk-your-kimi-key
KIMI_VISION_MODEL=moonshot-v1-8k-vision-preview

# 置信度阈值（低于此值使用Kimi视觉）
OCR_CONFIDENCE_THRESHOLD=0.90
USE_KIMI_FALLBACK=true
```

---

## 🎉 总结

**我之前的信息是正确的！**

- ✅ Kimi确实支持图片输入
- ✅ 有专门的Vision模型系列
- ✅ 可以直接处理发票图片
- ✅ 能力完全满足您的需求

**但是**:
- ⚠️ 价格比DeepSeek贵40倍
- 💡 建议混合使用，性价比最高

---

## 📚 参考资料

- Kimi官方文档: https://platform.moonshot.cn/docs
- 使用视觉模型指南: https://platform.moonshot.cn/docs/guide/use-kimi-vision-model
- Kimi定价: https://platform.moonshot.cn/docs/pricing

---

**感谢您的质疑！这让我重新确认了信息的准确性。** ✅
