# Python 3.11 快速设置指南

## 🎉 Python 3.11 已安装成功！

您已经成功安装了Python 3.11，现在让我们重建虚拟环境并安装项目依赖。

---

## 📋 完整操作步骤

### 步骤1: 进入项目目录

```bash
cd /Users/Zhuanz/PycharmProjects/invoice-ocr-system
```

### 步骤2: 删除旧的虚拟环境

```bash
# 删除Python 3.12的虚拟环境
rm -rf .venv
```

### 步骤3: 使用Python 3.11创建新的虚拟环境

```bash
# 使用Homebrew安装的Python 3.11创建虚拟环境
/opt/homebrew/bin/python3.11 -m venv .venv
```

### 步骤4: 激活新的虚拟环境

```bash
source .venv/bin/activate
```

**重要**: 激活后，您的终端提示符应该变成：
```
(.venv) Zhuanz@MacBook-Pro invoice-ocr-system %
```

### 步骤5: 验证Python版本

```bash
python --version
```

**预期输出**: `Python 3.11.x`

如果显示的不是3.11，说明虚拟环境没有正确激活，请重新执行步骤4。

### 步骤6: 升级pip

```bash
python -m pip install --upgrade pip
```

### 步骤7: 安装第一步依赖（API测试）

```bash
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple openai python-dotenv pydantic pydantic-settings loguru requests tenacity
```

### 步骤8: 配置环境变量

```bash
# 复制配置模板
cp .env.example .env

# 使用文本编辑器打开.env文件
# 填入您的DeepSeek或Kimi API密钥
```

### 步骤9: 测试API连通性

```bash
python tests/test_api.py
```

**预期结果**: 
```
✅ DEEPSEEK API连通性测试成功!
🎉 第一步完成! 所有测试通过，您可以继续第二步了。
```

---

## 🚀 第二步：安装OCR依赖

**只有在第一步测试通过后，才继续第二步！**

### 步骤10: 安装numpy（必须先装！）

```bash
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple numpy==1.24.3
```

**这次应该不会报错了！** 因为我们使用的是Python 3.11。

### 步骤11: 安装图像处理库

```bash
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple Pillow opencv-python
```

### 步骤12: 安装PaddlePaddle（CPU版本）

```bash
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple paddlepaddle==2.6.0
```

### 步骤13: 安装PaddleOCR

```bash
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple paddleocr
```

### 步骤14: 安装EasyOCR

```bash
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple easyocr
```

**注意**: EasyOCR安装可能需要5-10分钟，因为需要下载深度学习模型。

### 步骤15: 安装其他依赖

```bash
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple shapely pyclipper
```

### 步骤16: 验证OCR安装

```bash
python -c "import numpy; print('✅ numpy:', numpy.__version__)"
python -c "import paddle; print('✅ PaddlePaddle:', paddle.__version__)"
python -c "import paddleocr; print('✅ PaddleOCR: OK')"
python -c "import easyocr; print('✅ EasyOCR: OK')"
```

### 步骤17: 测试OCR引擎

```bash
python tests/test_ocr.py
```

**预期结果**:
```
✅ PaddleOCR引擎: 可用
✅ EasyOCR引擎: 可用
✅ 主从协调器: 可用
🎉 第二步完成! OCR引擎集成成功
```

---

## 🎯 一键安装脚本（可选）

如果您想一次性安装所有依赖，可以使用我们准备的脚本：

### 第一步依赖

```bash
chmod +x install_deps.sh
./install_deps.sh
```

### 第二步依赖

```bash
chmod +x install_ocr_deps.sh
./install_ocr_deps.sh
```

---

## ✅ 验证清单

完成所有步骤后，请确认：

- [ ] Python版本是3.11.x
- [ ] 虚拟环境已激活（提示符显示`.venv`）
- [ ] API测试通过（`python tests/test_api.py`）
- [ ] numpy版本是1.24.3
- [ ] PaddlePaddle版本是2.6.0
- [ ] OCR测试通过（`python tests/test_ocr.py`）

---

## 🔧 常见问题

### Q: 虚拟环境激活后，python --version还是显示3.12？

A: 请确保：
1. 完全删除了旧的`.venv`目录
2. 使用完整路径创建虚拟环境：`/opt/homebrew/bin/python3.11 -m venv .venv`
3. 重新打开终端窗口

### Q: numpy安装还是报错？

A: 如果还是报`pkgutil.ImpImporter`错误，说明：
1. 虚拟环境没有正确使用Python 3.11
2. 运行`which python`检查路径，应该是`.venv/bin/python`

### Q: PaddleOCR下载模型失败？

A: 首次运行`test_ocr.py`时会自动下载模型（约150MB），如果失败：
1. 检查网络连接
2. 多试几次
3. 或使用VPN

---

## 🎊 完成后

当所有测试都通过后，恭喜您！项目环境已经完全搭建好了。

**下一步**: 我们将继续开发第三步：实现AI校对和字段提取功能。

---

## 📞 需要帮助？

如果在任何步骤遇到问题，请：
1. 复制完整的错误信息
2. 告诉我您执行到了哪一步
3. 我会帮您解决

---

**现在，请开始执行步骤1-9，完成第一步的API测试！** 🚀
