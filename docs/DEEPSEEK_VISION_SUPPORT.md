# DeepSeek模型视觉能力说明

## ❌ 重要结论

**`deepseek-chat` 和 `deepseek-reasoner` 模型目前 NOT 支持图片输入！**

这两个模型都是**纯文本模型**，只能处理文本输入和输出。

---

## 📊 DeepSeek API可用模型

根据DeepSeek官方API文档（https://api-docs.deepseek.com/），目前通过API可用的模型有：

| 模型名称 | 版本 | 类型 | 支持图片 |
|---------|------|------|---------|
| `deepseek-chat` | DeepSeek-V3.2-Exp (非思考模式) | 文本对话 | ❌ 否 |
| `deepseek-reasoner` | DeepSeek-V3.2-Exp (思考模式) | 推理对话 | ❌ 否 |

**特性支持**:
- ✅ JSON输出
- ✅ 函数调用 (仅deepseek-chat)
- ✅ 前缀补全
- ✅ FIM补全 (仅deepseek-chat)
- ❌ **图片/视觉输入**

---

## 🔍 DeepSeek的视觉模型

DeepSeek确实有视觉模型，但**不通过API提供**，包括：

### 1. DeepSeek-VL (Vision-Language)
- **类型**: 开源视觉语言模型
- **能力**: 图像理解 + 文本生成
- **获取方式**: 
  - GitHub: https://github.com/deepseek-ai/DeepSeek-VL
  - HuggingFace: https://huggingface.co/deepseek-ai/deepseek-vl-7b-chat
- **使用方式**: 需要本地部署或使用第三方托管服务
- **API可用性**: ❌ 不通过DeepSeek官方API提供

### 2. Janus / Janus-Pro
- **类型**: 统一的多模态理解和生成模型
- **能力**: 图像理解 + 图像生成
- **获取方式**:
  - GitHub: https://github.com/deepseek-ai/Janus
  - HuggingFace: https://huggingface.co/deepseek-ai/Janus-Pro-7B
- **使用方式**: 需要本地部署
- **API可用性**: ❌ 不通过DeepSeek官方API提供

### 3. DeepSeek-OCR
- **类型**: 专门的OCR视觉语言模型
- **能力**: 文档OCR识别
- **状态**: 研究阶段，尚未公开发布
- **API可用性**: ❌ 不可用

---

## 💡 对您的项目的影响

### 当前方案的问题

在我们的增值税发票OCR项目中，原计划使用DeepSeek API进行**AI智能校对**，但这个方案有一个关键限制：

**DeepSeek API只能处理文本，不能直接处理图片**

这意味着：
- ✅ **可以做**: OCR识别后的文本校对
- ❌ **不能做**: 直接从发票图片中提取信息
- ❌ **不能做**: 基于图片的视觉验证

### 推荐的解决方案

#### 方案1: 使用Kimi API（推荐）

**Kimi (月之暗面) 支持多模态输入！**

- **模型**: `moonshot-v1-8k` 或 `moonshot-v1-32k`
- **能力**: 文本 + 图片输入
- **价格**: 约¥12/百万tokens（比DeepSeek贵，但支持图片）
- **优势**: 
  - ✅ 可以直接处理发票图片
  - ✅ 可以进行视觉验证
  - ✅ 更准确的字段提取

**使用示例**:
```python
from openai import OpenAI
import base64

client = OpenAI(
    api_key="your-kimi-api-key",
    base_url="https://api.moonshot.cn/v1"
)

# 读取图片并编码
with open("invoice.jpg", "rb") as f:
    image_base64 = base64.b64encode(f.read()).decode()

# 发送请求（包含图片）
response = client.chat.completions.create(
    model="moonshot-v1-8k",
    messages=[
        {
            "role": "user",
            "content": [
                {"type": "text", "text": "请提取这张发票的关键信息"},
                {
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:image/jpeg;base64,{image_base64}"
                    }
                }
            ]
        }
    ]
)
```

---

#### 方案2: 混合使用（性价比最高）

**OCR引擎识别 + DeepSeek文本校对**

这是我们原计划的方案，仍然有效：

1. **第一步**: 使用PaddleOCR/EasyOCR识别发票图片 → 得到文本
2. **第二步**: 使用DeepSeek API校对文本 → 修正错误
3. **第三步**: 提取结构化字段

**优势**:
- ✅ 成本低（DeepSeek约¥1/百万tokens）
- ✅ 准确率高（OCR + AI校对）
- ✅ 不依赖视觉模型

**劣势**:
- ⚠️ 无法进行视觉验证
- ⚠️ 依赖OCR质量

---

#### 方案3: 本地部署DeepSeek-VL

如果您有GPU资源且对成本敏感：

**部署DeepSeek-VL开源模型**

- **硬件要求**: 
  - 7B模型: 至少16GB显存（您的RTX 4080可以）
  - 1.3B模型: 8GB显存即可
- **优势**:
  - ✅ 完全免费（除了电费）
  - ✅ 支持图片输入
  - ✅ 数据隐私
- **劣势**:
  - ⚠️ 需要部署和维护
  - ⚠️ 推理速度较慢
  - ⚠️ 效果可能不如API版本

---

## 🎯 针对您的项目的建议

### 推荐方案: **混合方案（方案2）**

**理由**:
1. **成本低**: DeepSeek文本校对成本极低
2. **准确率高**: PaddleOCR在中文发票上表现优秀
3. **简单可靠**: 不需要处理图片上传
4. **符合需求**: 您的需求重点是"高识别准确率"，不是"视觉理解"

### 架构调整

**原计划**:
```
图片 → OCR → 文本 → DeepSeek校对 → 结果
```

**保持不变！** 这个方案完全可行。

### 如果需要视觉能力

如果后续发现需要视觉验证（如检测发票是否为伪造、验证印章等），可以：

1. **切换到Kimi API** (配置已支持，只需改环境变量)
2. **增加本地DeepSeek-VL** (作为可选模块)

---

## 📝 配置说明

### 当前项目配置

您的项目**已经支持两种AI提供商**:

```bash
# .env文件

# 使用DeepSeek（纯文本校对）
AI_PROVIDER=deepseek
DEEPSEEK_API_KEY=sk-your-key

# 或使用Kimi（支持图片）
AI_PROVIDER=kimi
KIMI_API_KEY=sk-your-key
```

### 切换方式

只需修改`.env`文件中的`AI_PROVIDER`即可，代码无需修改。

---

## ✅ 总结

| 方案 | 成本 | 准确率 | 支持图片 | 推荐度 |
|------|------|--------|---------|--------|
| DeepSeek文本校对 | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ❌ | ⭐⭐⭐⭐⭐ |
| Kimi多模态 | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ✅ | ⭐⭐⭐⭐ |
| 本地DeepSeek-VL | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | ✅ | ⭐⭐⭐ |

**最终建议**: 
- 先用**DeepSeek文本校对**（方案2），成本低、效果好
- 如果后续需要视觉能力，切换到**Kimi**
- 项目代码已支持两者，切换只需改配置

---

## 🔗 参考资料

- DeepSeek API文档: https://api-docs.deepseek.com/
- DeepSeek-VL GitHub: https://github.com/deepseek-ai/DeepSeek-VL
- Kimi API文档: https://platform.moonshot.cn/docs
- Janus GitHub: https://github.com/deepseek-ai/Janus
