#!/bin/bash

# 增值税发票OCR系统 - 依赖安装脚本
# 使用国内镜像源，解决SSL证书问题

echo "======================================================================"
echo "  增值税发票OCR系统 - 依赖安装"
echo "======================================================================"
echo ""

# 检查虚拟环境
if [ -z "$VIRTUAL_ENV" ]; then
    echo "⚠️  警告: 未检测到虚拟环境"
    echo "建议先激活虚拟环境: source venv/bin/activate"
    echo ""
    read -p "是否继续安装? (y/n) " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        exit 1
    fi
fi

echo "第一步: 升级pip..."
python -m pip install --upgrade pip

echo ""
echo "第二步: 安装最小依赖（使用清华镜像源）..."
echo ""

# 使用清华镜像源安装
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple \
    openai \
    python-dotenv \
    pydantic \
    pydantic-settings \
    loguru \
    requests \
    tenacity

# 检查安装结果
if [ $? -eq 0 ]; then
    echo ""
    echo "======================================================================"
    echo "  ✅ 依赖安装成功！"
    echo "======================================================================"
    echo ""
    echo "验证安装..."
    python -c "import openai; print('✅ openai:', openai.__version__)"
    python -c "from dotenv import load_dotenv; print('✅ python-dotenv: OK')"
    python -c "import pydantic; print('✅ pydantic:', pydantic.__version__)"
    python -c "from loguru import logger; print('✅ loguru: OK')"
    python -c "import requests; print('✅ requests:', requests.__version__)"
    python -c "import tenacity; print('✅ tenacity: OK')"
    echo ""
    echo "======================================================================"
    echo "  🎉 第一步准备完成！"
    echo "======================================================================"
    echo ""
    echo "下一步: 配置环境变量"
    echo "  1. 复制配置模板: cp .env.example .env"
    echo "  2. 编辑.env文件，填入您的API密钥"
    echo "  3. 运行测试: python tests/test_api.py"
    echo ""
else
    echo ""
    echo "======================================================================"
    echo "  ❌ 安装失败"
    echo "======================================================================"
    echo ""
    echo "请尝试其他镜像源:"
    echo "  阿里云: pip install -i https://mirrors.aliyun.com/pypi/simple/ ..."
    echo "  豆瓣:   pip install -i https://pypi.douban.com/simple ..."
    echo ""
    exit 1
fi
