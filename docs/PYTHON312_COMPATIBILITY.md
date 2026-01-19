# Python 3.12 兼容性问题解决方案

## 🔴 问题分析

您遇到的错误：

```
AttributeError: module 'pkgutil' has no attribute 'ImpImporter'
```

**根本原因**：
- 您使用的是 **Python 3.12**
- numpy 1.24.3 在构建时依赖的 `setuptools` 版本不支持 Python 3.12
- Python 3.12 移除了 `pkgutil.ImpImporter`（这是一个废弃的API）

**影响**：
- 无法从源码安装 numpy 1.24.3
- 而 PaddlePaddle 2.6.0 要求 numpy < 2.0.0

这是一个**版本冲突**问题。

---

## ✅ 解决方案

### 方案A: 降级到Python 3.11（强烈推荐）

**这是最稳定、最推荐的方案。**

#### 为什么推荐Python 3.11？

1. **PaddlePaddle官方支持**: PaddlePaddle 2.6.0 官方支持Python 3.8-3.11
2. **numpy兼容性好**: numpy 1.24.3 完美支持Python 3.11
3. **生态成熟**: 大部分深度学习库都已经充分测试Python 3.11
4. **Python 3.12太新**: 很多科学计算库还没有完全适配

#### 操作步骤

**步骤1: 安装Python 3.11**

**macOS（使用Homebrew）**:
```bash
# 安装Python 3.11
brew install python@3.11

# 验证安装
python3.11 --version
```

**步骤2: 重新创建虚拟环境**

```bash
# 进入项目目录
cd /path/to/invoice-ocr-system

# 删除旧的虚拟环境
rm -rf .venv

# 使用Python 3.11创建新的虚拟环境
python3.11 -m venv .venv

# 激活虚拟环境
source .venv/bin/activate

# 验证Python版本
python --version
# 应该显示: Python 3.11.x
```

**步骤3: 重新安装依赖**

```bash
# 第一步依赖
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple openai python-dotenv pydantic pydantic-settings loguru requests tenacity

# 第二步依赖（OCR）
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple numpy==1.24.3
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple -r requirements-step2.txt
```

---

### 方案B: 使用预编译的numpy（Python 3.12）

如果您坚持使用Python 3.12，可以尝试使用预编译的numpy二进制包。

#### 操作步骤

**步骤1: 升级pip和setuptools**

```bash
pip install --upgrade pip setuptools wheel
```

**步骤2: 使用预编译的numpy**

```bash
# 尝试安装预编译的numpy 1.26.4（支持Python 3.12）
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple numpy==1.26.4
```

**步骤3: 尝试安装PaddlePaddle**

```bash
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple paddlepaddle==2.6.0
```

**⚠️ 警告**: 
- PaddlePaddle 2.6.0 官方不支持 Python 3.12
- 可能会遇到其他兼容性问题
- numpy 1.26.x 可能与 PaddlePaddle 2.6.0 不兼容

---

### 方案C: 使用PaddlePaddle 3.0（实验性）

PaddlePaddle 3.0 beta版本支持Python 3.12和numpy 2.x。

#### 操作步骤

```bash
# 安装最新版本的numpy
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple numpy

# 安装PaddlePaddle 3.0 beta
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple paddlepaddle==3.0.0b1
```

**⚠️ 警告**:
- 这是beta版本，可能不稳定
- API可能有变化
- 不推荐用于生产环境

---

### 方案D: 仅使用API，不安装OCR引擎（临时方案）

如果您只想先测试AI功能，可以暂时跳过OCR引擎的安装。

#### 适用场景

- 您只想测试DeepSeek/Kimi API的连通性和校对功能
- 您计划在另一台有Python 3.11的机器上运行OCR部分

#### 操作步骤

```bash
# 只安装第一步依赖（API测试）
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple openai python-dotenv pydantic pydantic-settings loguru requests tenacity

# 运行API测试
python tests/test_api.py
```

然后在有Python 3.11的机器上安装OCR引擎。

---

## 🎯 推荐方案对比

| 方案 | 稳定性 | 兼容性 | 推荐度 | 适用场景 |
|------|--------|--------|--------|---------|
| **A. Python 3.11** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | **生产环境，推荐** |
| B. numpy 1.26 + Python 3.12 | ⭐⭐⭐ | ⭐⭐ | ⭐⭐ | 实验性，不推荐 |
| C. PaddlePaddle 3.0 beta | ⭐⭐ | ⭐⭐⭐ | ⭐⭐ | 尝鲜，不推荐生产 |
| D. 仅API，不装OCR | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | 临时测试 |

---

## 📋 我的建议

### 强烈建议：使用方案A（Python 3.11）

**理由**：
1. ✅ **官方支持**: PaddlePaddle 2.6.0 官方支持
2. ✅ **稳定可靠**: 所有依赖都经过充分测试
3. ✅ **长期维护**: Python 3.11 将维护到 2027年
4. ✅ **生态成熟**: 几乎所有库都支持
5. ✅ **避免踩坑**: Python 3.12 太新，很多库还没适配

### 如果您坚持使用Python 3.12

可以尝试**方案D**（仅API测试），然后：
- 在您的GPU机器上使用Python 3.11安装OCR引擎
- 或者等待PaddlePaddle 3.0正式版发布

---

## 🔧 快速操作指南（方案A）

```bash
# 1. 安装Python 3.11（如果还没有）
brew install python@3.11

# 2. 进入项目目录
cd /Users/Zhuanz/PycharmProjects/invoice-ocr-system

# 3. 删除旧虚拟环境
rm -rf .venv

# 4. 创建新虚拟环境（Python 3.11）
python3.11 -m venv .venv

# 5. 激活虚拟环境
source .venv/bin/activate

# 6. 验证Python版本
python --version  # 应该显示 Python 3.11.x

# 7. 安装第一步依赖
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple openai python-dotenv pydantic pydantic-settings loguru requests tenacity

# 8. 测试API连通性
python tests/test_api.py

# 9. 安装第二步依赖（OCR）
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple numpy==1.24.3
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple -r requirements-step2.txt

# 10. 测试OCR引擎
python tests/test_ocr.py
```

---

## 📚 参考资料

- PaddlePaddle安装文档: https://www.paddlepaddle.org.cn/install/quick
- Python版本支持: https://github.com/PaddlePaddle/Paddle/blob/develop/README_cn.md
- numpy兼容性: https://numpy.org/devdocs/dev/depending_on_numpy.html

---

## 💡 总结

**核心问题**: Python 3.12 太新，PaddlePaddle 2.6.0 还不支持。

**最佳解决方案**: 使用 Python 3.11（官方支持，稳定可靠）。

**操作时间**: 约10分钟（重新创建虚拟环境 + 安装依赖）。

---

**需要帮助？** 如果在切换Python版本时遇到问题，请告诉我！
