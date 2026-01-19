# Python版本要求说明

## ⚠️ 重要：Python版本要求

### 推荐版本

**Python 3.11.x**（强烈推荐）

### 支持的版本

- ✅ Python 3.8.x
- ✅ Python 3.9.x
- ✅ Python 3.10.x
- ✅ **Python 3.11.x（推荐）**


---

## 🔍 为什么不支持Python 3.12？

**核心原因**：PaddlePaddle 2.6.0 官方不支持 Python 3.12

**技术细节**：
1. Python 3.12 移除了 `pkgutil.ImpImporter`
2. numpy 1.24.3 的构建依赖不兼容 Python 3.12
3. PaddlePaddle 2.6.0 要求 numpy < 2.0.0
4. 导致无法在 Python 3.12 上安装完整的依赖

---

## 🚀 如何检查您的Python版本

```bash
python --version
# 或
python3 --version
```

---

## 🔧 如果您使用的是Python 3.11

请查看详细的解决方案文档：

```
docs/PYTHON312_COMPATIBILITY.md
```

**快速解决方案**：

1. 安装Python 3.11
2. 重新创建虚拟环境
3. 重新安装依赖

详细步骤见上述文档。

---

## 📋 推荐的Python安装方式

### macOS

```bash
# 使用Homebrew安装Python 3.11
brew install python@3.11

# 验证
python3.11 --version
```

### Linux (Ubuntu/Debian)

```bash
# 添加deadsnakes PPA
sudo add-apt-repository ppa:deadsnakes/ppa
sudo apt update

# 安装Python 3.11
sudo apt install python3.11 python3.11-venv

# 验证
python3.11 --version
```

### Windows

1. 访问 https://www.python.org/downloads/
2. 下载 Python 3.11.x 安装包
3. 运行安装程序，勾选"Add Python to PATH"

---

## ✅ 创建虚拟环境（Python 3.11）

```bash
# 进入项目目录
cd /path/to/invoice-ocr-system

# 创建虚拟环境
python3.11 -m venv .venv

# 激活虚拟环境
source .venv/bin/activate  # macOS/Linux
# 或
.venv\Scripts\activate  # Windows

# 验证
python --version  # 应该显示 Python 3.11.x
```

---

## 🎯 项目依赖的Python版本要求

| 依赖包 | Python版本要求 |
|--------|---------------|
| PaddlePaddle 2.6.0 | 3.8 - 3.11 |
| numpy 1.24.3 | 3.8 - 3.11 |
| EasyOCR | 3.8 - 3.11 |
| OpenAI SDK | 3.7+ |
| Pydantic | 3.7+ |

**瓶颈**：PaddlePaddle 2.6.0 限制了最高版本为 Python 3.11

---

## 💡 未来计划

当PaddlePaddle 3.0正式版发布后，将支持：
- Python 3.12
- numpy 2.x

但目前（2025年11月），PaddlePaddle 3.0仍处于beta阶段，不推荐用于生产环境。

---

## 🆘 遇到问题？

如果您在Python版本切换时遇到问题，请查看：

1. **详细解决方案**: `docs/PYTHON312_COMPATIBILITY.md`
2. **安装故障排查**: `docs/INSTALLATION_TROUBLESHOOTING.md`
3. **PyCharm配置**: `docs/PYCHARM_FIX.md`

---

**记住**：使用 **Python 3.11** 是最稳定、最推荐的选择！ ✅
