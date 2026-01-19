# 快速修复：SSL证书错误

## 🔴 您遇到的问题

```
SSLError(SSLCertVerificationError(1, '[SSL: CERTIFICATE_VERIFY_FAILED]'))
ERROR: Could not find a version that satisfies the requirement loguru>=0.7.0
```

这是因为您的网络环境无法访问PyPI官方源（可能是公司网络、防火墙或证书问题）。

---

## ✅ 一键解决方案

### 方法1: 使用一键安装脚本（推荐）

在项目目录下执行：

```bash
# 确保虚拟环境已激活
source venv/bin/activate

# 运行一键安装脚本
./install_deps.sh
```

这个脚本会自动使用清华镜像源安装所有依赖。

---

### 方法2: 手动使用镜像源

如果脚本不工作，请手动执行：

```bash
# 1. 升级pip
python -m pip install --upgrade pip

# 2. 使用清华镜像源安装（一条命令）
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple openai python-dotenv pydantic pydantic-settings loguru requests tenacity
```

---

### 方法3: 使用其他镜像源

如果清华镜像也不行，尝试其他镜像：

**阿里云镜像**:
```bash
pip install -i https://mirrors.aliyun.com/pypi/simple/ openai python-dotenv pydantic pydantic-settings loguru requests tenacity
```

**豆瓣镜像**:
```bash
pip install -i https://pypi.douban.com/simple openai python-dotenv pydantic pydantic-settings loguru requests tenacity
```

**中科大镜像**:
```bash
pip install -i https://pypi.mirrors.ustc.edu.cn/simple/ openai python-dotenv pydantic pydantic-settings loguru requests tenacity
```

---

### 方法4: 永久配置镜像源（推荐）

创建或编辑pip配置文件：

**macOS/Linux**:
```bash
mkdir -p ~/.pip
cat > ~/.pip/pip.conf << EOF
[global]
index-url = https://pypi.tuna.tsinghua.edu.cn/simple
trusted-host = pypi.tuna.tsinghua.edu.cn
EOF
```

**Windows**:
在 `%APPDATA%\pip\pip.ini` 中添加：
```ini
[global]
index-url = https://pypi.tuna.tsinghua.edu.cn/simple
trusted-host = pypi.tuna.tsinghua.edu.cn
```

配置后，直接运行：
```bash
pip install openai python-dotenv pydantic pydantic-settings loguru requests tenacity
```

---

## 🎯 完整安装步骤

### 1. 确保虚拟环境已激活

```bash
cd /path/to/invoice-ocr-system
source venv/bin/activate  # macOS/Linux
# 或
venv\Scripts\activate  # Windows
```

验证：
```bash
which python
# 应该显示虚拟环境中的python路径
```

### 2. 运行一键安装

```bash
./install_deps.sh
```

或手动执行：
```bash
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple openai python-dotenv pydantic pydantic-settings loguru requests tenacity
```

### 3. 验证安装

```bash
python -c "import openai; print('OpenAI:', openai.__version__)"
python -c "from dotenv import load_dotenv; print('dotenv: OK')"
python -c "import pydantic; print('Pydantic:', pydantic.__version__)"
python -c "from loguru import logger; print('Loguru: OK')"
```

如果都显示成功，说明安装完成！

### 4. 配置环境变量

```bash
cp .env.example .env
# 然后编辑.env文件，填入您的API密钥
```

### 5. 运行测试

```bash
python tests/test_api.py
```

---

## 📋 常见问题

### Q: 为什么会出现SSL错误？

A: 可能的原因：
- 公司网络有防火墙或代理
- 系统证书配置问题
- 网络环境限制

### Q: 镜像源安全吗？

A: 是的，这些都是国内知名的PyPI镜像：
- 清华大学镜像站
- 阿里云镜像
- 豆瓣镜像
- 中科大镜像

它们都是官方PyPI的同步镜像，安全可靠。

### Q: 安装后还是有问题怎么办？

A: 请检查：
1. 虚拟环境是否已激活
2. Python版本是否正确（3.11+）
3. 网络是否正常
4. 尝试其他镜像源

---

## 🚀 安装成功后的下一步

1. ✅ 配置`.env`文件
2. ✅ 运行`python tests/test_api.py`
3. ✅ 看到"🎉 所有测试通过"
4. ✅ 继续第二步：集成OCR引擎

---

## 💡 提示

如果您在公司网络环境下，建议：
1. 永久配置镜像源（方法4）
2. 或联系IT部门配置代理

这样以后安装任何Python包都不会有问题。

---

**遇到问题？** 将完整的错误信息告诉我，我会协助您解决！
