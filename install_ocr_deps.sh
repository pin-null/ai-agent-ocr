#!/bin/bash

# 增值税发票OCR系统 - 第二步：OCR引擎依赖安装脚本

echo "======================================================================"
echo "  第二步：OCR引擎依赖安装"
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

MIRROR="https://pypi.tuna.tsinghua.edu.cn/simple"

echo "使用镜像源: $MIRROR"
echo ""

# 步骤1: 安装numpy
echo "======================================================================"
echo "步骤1/6: 安装numpy==1.24.3（必须先装！）"
echo "======================================================================"
pip install -i $MIRROR numpy==1.24.3

if [ $? -ne 0 ]; then
    echo "❌ numpy安装失败"
    exit 1
fi
echo "✅ numpy安装成功"
echo ""

# 步骤2: 安装图像处理库
echo "======================================================================"
echo "步骤2/6: 安装图像处理库（Pillow, OpenCV）"
echo "======================================================================"
pip install -i $MIRROR Pillow opencv-python

if [ $? -ne 0 ]; then
    echo "❌ 图像处理库安装失败"
    exit 1
fi
echo "✅ 图像处理库安装成功"
echo ""

# 步骤3: 安装PaddlePaddle
echo "======================================================================"
echo "步骤3/6: 安装PaddlePaddle（CPU版本）"
echo "======================================================================"
echo "注意: 如果您需要GPU版本，请手动安装"
echo ""
pip install -i $MIRROR paddlepaddle==2.6.0

if [ $? -ne 0 ]; then
    echo "❌ PaddlePaddle安装失败"
    exit 1
fi
echo "✅ PaddlePaddle安装成功"
echo ""

# 步骤4: 安装PaddleOCR
echo "======================================================================"
echo "步骤4/6: 安装PaddleOCR"
echo "======================================================================"
pip install -i $MIRROR paddleocr

if [ $? -ne 0 ]; then
    echo "❌ PaddleOCR安装失败"
    exit 1
fi
echo "✅ PaddleOCR安装成功"
echo ""

# 步骤5: 安装EasyOCR
echo "======================================================================"
echo "步骤5/6: 安装EasyOCR（可能需要5-10分钟）"
echo "======================================================================"
pip install -i $MIRROR easyocr

if [ $? -ne 0 ]; then
    echo "❌ EasyOCR安装失败"
    exit 1
fi
echo "✅ EasyOCR安装成功"
echo ""

# 步骤6: 安装其他依赖
echo "======================================================================"
echo "步骤6/6: 安装其他依赖"
echo "======================================================================"
pip install -i $MIRROR shapely pyclipper

if [ $? -ne 0 ]; then
    echo "❌ 其他依赖安装失败"
    exit 1
fi
echo "✅ 其他依赖安装成功"
echo ""

# 验证安装
echo "======================================================================"
echo "验证安装"
echo "======================================================================"
python -c "import numpy; print('✅ numpy:', numpy.__version__)" || exit 1
python -c "import cv2; print('✅ opencv:', cv2.__version__)" || exit 1
python -c "import PIL; print('✅ Pillow:', PIL.__version__)" || exit 1
python -c "import paddle; print('✅ PaddlePaddle:', paddle.__version__)" || exit 1
python -c "import paddleocr; print('✅ PaddleOCR: OK')" || exit 1
python -c "import easyocr; print('✅ EasyOCR: OK')" || exit 1
echo ""

echo "======================================================================"
echo "  🎉 第二步依赖安装成功！"
echo "======================================================================"
echo ""
echo "下一步: 运行OCR测试"
echo "  python tests/test_ocr.py"
echo ""
echo "注意: 首次运行时会自动下载OCR模型（约150MB），请耐心等待"
echo ""
