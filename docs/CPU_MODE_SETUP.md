# CPU模式配置指南

## 🎯 概述

本项目**默认使用CPU模式**，无需GPU即可运行。本文档说明如何确保正确配置CPU模式。

---

## ✅ 好消息：项目已经默认配置为CPU模式

您**不需要做任何额外配置**！项目已经默认使用CPU模式。

---

## 📋 CPU模式配置检查清单

### 1. 检查环境变量配置

打开您的`.env`文件（如果没有，从`.env.example`复制）：

```bash
cp .env.example .env
```

确认以下配置：

```bash
# ==================== OCR配置 ====================
# 是否使用GPU（true/false）
USE_GPU=false    # ← 确保这里是 false
GPU_ID=0
```

**重要**：
- `USE_GPU=false` 表示使用CPU模式
- `USE_GPU=true` 表示使用GPU模式（需要CUDA环境）

### 2. 检查PaddlePaddle版本

您安装的应该是**CPU版本**的PaddlePaddle：

```bash
# 验证已安装的版本
python -c "import paddle; print(paddle.__version__)"
```

**应该显示**: `2.6.0`

**CPU版本的安装命令**（您已经执行过）：
```bash
pip install paddlepaddle==2.6.0
```

**如果要使用GPU版本**（您不需要）：
```bash
# 仅供参考，不要执行
pip install paddlepaddle-gpu==2.6.0
```

### 3. 代码中的配置

项目代码已经正确处理了CPU/GPU配置：

**配置文件** (`config/settings.py`):
```python
# ==================== OCR配置 ====================
use_gpu: bool = Field(default=False)  # 默认False，使用CPU
gpu_id: int = Field(default=0)
```

**OCR引擎初始化**:
```python
# 从配置读取
from config.settings import settings

# 初始化引擎（自动使用配置中的use_gpu值）
engine = PaddleOCREngine(
    use_gpu=settings.use_gpu,  # 从.env读取，默认False
    lang='ch'
)
```

---

## 🚀 验证CPU模式

运行以下命令验证CPU模式是否正确配置：

```bash
python -c "from config.settings import settings; print(f'USE_GPU: {settings.use_gpu}')"
```

**预期输出**: `USE_GPU: False`

---

## 📊 CPU vs GPU 对比

| 特性 | CPU模式 | GPU模式 |
|------|---------|---------|
| **硬件要求** | 任何CPU | NVIDIA GPU + CUDA |
| **安装难度** | ✅ 简单 | ⚠️ 复杂 |
| **识别速度** | 中等（2-5秒/张） | 快（0.5-1秒/张） |
| **准确率** | 相同 | 相同 |
| **成本** | 低 | 高 |
| **适用场景** | 开发、小批量 | 生产、大批量 |

**推荐**：
- 开发和测试阶段：使用CPU模式
- 生产环境且有GPU：可以考虑GPU模式

---

## 🔧 如果您想切换到GPU模式（可选）

**只有在您有NVIDIA GPU且安装了CUDA的情况下才需要！**

### 步骤1: 检查GPU环境

```bash
# 检查是否有NVIDIA GPU
nvidia-smi

# 检查CUDA版本
nvcc --version
```

### 步骤2: 安装GPU版本的PaddlePaddle

```bash
# 卸载CPU版本
pip uninstall paddlepaddle

# 安装GPU版本（根据您的CUDA版本选择）
# CUDA 11.8
pip install paddlepaddle-gpu==2.6.0 -f https://www.paddlepaddle.org.cn/whl/linux/mkl/avx/stable.html

# CUDA 12.0
pip install paddlepaddle-gpu==2.6.0 -f https://www.paddlepaddle.org.cn/whl/linux/mkl/avx/stable.html
```

### 步骤3: 修改配置

编辑`.env`文件：
```bash
USE_GPU=true
GPU_ID=0  # 如果有多个GPU，可以指定GPU编号
```

### 步骤4: 验证GPU模式

```bash
python -c "import paddle; print('GPU可用:', paddle.is_compiled_with_cuda()); print('GPU数量:', paddle.device.cuda.device_count())"
```

---

## ⚠️ 常见问题

### Q1: 我的Mac有GPU，能用GPU加速吗？

**A**: 不能。PaddlePaddle的GPU版本只支持NVIDIA GPU（CUDA），不支持：
- Mac的集成显卡
- Mac的AMD显卡
- Apple Silicon (M1/M2/M3) 的GPU

**Mac用户请使用CPU模式。**

### Q2: CPU模式会很慢吗？

**A**: 不会太慢。对于单张发票识别：
- CPU模式：2-5秒
- GPU模式：0.5-1秒

对于开发和小批量处理，CPU模式完全够用。

### Q3: 如何提高CPU模式的速度？

**A**: 
1. 使用性能更好的CPU
2. 减少图片分辨率（保持清晰度的前提下）
3. 只在必要时启用手写体识别
4. 使用多进程并行处理多张图片

### Q4: 我看到警告"GPU is not available"，正常吗？

**A**: 完全正常！这只是PaddlePaddle的提示信息，表示当前使用CPU模式。不影响功能。

### Q5: 配置文件中的`use_gpu`和代码中的`use_gpu`有什么区别？

**A**: 
- 配置文件（`.env`）中的`USE_GPU`是全局配置
- 代码中的`use_gpu`参数从配置文件读取
- 您只需要修改`.env`文件即可

---

## 📝 总结

### 使用CPU模式（推荐，默认）

1. ✅ 确保`.env`中`USE_GPU=false`
2. ✅ 安装CPU版本的PaddlePaddle（已完成）
3. ✅ 运行测试：`python tests/test_ocr_simple.py`

### 切换到GPU模式（可选，需要NVIDIA GPU）

1. ⚠️ 检查GPU和CUDA环境
2. ⚠️ 安装GPU版本的PaddlePaddle
3. ⚠️ 修改`.env`中`USE_GPU=true`
4. ⚠️ 验证GPU可用性

---

## 🎊 您当前的配置

根据您的情况：

- ✅ **硬件**: Mac（无NVIDIA GPU）
- ✅ **Python**: 3.11.14
- ✅ **PaddlePaddle**: 2.6.0 (CPU版本)
- ✅ **配置**: `USE_GPU=false`

**结论**: 您的配置完全正确，无需任何修改！

---

**现在可以直接运行测试了**：

```bash
python tests/test_ocr_simple.py
```

如果测试通过，说明CPU模式配置正确！ 🚀
