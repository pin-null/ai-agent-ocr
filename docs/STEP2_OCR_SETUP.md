# 第二步：OCR引擎集成

## 🎉 第一步回顾

✅ API连通性测试成功！现在我们开始集成OCR引擎。

---

## 📋 第二步目标

集成OCR识别引擎，实现：
- ✅ PaddleOCR主引擎（中文发票识别优势）
- ✅ EasyOCR备用引擎（置信度低时使用）
- ✅ 手写体识别支持
- ✅ 主从协调机制

---

## ⚠️ 重要：安装顺序

**必须按照以下顺序安装，否则会出现版本冲突！**

### 步骤1: 安装numpy（必须先装！）

```bash
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple numpy==1.24.3
```

**为什么必须是1.24.3？**
- PaddlePaddle 2.6.0不支持numpy 2.x
- 必须使用numpy 1.x系列
- 1.24.3是最稳定的版本

### 步骤2: 安装图像处理库

```bash
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple Pillow opencv-python
```

### 步骤3: 安装PaddlePaddle

**CPU版本（您当前使用）**:
```bash
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple paddlepaddle==2.6.0
```

**GPU版本（如果您的另一台机器有CUDA）**:
```bash
# CUDA 11.8
python -m pip install paddlepaddle-gpu==2.6.0 -i https://pypi.tuna.tsinghua.edu.cn/simple

# CUDA 12.0
python -m pip install paddlepaddle-gpu==2.6.0.post120 -f https://www.paddlepaddle.org.cn/whl/linux/mkl/avx/stable.html
```

### 步骤4: 安装PaddleOCR

```bash
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple paddleocr
```

### 步骤5: 安装EasyOCR

```bash
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple easyocr
```

### 步骤6: 安装其他依赖

```bash
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple shapely pyclipper
```

---

## 🚀 一键安装脚本

我已经为您准备了一键安装脚本：

```bash
./install_ocr_deps.sh
```

这个脚本会：
- ✅ 按正确顺序安装所有依赖
- ✅ 使用清华镜像源
- ✅ 验证安装结果
- ✅ 下载OCR模型

---

## 📦 或使用requirements文件

```bash
# 方式A：分步安装（推荐，更安全）
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple numpy==1.24.3
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple -r requirements-step2.txt

# 方式B：一次性安装（可能会有冲突）
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple -r requirements-step2.txt
```

---

## ✅ 验证安装

安装完成后，运行以下命令验证：

```bash
python -c "import numpy; print('✅ numpy:', numpy.__version__)"
python -c "import cv2; print('✅ opencv:', cv2.__version__)"
python -c "import PIL; print('✅ Pillow:', PIL.__version__)"
python -c "import paddle; print('✅ PaddlePaddle:', paddle.__version__)"
python -c "import paddleocr; print('✅ PaddleOCR: OK')"
python -c "import easyocr; print('✅ EasyOCR: OK')"
```

预期输出：
```
✅ numpy: 1.24.3
✅ opencv: 4.8.x
✅ Pillow: 10.x.x
✅ PaddlePaddle: 2.6.0
✅ PaddleOCR: OK
✅ EasyOCR: OK
```

---

## 🧪 测试OCR引擎

安装完成后，运行OCR测试：

```bash
python tests/test_ocr.py
```

这个测试会：
1. 初始化PaddleOCR引擎
2. 初始化EasyOCR引擎
3. 测试主从协调器
4. 识别测试图片
5. 显示识别结果和置信度

---

## 📊 预期结果

```
======================================================================
【1】PaddleOCR引擎初始化
======================================================================
✅ PaddleOCR引擎初始化成功
✅ 支持中文识别
✅ 支持手写体识别

======================================================================
【2】EasyOCR引擎初始化
======================================================================
✅ EasyOCR引擎初始化成功
✅ 支持中文和英文

======================================================================
【3】主从协调器测试
======================================================================
✅ 主从协调器初始化成功
✅ 置信度阈值: 0.85

======================================================================
【4】OCR识别测试
======================================================================
识别文本: 增值税发票
发票号码: No.12345678
金额: ¥1,234.56
日期: 2025-11-25

平均置信度: 0.92
使用引擎: PaddleOCR

✅ OCR识别测试成功!

======================================================================
🎉 第二步完成! OCR引擎集成成功，可以继续第三步了。
======================================================================
```

---

## 🔧 常见问题

### Q1: numpy版本冲突

**错误**:
```
ERROR: paddlepaddle 2.6.0 requires numpy<2.0.0,>=1.13, but you have numpy 2.1.0
```

**解决**:
```bash
pip install numpy==1.24.3 --force-reinstall
```

### Q2: PaddleOCR下载模型失败

**错误**:
```
Downloading model failed
```

**解决**:
模型会在首次使用时自动下载，如果下载失败：
1. 检查网络连接
2. 使用代理或VPN
3. 手动下载模型（见下文）

### Q3: EasyOCR安装时间长

EasyOCR会下载深度学习模型，可能需要5-10分钟，请耐心等待。

### Q4: GPU版本如何选择？

查看CUDA版本：
```bash
nvcc --version
```

- CUDA 11.x → 使用 `paddlepaddle-gpu==2.6.0`
- CUDA 12.x → 使用 `paddlepaddle-gpu==2.6.0.post120`

---

## 📥 手动下载模型（可选）

如果自动下载失败，可以手动下载：

### PaddleOCR模型

```bash
mkdir -p ~/.paddleocr/whl/

# 下载检测模型
wget https://paddleocr.bj.bcebos.com/PP-OCRv4/chinese/ch_PP-OCRv4_det_infer.tar -O ~/.paddleocr/whl/det.tar
tar -xf ~/.paddleocr/whl/det.tar -C ~/.paddleocr/whl/

# 下载识别模型
wget https://paddleocr.bj.bcebos.com/PP-OCRv4/chinese/ch_PP-OCRv4_rec_infer.tar -O ~/.paddleocr/whl/rec.tar
tar -xf ~/.paddleocr/whl/rec.tar -C ~/.paddleocr/whl/

# 下载方向分类器
wget https://paddleocr.bj.bcebos.com/dygraph_v2.0/ch/ch_ppocr_mobile_v2.0_cls_infer.tar -O ~/.paddleocr/whl/cls.tar
tar -xf ~/.paddleocr/whl/cls.tar -C ~/.paddleocr/whl/
```

### EasyOCR模型

EasyOCR模型会在首次使用时自动下载到 `~/.EasyOCR/model/`

---

## 💾 磁盘空间需求

- PaddleOCR模型: ~150MB
- EasyOCR模型: ~500MB
- 依赖包: ~1GB
- **总计**: 约1.5-2GB

---

## 🎯 下一步

安装完成并测试通过后，我们将进行：

**第三步**: 实现AI校对和字段提取
- 结合大模型进行智能校对
- 提取发票关键字段（发票号、金额、日期等）
- 实现差异检测和人工复核触发

---

## 📚 参考资料

- PaddleOCR文档: https://github.com/PaddlePaddle/PaddleOCR
- EasyOCR文档: https://github.com/JaidedAI/EasyOCR
- PaddlePaddle安装: https://www.paddlepaddle.org.cn/install/quick

---

**准备好了吗？运行安装脚本开始第二步！** 🚀

```bash
./install_ocr_deps.sh
```
