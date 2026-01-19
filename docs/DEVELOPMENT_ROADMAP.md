# 增值税发票OCR项目开发路线图

## 🎯 项目目标

构建一个高准确率（98%）的增值税发票OCR识别系统，支持：
- 多引擎协调（PaddleOCR主 + EasyOCR备 + 手写体专用）
- AI智能校对（DeepSeek/Kimi）
- 人工复核机制
- 结构化字段提取（发票号、金额、日期、开票单位、备注）

---

## 📅 开发阶段

### 🔹 第一步：大模型API连通性测试（今天完成）

**目标**: 确保DeepSeek或Kimi API配置正确并可用

**需要做的**:
1. 安装最小依赖
2. 配置环境变量
3. 编写API测试脚本
4. 验证连通性

**预计时间**: 30分钟

**交付物**:
- ✅ 环境变量配置文件 `.env`
- ✅ API测试脚本 `tests/test_api.py`
- ✅ 测试通过的截图或日志

**详细步骤**: 见下文"第一步详细指南"

---

### 🔹 第二步：OCR引擎集成（明天）

**目标**: 集成PaddleOCR和EasyOCR，实现基础识别

**需要做的**:
1. 安装OCR依赖（注意numpy版本）
2. 编写OCR引擎封装类
3. 测试单引擎识别
4. 验证识别准确率

**预计时间**: 2-3小时

**交付物**:
- ✅ OCR引擎封装 `src/ocr/base_engine.py`
- ✅ PaddleOCR实现 `src/ocr/paddle_engine.py`
- ✅ EasyOCR实现 `src/ocr/easy_engine.py`
- ✅ 测试脚本 `tests/test_ocr.py`

---

### 🔹 第三步：主从协调 + AI校对（第3天）

**目标**: 实现多引擎协调和AI智能校对

**需要做的**:
1. 实现主从引擎协调逻辑
2. 集成手写体识别模型
3. 实现AI校对模块
4. 实现差异检测

**预计时间**: 4-5小时

**交付物**:
- ✅ 引擎协调器 `src/ocr/coordinator.py`
- ✅ AI校对模块 `src/ai/corrector.py`
- ✅ 差异检测 `src/ai/diff_analyzer.py`
- ✅ 集成测试 `tests/test_coordination.py`

---

### 🔹 第四步：字段提取 + 复核机制（第4天）

**目标**: 实现发票字段提取和人工复核

**需要做的**:
1. 定义发票字段模板
2. 实现字段提取逻辑
3. 实现复核队列管理
4. 提供复核API接口

**预计时间**: 3-4小时

**交付物**:
- ✅ 字段提取器 `src/extraction/invoice_extractor.py`
- ✅ 复核队列 `src/review/queue_manager.py`
- ✅ 完整流程测试 `tests/test_full_pipeline.py`

---

### 🔹 第五步：优化和测试（第5天）

**目标**: 使用真实发票测试，优化准确率

**需要做的**:
1. 准备测试发票样本
2. 批量测试
3. 分析错误案例
4. 调优参数

**预计时间**: 2-3小时

---

## 📝 第一步详细指南：大模型API连通性测试

### 1.1 安装最小依赖

在您的本地环境执行：

```bash
# 创建虚拟环境（推荐）
python3.11 -m venv venv
source venv/bin/activate  # Linux/Mac
# 或 venv\Scripts\activate  # Windows

# 安装最小依赖
pip install openai python-dotenv pydantic loguru requests
```

### 1.2 配置环境变量

**步骤1**: 复制环境变量模板

```bash
cp .env.example .env
```

**步骤2**: 编辑 `.env` 文件

```bash
# 选择您的AI提供商
AI_PROVIDER=deepseek  # 或 kimi

# DeepSeek配置（如果使用DeepSeek）
DEEPSEEK_API_KEY=sk-your-deepseek-api-key-here
DEEPSEEK_BASE_URL=https://api.deepseek.com/v1
DEEPSEEK_MODEL=deepseek-chat

# Kimi配置（如果使用Kimi）
KIMI_API_KEY=sk-your-kimi-api-key-here
KIMI_BASE_URL=https://api.moonshot.cn/v1
KIMI_MODEL=moonshot-v1-8k
```

### 1.3 运行API测试

```bash
cd invoice-ocr-system
python tests/test_api.py
```

### 1.4 预期输出

如果配置正确，您应该看到：

```
======================================================================
【1】配置加载测试
======================================================================
✅ 配置验证通过
AI提供商: deepseek

======================================================================
【2】DeepSeek API连通性测试
======================================================================
正在初始化DeepSeek客户端...
正在发送测试请求...

✅ DeepSeek API连通性测试成功!

测试提示: 请用一句话介绍你自己。
AI响应: 我是DeepSeek，一个专注于提供高质量AI服务的助手...

======================================================================
【3】OCR校对场景测试
======================================================================
原始OCR结果:
发票号码: 1234567B
金额: ￥1,0OO.00

✅ OCR校对测试成功!

校对后结果:
发票号码: 12345678
金额: ￥1,000.00

======================================================================
🎉 所有测试通过!
======================================================================
```

---

## 🗂️ 项目结构

```
invoice-ocr-system/
├── config/
│   ├── __init__.py
│   └── settings.py          # 配置管理
├── src/
│   ├── ai/                  # AI模块
│   │   ├── __init__.py
│   │   ├── client.py        # AI客户端（DeepSeek/Kimi）
│   │   ├── corrector.py     # AI校对器
│   │   └── diff_analyzer.py # 差异分析
│   ├── ocr/                 # OCR模块
│   │   ├── __init__.py
│   │   ├── base_engine.py   # OCR引擎基类
│   │   ├── paddle_engine.py # PaddleOCR实现
│   │   ├── easy_engine.py   # EasyOCR实现
│   │   └── coordinator.py   # 引擎协调器
│   ├── preprocessing/       # 预处理模块
│   │   ├── __init__.py
│   │   └── image_processor.py
│   ├── extraction/          # 字段提取模块
│   │   ├── __init__.py
│   │   └── invoice_extractor.py
│   └── review/              # 复核模块
│       ├── __init__.py
│       └── queue_manager.py
├── tests/
│   ├── __init__.py
│   ├── test_api.py          # 第一步：API测试
│   ├── test_ocr.py          # 第二步：OCR测试
│   ├── test_coordination.py # 第三步：协调测试
│   └── test_full_pipeline.py # 第四步：完整流程
├── data/
│   ├── uploads/             # 上传的发票图片
│   ├── outputs/             # 识别结果
│   └── review_queue/        # 复核队列
├── docs/
│   ├── DEPENDENCY_COMPATIBILITY.md  # 依赖兼容性
│   ├── DEVELOPMENT_ROADMAP.md       # 开发路线图（本文档）
│   └── API_GUIDE.md                 # API使用指南
├── .env.example             # 环境变量模板
├── .env                     # 环境变量（不提交到Git）
├── .gitignore
├── requirements.txt         # 依赖列表
└── README.md
```

---

## 📊 进度追踪

| 阶段 | 状态 | 预计时间 | 实际时间 | 备注 |
|------|------|---------|---------|------|
| 第一步：API测试 | ⏳ 进行中 | 30分钟 | - | 今天完成 |
| 第二步：OCR集成 | ⏸️ 未开始 | 2-3小时 | - | 明天 |
| 第三步：协调+校对 | ⏸️ 未开始 | 4-5小时 | - | 第3天 |
| 第四步：提取+复核 | ⏸️ 未开始 | 3-4小时 | - | 第4天 |
| 第五步：优化测试 | ⏸️ 未开始 | 2-3小时 | - | 第5天 |

---

## 🎓 学习资源

### DeepSeek API文档
- 官网: https://platform.deepseek.com
- API文档: https://platform.deepseek.com/api-docs

### Kimi API文档
- 官网: https://platform.moonshot.cn
- API文档: https://platform.moonshot.cn/docs

### PaddleOCR文档
- GitHub: https://github.com/PaddlePaddle/PaddleOCR
- 文档: https://paddlepaddle.github.io/PaddleOCR

### EasyOCR文档
- GitHub: https://github.com/JaidedAI/EasyOCR
- 文档: https://www.jaided.ai/easyocr

---

## 💡 开发建议

### 1. 版本控制
```bash
git init
git add .
git commit -m "Initial commit"
```

### 2. 虚拟环境
始终使用虚拟环境，避免依赖冲突

### 3. 测试驱动
每个阶段都先写测试，再写实现

### 4. 增量开发
不要一次性实现所有功能，逐步迭代

### 5. 日志记录
使用loguru记录详细日志，方便调试

---

## 🚀 现在开始！

**第一步**: 请在您的本地环境执行以下命令

```bash
# 1. 进入项目目录
cd /path/to/invoice-ocr-system

# 2. 创建虚拟环境
python3.11 -m venv venv
source venv/bin/activate

# 3. 安装最小依赖
pip install openai python-dotenv pydantic loguru requests

# 4. 配置环境变量
cp .env.example .env
# 然后编辑 .env 文件，填入您的API密钥

# 5. 运行API测试
python tests/test_api.py
```

**完成第一步后，告诉我结果，我们继续第二步！** 🎉
