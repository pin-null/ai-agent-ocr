import matplotlib.pyplot as plt
from wordcloud import WordCloud
import numpy as np
import os

# ===================== 1. 数据定义（拆分低频词为绿色/灰色两组） =====================
# 高频（3次）：深蓝色
high_freq = {'工商管理': 3}
# 中频（2次）：浅蓝色
mid_freq = {'哲学': 2, '行政管理': 2, '金融学': 2}
# 低频（1次）：拆分为绿色组 + 灰色组（各占一半）
low_freq_green = {
    '计算机科学与技术': 1, '电子信息工程': 1, '城乡规划': 1,
    '公共事业管理': 1, '预防医学': 1, '建筑管理': 1, '健康服务与管理': 1
}
low_freq_gray = {
    '汉语言文学': 1, '英语': 1, '城市管理': 1, '财务管理': 1,
    '保健科学': 1, '信息工程': 1, '临床医学': 1, '法学': 1,
    '市场营销': 1, '管理科学': 1, '老年学': 1
}
# 合并所有词频
word_freq = {**high_freq, **mid_freq, **low_freq_green, **low_freq_gray}


# ===================== 2. 自动适配系统中文字体 =====================
def get_chinese_font():
    """自动识别Windows/Mac/Linux的中文字体路径"""
    if os.name == 'nt':  # Windows
        return "C:/Windows/Fonts/simhei.ttf"
    elif os.uname().sysname == 'Darwin':  # Mac
        # 使用您找到的正确路径
        return ("/Users/Zhuanz/Downloads/spring-ai-alibaba-main/spring-ai-alibaba-deepresearch/src/main/resources"
                "/report/fonts/AlibabaPuHuiTi-3-55-Regular.ttf")
    else:  # Linux
        return "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"



# ===================== 3. 自定义颜色规则（低频固定绿/灰两类） =====================
def custom_color(word, font_size, position, orientation, random_state=None, **kwargs):
    rs = random_state or np.random.RandomState(42)

    # 高频：深蓝色（渐变）
    if word in high_freq:
        return f"rgb(0, {rs.randint(0, 40)}, {rs.randint(100, 150)})"
    # 中频：浅蓝色（渐变）
    elif word in mid_freq:
        return f"rgb({rs.randint(90, 120)}, {rs.randint(150, 180)}, {rs.randint(220, 255)})"
    # 低频绿色组：两种不同深浅的绿色
    elif word in low_freq_green:
        if rs.random() > 0.5:
            return "rgb(60, 179, 113)"  # 森林绿
        else:
            return "rgb(144, 238, 144)"  # 浅绿
    # 低频灰色组：两种不同深浅的灰色
    else:
        if rs.random() > 0.5:
            return "rgb(102, 102, 102)"  # 深灰
        else:
            return "rgb(170, 170, 170)"  # 浅灰


# ===================== 4. 紧凑布局+透明底色词云生成 =====================
# 解决matplotlib中文乱码
plt.rcParams["font.sans-serif"] = ["SimHei"] if os.name == 'nt' else ["PingFang SC"]
plt.rcParams["axes.unicode_minus"] = False

# 核心紧凑布局参数（极致压缩空隙）
wc = WordCloud(
    width=1000,  # 缩小画布宽度，强制紧凑
    height=700,  # 缩小画布高度
    background_color=None,  # 透明底色
    mode='RGBA',  # 支持透明
    max_words=50,  # 显示所有词汇
    min_font_size=16,  # 提高低频词最小字体，减少空隙
    max_font_size=80,  # 降低高频词最大字体，平衡布局
    relative_scaling=0.8,  # 词频与字体大小关联度降低，更均匀
    font_step=1,  # 最小字体步长，增加词汇填充度
    random_state=42,  # 固定随机种子
    collocations=False,  # 不生成重复词组
    prefer_horizontal=0.9,  # 90%水平显示，减少垂直空隙
    margin=0,  # 无边距，词汇填满画布
    color_func=custom_color,  # 自定义颜色（含低频双色系）
    font_path=get_chinese_font()
)

# 从词频生成词云
wc.generate_from_frequencies(word_freq)

# ===================== 5. 保存透明底色的紧凑词云图 =====================
plt.figure(figsize=(12, 8), facecolor='none')  # 画布透明
plt.imshow(wc, interpolation='bilinear')
plt.axis('off')  # 隐藏坐标轴
plt.tight_layout(pad=0)  # 去除所有边距

# 保存高分辨率透明图片
save_path = '紧凑版_低频双色_透明词云图.png'
plt.savefig(
    save_path,
    transparent=True,  # 保留透明底色
    dpi=300,  # 高分辨率
    bbox_inches='tight',  # 紧凑布局
    pad_inches=0.0  # 无额外边距
)

print(f"✅ 紧凑版词云图已生成（低频含绿/灰双色）：{os.path.abspath(save_path)}")
plt.show()