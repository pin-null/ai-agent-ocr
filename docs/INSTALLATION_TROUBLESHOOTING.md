# 安装故障排查指南

## 问题1: OpenAI版本找不到

### 错误信息
```
ERROR: Could not find a version that satisfies the requirement openai>=1.12.0
```

### 原因
可能是pip版本过低，或者网络问题导致无法访问最新的包索引。

### 解决方案

#### 方案1: 升级pip并使用国内镜像源（推荐）

```bash
# 1. 升级pip
python -m pip install --upgrade pip

# 2. 使用清华镜像源安装（国内用户推荐）
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple openai python-dotenv pydantic pydantic-settings loguru requests tenacity

# 或使用阿里云镜像
pip install -i https://mirrors.aliyun.com/pypi/simple/ openai python-dotenv pydantic pydantic-settings loguru requests tenacity
```

#### 方案2: 使用修正后的最小依赖文件

```bash
# 使用requirements-minimal.txt（版本要求更宽松）
pip install -r requirements-minimal.txt

# 如果还是失败，使用镜像源
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple -r requirements-minimal.txt
```

#### 方案3: 逐个安装

```bash
# 一个一个安装，看哪个包有问题
pip install openai
pip install python-dotenv
pip install pydantic
pip install pydantic-settings
pip install loguru
pip install requests
pip install tenacity
```

---

## 问题2: SSL证书验证失败

### 错误信息
```
SSLError(SSLCertVerificationError(1, '[SSL: CERTIFICATE_VERIFY_FAILED]'))
```

### 原因
- 网络环境限制（公司网络、防火墙）
- 系统证书问题
- 使用了代理

### 解决方案

#### 方案1: 使用国内镜像源（推荐）

```bash
# 清华镜像源
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple openai python-dotenv pydantic pydantic-settings loguru requests tenacity

# 阿里云镜像源
pip install -i https://mirrors.aliyun.com/pypi/simple/ openai python-dotenv pydantic pydantic-settings loguru requests tenacity

# 豆瓣镜像源
pip install -i https://pypi.douban.com/simple openai python-dotenv pydantic pydantic-settings loguru requests tenacity
```

#### 方案2: 临时禁用SSL验证（不推荐，仅用于测试）

```bash
pip install --trusted-host pypi.org --trusted-host files.pythonhosted.org openai python-dotenv pydantic pydantic-settings loguru requests tenacity
```

#### 方案3: 配置pip使用镜像源（永久）

创建或编辑 `~/.pip/pip.conf` (Linux/Mac) 或 `%APPDATA%\pip\pip.ini` (Windows):

```ini
[global]
index-url = https://pypi.tuna.tsinghua.edu.cn/simple
trusted-host = pypi.tuna.tsinghua.edu.cn
```

然后正常安装：
```bash
pip install openai python-dotenv pydantic pydantic-settings loguru requests tenacity
```

---

## 问题3: Python版本不匹配

### 检查Python版本

```bash
python --version
# 应该显示 Python 3.11.x 或更高

# 如果不是，尝试
python3 --version
python3.11 --version
```

### 解决方案

如果您的系统有多个Python版本，确保使用正确的版本：

```bash
# 使用python3.11创建虚拟环境
python3.11 -m venv venv

# 激活虚拟环境
source venv/bin/activate  # Linux/Mac
# 或
venv\Scripts\activate  # Windows

# 验证虚拟环境中的Python版本
python --version
```

---

## 推荐的完整安装流程（针对您的情况）

### 步骤1: 升级pip

```bash
python -m pip install --upgrade pip
```

### 步骤2: 使用国内镜像源安装

```bash
# 方法A: 使用清华镜像（推荐）
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple openai python-dotenv pydantic pydantic-settings loguru requests tenacity

# 方法B: 使用阿里云镜像
pip install -i https://mirrors.aliyun.com/pypi/simple/ openai python-dotenv pydantic pydantic-settings loguru requests tenacity
```

### 步骤3: 验证安装

```bash
python -c "import openai; print('OpenAI版本:', openai.__version__)"
python -c "from dotenv import load_dotenv; print('python-dotenv: OK')"
python -c "import pydantic; print('Pydantic版本:', pydantic.__version__)"
python -c "from loguru import logger; print('Loguru: OK')"
```

### 步骤4: 运行测试

```bash
python tests/test_api.py
```

---

## 快速修复命令（复制粘贴即可）

### 对于国内用户（推荐）

```bash
# 一键安装（使用清华镜像）
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple openai python-dotenv pydantic pydantic-settings loguru requests tenacity
```

### 对于国外用户

```bash
# 升级pip后安装
python -m pip install --upgrade pip
pip install openai python-dotenv pydantic pydantic-settings loguru requests tenacity
```

---

## 验证清单

安装完成后，请逐项检查：

- [ ] pip已升级到最新版本
- [ ] 所有依赖包已成功安装
- [ ] Python版本正确（3.11+）
- [ ] 虚拟环境已激活
- [ ] 可以成功导入openai模块
- [ ] .env文件已配置API密钥

---

## 仍然无法解决？

如果以上方案都不行，请提供以下信息：

1. Python版本：`python --version`
2. pip版本：`pip --version`
3. 操作系统：macOS/Windows/Linux
4. 网络环境：公司网络/家庭网络/是否使用VPN
5. 完整的错误日志

我会根据具体情况提供针对性的解决方案。

---

## 常见镜像源列表

| 镜像源 | URL | 说明 |
|--------|-----|------|
| 清华大学 | https://pypi.tuna.tsinghua.edu.cn/simple | 推荐，速度快 |
| 阿里云 | https://mirrors.aliyun.com/pypi/simple/ | 稳定可靠 |
| 豆瓣 | https://pypi.douban.com/simple | 老牌镜像 |
| 中科大 | https://pypi.mirrors.ustc.edu.cn/simple/ | 教育网友好 |
| 华为云 | https://mirrors.huaweicloud.com/repository/pypi/simple | 企业级 |
