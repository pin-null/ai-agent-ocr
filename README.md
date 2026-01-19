# 增值税发票OCR识别系统

一个高准确率（目标98%）的增值税发票OCR识别系统，采用多引擎协调和AI智能校对技术。

## 🌟 核心特性

- **多引擎协调**: PaddleOCR（主）+ EasyOCR（备）+ 手写体专用模型
- **AI智能校对**: 支持DeepSeek/Kimi API，自动修正识别错误
- **人工复核机制**: AI校对差异大时自动触发复核队列
- **结构化提取**: 自动提取发票号、金额、日期、开票单位、备注
- **高准确率**: 目标识别准确率98%，手写体尽量高
- **灵活部署**: 支持CPU/GPU，本地开发和生产部署

## 📋 系统架构

```
图像预处理 → OCR识别（主从协调） → AI智能校对 → 差异检测 → 字段提取 → 输出/复核
                ↓                        ↓
        PaddleOCR(主)              DeepSeek/Kimi
        EasyOCR(备)                AI校对
        手写体专用
```

## 🚀 快速开始

### 环境要求

- **Python 3.11.x**（强烈推荐，必须！）
  - ⚠️ **不支持 Python 3.12**（PaddlePaddle 2.6.0 不兼容）
  - ✅ 支持 Python 3.8 - 3.11
  - 详见：[Python版本要求说明](README_PYTHON_VERSION.md)
- CPU或GPU（GPU可选，用于加速）
- DeepSeek或Kimi API密钥

### 第一步：安装最小依赖

```bash
# 创建虚拟环境
python3.11 -m venv venv
source venv/bin/activate  # Linux/Mac
# 或 venv\Scripts\activate  # Windows

# 安装最小依赖（用于测试API）
pip install openai python-dotenv pydantic pydantic-settings loguru requests tenacity
```

### 第二步：配置环境变量

```bash
# 复制配置模板
cp .env.example .env

# 编辑.env文件，填入您的API密钥
# AI_PROVIDER=deepseek
# DEEPSEEK_API_KEY=sk-your-api-key-here
```

### 第三步：测试API连通性

```bash
python tests/test_api.py
```

如果看到 "🎉 第一步完成! 所有测试通过"，说明API配置正确！

### 第四步：安装OCR依赖（可选）

```bash
# 重要：先安装numpy
pip install numpy==1.24.3

# 安装PaddlePaddle CPU版本
pip install paddlepaddle==2.6.0

# 安装OCR引擎
pip install paddleocr==2.7.3 easyocr==1.7.1

# 安装图像处理库
pip install opencv-python==4.9.0.80 Pillow==10.2.0
```

## 📚 开发路线图

详见 [docs/DEVELOPMENT_ROADMAP.md](docs/DEVELOPMENT_ROADMAP.md)

### 开发阶段

- [x] 第一步：大模型API连通性测试（30分钟）
- [ ] 第二步：OCR引擎集成（2-3小时）
- [ ] 第三步：主从协调 + AI校对（4-5小时）
- [ ] 第四步：字段提取 + 复核机制（3-4小时）
- [ ] 第五步：优化和测试（2-3小时）

## 📊 项目结构

```
invoice-ocr-system/
├── config/
│   └── settings.py          # 配置管理
├── src/
│   ├── ai/                  # AI模块
│   │   ├── client.py        # AI客户端
│   │   ├── corrector.py     # AI校对器
│   │   └── diff_analyzer.py # 差异分析
│   ├── ocr/                 # OCR模块
│   │   ├── base_engine.py   # 引擎基类
│   │   ├── paddle_engine.py # PaddleOCR
│   │   ├── easy_engine.py   # EasyOCR
│   │   └── coordinator.py   # 引擎协调器
│   ├── preprocessing/       # 预处理
│   ├── extraction/          # 字段提取
│   └── review/              # 复核管理
├── tests/
│   ├── test_api.py          # API测试
│   ├── test_ocr.py          # OCR测试
│   └── test_full_pipeline.py # 完整流程
├── data/
│   ├── uploads/             # 上传图片
│   ├── outputs/             # 识别结果
│   └── review_queue/        # 复核队列
├── docs/
│   ├── DEPENDENCY_COMPATIBILITY.md  # 依赖兼容性
│   └── DEVELOPMENT_ROADMAP.md       # 开发路线图
├── .env.example             # 环境变量模板
├── requirements.txt         # 依赖列表
└── README.md
```

## 🔧 配置说明

### AI提供商

支持两种AI服务：

**DeepSeek**（推荐，性价比高）:
- 官网: https://platform.deepseek.com
- 价格: 约¥1/百万tokens
- 模型: deepseek-chat

**Kimi**（月之暗面）:
- 官网: https://platform.moonshot.cn
- 模型: moonshot-v1-8k

### OCR引擎

- **主引擎**: PaddleOCR（中文优势明显）
- **备用引擎**: EasyOCR（置信度<0.85时启用）
- **手写体**: PaddleOCR手写版

### 人工复核

- **触发条件**: AI校对前后差异 > 0.3
- **队列位置**: data/review_queue/
- **格式**: JSON + 原始图片

## 📝 使用示例

### 基础OCR识别

```python
from src.ocr.coordinator import OCRCoordinator

# 初始化协调器
coordinator = OCRCoordinator(use_gpu=False)

# 识别发票
import cv2
image = cv2.imread("invoice.jpg")
result = coordinator.recognize(image)

print(f"识别文本: {result.full_text}")
print(f"置信度: {result.avg_confidence}")
```

### AI校对

```python
from src.ai.client import get_ai_client
from src.ai.corrector import AICorrector

# 初始化AI校对器
client = get_ai_client()
corrector = AICorrector(client)

# 校对OCR结果
corrected = corrector.correct(ocr_result)
print(f"校对后: {corrected}")
```

## 🧪 测试

```bash
# 测试API连通性
python tests/test_api.py

# 测试OCR引擎
python tests/test_ocr.py

# 测试完整流程
python tests/test_full_pipeline.py
```

## 📄 依赖兼容性

详见 [docs/DEPENDENCY_COMPATIBILITY.md](docs/DEPENDENCY_COMPATIBILITY.md)

**关键要点**:
- ✅ Python 3.11完全兼容
- ⚠️ 必须使用numpy 1.24.3（不能用2.x）
- ✅ CPU环境所有依赖无冲突
- ✅ 可分阶段安装，降低风险

## 💡 常见问题

### Q: 必须要GPU吗？

A: 不需要。CPU版本完全可用，只是识别速度会慢一些。

### Q: DeepSeek和Kimi哪个好？

A: DeepSeek性价比更高（约¥1/百万tokens），推荐先用DeepSeek。

### Q: API调用会很贵吗？

A: 不会。每张发票约消耗500-1000 tokens，成本不到¥0.001。

### Q: 准确率能达到98%吗？

A: 通过多引擎协调 + AI校对 + 人工复核，可以达到甚至超过98%。

## 📧 联系方式

如有问题，请提交Issue或联系项目维护者。

## 📄 许可证

MIT License

---

**开始您的第一步**: 运行 `python tests/test_api.py` 🚀
