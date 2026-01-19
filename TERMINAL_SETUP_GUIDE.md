# 终端完整设置指南

## 🎯 目标

在终端中使用Python 3.11重建虚拟环境并安装所有依赖，然后配置PyCharm使用新环境。

---

## ⚠️ 重要提示

**请先关闭PyCharm**，然后按照以下步骤在**系统终端**（Terminal.app）中操作。

---

## 📋 完整操作步骤

### 第一部分：在终端中设置环境

#### 步骤1: 打开系统终端

- 按 `Command + 空格`
- 输入 `Terminal`
- 按回车打开终端

#### 步骤2: 进入项目目录

```bash
cd "/Users/Zhuanz/Downloads/invoice-ocr-system 2"
```

**注意**：因为目录名有空格，所以用引号括起来。

#### 步骤3: 查看当前目录内容

```bash
ls -la
```

您应该看到：
- `.venv` 或 `venv` 目录（旧的虚拟环境）
- `src/` 目录
- `tests/` 目录
- `README.md` 等文件

#### 步骤4: 删除所有旧的虚拟环境

```bash
rm -rf .venv
rm -rf venv
```

#### 步骤5: 创建新的Python 3.11虚拟环境

```bash
/opt/homebrew/bin/python3.11 -m venv .venv
```

**等待几秒钟**，虚拟环境会被创建。

#### 步骤6: 激活虚拟环境

```bash
source .venv/bin/activate
```

**成功标志**：您的提示符会变成：
```
(.venv) Zhuanz@MacBook-Pro invoice-ocr-system 2 %
```

#### 步骤7: 验证Python版本

```bash
python --version
```

**必须显示**：`Python 3.11.x`

**如果显示的不是3.11**：
```bash
# 重新执行步骤5和6
deactivate
rm -rf .venv
/opt/homebrew/bin/python3.11 -m venv .venv
source .venv/bin/activate
python --version
```

#### 步骤8: 验证虚拟环境路径

```bash
which python
```

**应该显示**：
```
/Users/Zhuanz/Downloads/invoice-ocr-system 2/.venv/bin/python
```

#### 步骤9: 升级pip

```bash
python -m pip install --upgrade pip
```

---

### 第二部分：安装依赖

#### 步骤10: 安装第一步依赖（API测试）

```bash
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple openai python-dotenv pydantic pydantic-settings loguru requests tenacity
```

**预期结果**：所有包都成功安装，没有错误。

#### 步骤11: 配置环境变量

```bash
# 如果还没有.env文件
cp .env.example .env
```

然后编辑`.env`文件：
```bash
# 使用nano编辑器
nano .env

# 或使用vim
vim .env

# 或使用系统默认编辑器
open -e .env
```

填入您的API密钥，然后保存。

#### 步骤12: 测试API连通性

```bash
python tests/test_api.py
```

**预期结果**：
```
✅ DEEPSEEK API连通性测试成功!
🎉 第一步完成! 所有测试通过
```

**如果测试失败**，请先解决API配置问题，再继续。

---

#### 步骤13: 安装numpy（重要！必须先装）

```bash
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple numpy==1.24.3
```

**预期结果**：成功安装，没有`pkgutil.ImpImporter`错误！

#### 步骤14: 验证numpy

```bash
python -c "import numpy; print('✅ numpy:', numpy.__version__)"
```

**应该显示**：`✅ numpy: 1.24.3`

#### 步骤15: 安装图像处理库

```bash
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple Pillow opencv-python
```

#### 步骤16: 安装PaddlePaddle

```bash
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple paddlepaddle==2.6.0
```

**注意**：这一步可能需要1-2分钟。

#### 步骤17: 验证PaddlePaddle

```bash
python -c "import paddle; print('✅ PaddlePaddle:', paddle.__version__)"
```

**应该显示**：`✅ PaddlePaddle: 2.6.0`

#### 步骤18: 安装PaddleOCR

```bash
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple paddleocr
```

#### 步骤19: 安装EasyOCR

```bash
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple easyocr
```

**注意**：这一步可能需要5-10分钟，因为要下载深度学习模型。请耐心等待。

#### 步骤20: 安装其他依赖

```bash
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple shapely pyclipper
```

---

### 第三部分：验证安装

#### 步骤21: 验证所有关键包

```bash
python -c "import numpy; print('✅ numpy:', numpy.__version__)"
python -c "import cv2; print('✅ opencv:', cv2.__version__)"
python -c "import PIL; print('✅ Pillow:', PIL.__version__)"
python -c "import paddle; print('✅ PaddlePaddle:', paddle.__version__)"
python -c "import paddleocr; print('✅ PaddleOCR: OK')"
python -c "import easyocr; print('✅ EasyOCR: OK')"
```

**所有行都应该显示✅**。

#### 步骤22: 测试OCR引擎

```bash
python tests/test_ocr.py
```

**预期结果**：
```
✅ PaddleOCR引擎: 可用
✅ EasyOCR引擎: 可用
✅ 主从协调器: 可用
🎉 第二步完成! OCR引擎集成成功
```

**注意**：首次运行会自动下载OCR模型（约150MB），可能需要几分钟。

---

### 第四部分：配置PyCharm

**只有在终端中所有测试都通过后**，才进行这一步。

#### 步骤23: 打开PyCharm

#### 步骤24: 配置Python解释器

1. 打开项目
2. 点击右下角的 `Python 3.12 (invoice-ocr-system 2)`
3. 选择 `Interpreter Settings...`
4. 点击齿轮图标 → `Add...`
5. 选择 `Existing Environment`
6. 点击 `...` 浏览按钮
7. 导航到：`/Users/Zhuanz/Downloads/invoice-ocr-system 2/.venv/bin/python`
8. 点击 `OK`

#### 步骤25: 验证PyCharm配置

右下角应该显示：`Python 3.11 (.venv)`

#### 步骤26: 忽略PyCharm的requirements警告

如果PyCharm顶部显示"Package requirements not satisfied"：
- 点击 `Ignore requirements`

**不要点击"Install requirements"！**

#### 步骤27: 在PyCharm中测试

在PyCharm终端中运行：
```bash
python --version
# 应该显示: Python 3.11.x

python tests/test_api.py
python tests/test_ocr.py
```

---

## ✅ 成功标志

完成所有步骤后，您应该：

- [x] 终端中`python --version`显示3.11.x
- [x] `python tests/test_api.py`通过
- [x] `python tests/test_ocr.py`通过
- [x] PyCharm右下角显示`Python 3.11 (.venv)`
- [x] 在PyCharm终端中运行测试也能通过

---

## 🔧 常见问题

### Q1: 步骤7中python --version还是显示3.12？

**原因**：虚拟环境没有正确创建。

**解决**：
```bash
deactivate
rm -rf .venv
/opt/homebrew/bin/python3.11 -m venv .venv
source .venv/bin/activate
python --version
```

### Q2: numpy安装还是报pkgutil错误？

**原因**：虚拟环境还在使用Python 3.12。

**解决**：
```bash
which python
# 检查路径，必须是 .venv/bin/python

python --version
# 必须是 3.11.x
```

### Q3: PaddleOCR下载模型失败？

**原因**：网络问题。

**解决**：
- 多试几次
- 使用VPN
- 或手动下载模型（见主文档）

### Q4: PyCharm中运行还是报错？

**原因**：PyCharm没有使用正确的解释器。

**解决**：
- 检查右下角是否显示`Python 3.11 (.venv)`
- 如果不是，重新执行步骤24-26

---

## 📞 需要帮助？

如果遇到任何问题：
1. 复制完整的错误信息
2. 告诉我您执行到了哪一步
3. 运行`python --version`和`which python`，告诉我输出

---

## 🎊 完成后

当所有测试都通过后，恭喜您！

**下一步**：我们将继续开发第三步：实现AI校对和字段提取功能。

---

**现在请开始执行步骤1-22，在终端中完成所有安装！** 🚀
