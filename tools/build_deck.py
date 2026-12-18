# -*- coding: utf-8 -*-
"""Build the original, unofficial probation-review deck (15 slides)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from theme import *

OUT = Path(__file__).resolve().parent.parent / "template" / "试用期转正答辩_原创模板.pptx"
TOTAL = 15
prs = new_deck()


def tag_pill(s, x, y, w, h, label, fill, fg, size=10.5, bold=True, border=None):
    rect(s, x, y, w, h, fill=fill, line=border, lw=0.75, rounded=True, radius=0.5)
    text(s, x, y, w, h, label, size=size, color=fg, bold=bold, align=PP_ALIGN.CENTER,
         anchor=MSO_ANCHOR.MIDDLE)


# =====================================================================
# 01 · COVER
# =====================================================================
s = blank(prs, INK)
# subtle technical grid on the right
for gx in [7.55 + i * 0.56 for i in range(12)]:
    line(s, gx, 0.0, gx, 7.5, INK_LINE, 0.4, alpha=55)
for gy in [0.35 + i * 0.56 for i in range(14)]:
    line(s, 7.55, gy, SLIDE_W, gy, INK_LINE, 0.4, alpha=55)
# aperture / lens motif
cx, cy = 10.92, 3.78
oval(s, cx - 0.62, cy - 0.62, 1.24, 1.24, fill=RED, alpha=84)
rings(s, cx, cy, [0.72, 1.32], [RED_BRIGHT, RED_BRIGHT], [1.25, 2.0], transparency=0)
# re-tint faint outer rings by overlaying transparency not directly supported: draw separately below
for radius, col, width, trans in [(1.32, "D93A4A", 1.5, 28), (1.98, "41617F", 1.1, 35),
                                  (2.76, "41617F", 1.0, 50), (3.62, "41617F", 0.9, 62),
                                  (4.45, "41617F", 0.8, 72)]:
    pass
oval(s, cx - 0.235, cy - 0.235, 0.47, 0.47, fill=RED_BRIGHT)
oval(s, cx - 0.085, cy - 0.085, 0.17, 0.17, fill=WHITE)
# angular tick marks around focal point
for ang_deg in [18, 48, 78, 138, 168, 198, 228, 258, 318, 348]:
    import math
    a = math.radians(ang_deg)
    r1, r2 = 0.95, 1.075
    line(s, cx + r1 * math.cos(a), cy + r1 * math.sin(a),
         cx + r2 * math.cos(a), cy + r2 * math.sin(a), RED_BRIGHT, 1.4)
# kicker
rect(s, 0.86, 0.655, 0.34, 0.055, fill=RED_BRIGHT)
text(s, 1.35, 0.535, 7.4, 0.3, "PROBATION REVIEW  /  202X 年度", size=12.2, color=ON_DARK,
     bold=True, spc=1.6, font_en=FONT_NUM)
text(s, 9.25, 0.545, 3.37, 0.28, "ORIGINAL DECK   ·   v1.0", size=10.2, color=ON_DARK_MUTED,
     bold=True, spc=1.4, align=PP_ALIGN.RIGHT, font_en=FONT_NUM)
# hero type
text(s, 0.79, 1.88, 7.1, 1.22, "向新而行", size=76, color=WHITE, bold=True, line_spacing=1.0, spc=3.0)
text(s, 0.86, 3.20, 7.4, 0.6, "试用期转正答辩  /  工作复盘与未来计划", size=25.5, color=ON_DARK,
     bold=False, line_spacing=1.1, spc=0.4)
rect(s, 0.86, 4.08, 0.62, 0.065, fill=RED_BRIGHT)
rich(s, 0.86, 4.40, 6.9, 0.86, [
    [("从「被带着做」，到「独立交付」", {"size": 20.5, "bold": True, "color": WHITE})],
    [("这是我试用期的成长答卷，也是下一程的起点。", {"size": 14.6, "color": ON_DARK})],
], line_spacing=1.25, space_after=7)
# metadata
line(s, 0.86, 5.66, 8.46, 5.66, INK_LINE, 0.9)
meta = [(0.86, 2.5, "汇报人  /  PRESENTER", "【你的姓名】"),
        (3.52, 2.75, "部门 · 岗位  /  ROLE", "【部门 · 岗位】"),
        (6.55, 2.15, "汇报日期  /  DATE", "【YYYY.MM.DD】")]
for mx, mw, lab, val in meta:
    text(s, mx, 5.89, mw, 0.26, lab, size=9.4, color=ON_DARK_MUTED, bold=True, spc=1.0, font_en=FONT_NUM)
    text(s, mx, 6.24, max(mw, 2.9), 0.38, val, size=17, color=WHITE, bold=True)
text(s, 0.86, 7.09, 11.2, 0.24,
     "非官方原创模板 · 与海康威视及其关联公司无任何关联、未获其授权或背书 · 不含官方 Logo",
     size=9.0, color=ON_DARK_MUTED, spc=0.2)
set_notes(s, "【开场 30–45 秒】各位评委好，我是【姓名】，来自【部门】，岗位是【岗位】。我的汇报主题是「向新而行」。接下来我会用 12 分钟左右，回答三个问题：试用期我交付了什么、我成长在哪里、转正后我准备怎么干。\n\n【替换清单】封面上的姓名、部门岗位、汇报日期、年度。\n【使用提醒】本文件是原创非官方模板，不是海康威视官方或内部资料；如需公司品牌版式，请使用公司内部模板并遵循内部规范。")

# =====================================================================
# 02 · CONTENTS
# =====================================================================
s = blank(prs, WHITE)
rect(s, 0, 0, 4.44, 7.5, fill=INK)
rect(s, 4.42, 0, 0.055, 7.5, fill=RED)
rings(s, 0.28, 6.48, [0.9, 1.7, 2.6], [INK_LINE, INK_LINE, INK_LINE], [1.4, 1.0, 0.8], transparency=22)
oval(s, 0.18, 6.38, 0.2, 0.2, fill=RED_BRIGHT)
text(s, 0.74, 0.68, 3.3, 0.28, "CONTENTS  /  汇报路线", size=11.2, color=RED_BRIGHT, bold=True, spc=1.4, font_en=FONT_NUM)
text(s, 0.68, 1.04, 3.4, 0.96, "目录", size=54, color=WHITE, bold=True, line_spacing=1.0, spc=2.0)
text(s, 0.74, 2.22, 3.22, 1.46,
     "先给答案，再给证据。\n用 14 页回答三个问题：\n做了什么 · 成长在哪\n接下来怎么做。",
     size=15.2, color=ON_DARK, line_spacing=1.55)
line(s, 0.74, 6.18, 3.86, 6.18, INK_LINE, 0.9)
text(s, 0.74, 6.38, 3.2, 0.3, "汇报人：【你的姓名】", size=13.4, color=WHITE, bold=True)
text(s, 0.74, 6.76, 3.3, 0.3, "【部门 · 岗位】  |  【YYYY.MM】", size=11.4, color=ON_DARK_MUTED)

toc = [
    ("01", "答卷", "目标与交付", "岗位目标 · 试用期跃迁 · 两个关键交付", "P.03–07"),
    ("02", "复盘", "能力与改进", "六项能力进阶 · 三个短板与行动 · 协作反馈", "P.08–10"),
    ("03", "行动", "建议与规划", "给团队的两点建议 · 转正后的 30 / 60 / 90 天", "P.11–12"),
    ("04", "承诺", "支持与申请", "需要的支持与我的承诺 · 结语", "P.13–14"),
]
xs = 5.32
for i, (num, main, sub, desc, pages) in enumerate(toc):
    y = 1.02 + i * 1.27
    text(s, xs, y - 0.09, 1.08, 0.78, num, size=48, color=RED, bold=True, font_en=FONT_NUM, line_spacing=1.0)
    rich(s, xs + 1.11, y - 0.03, 4.42, 0.46,
         [[(main, {"size": 24.5, "bold": True, "color": TEXT}), ("｜", {"size": 22, "color": LINE, "bold": False}),
           (sub, {"size": 22.0, "bold": True, "color": TEXT})]], line_spacing=1.0)
    text(s, xs + 1.13, y + 0.50, 5.1, 0.3, desc, size=12.6, color=MUTED)
    text(s, 11.12, y + 0.05, 1.49, 0.26, pages, size=10.3, color=MUTED_2, bold=True, align=PP_ALIGN.RIGHT, font_en=FONT_NUM, spc=0.4)
    if i < 3:
        line(s, xs + 1.12, y + 0.99, R, y + 0.99, LINE, 0.75)
# appendix ribbon
rect(s, xs + 1.12, 6.24, 6.165, 0.43, fill=PAPER, line=LINE, lw=0.75, rounded=True, radius=0.16)
rect(s, xs + 1.27, 6.38, 0.15, 0.15, fill=RED)
text(s, xs + 1.55, 6.32, 4.6, 0.27, "附录  /  六个高频追问的备答思路", size=11.6, color=TEXT, bold=True)
text(s, xs + 6.13, 6.32, 1.0, 0.27, "P.15", size=10.3, color=RED, bold=True, align=PP_ALIGN.RIGHT, font_en=FONT_NUM)
set_notes(s, "【串场 20 秒】我的汇报分四部分：先用一页给结论，再用目标和两个具体交付说明「我做到了」；接着复盘能力与不足，最后给团队建议和转正后的计划。\n\n【建议】目录不要照本宣科念，点出主线即可：结果 → 复盘 → 行动 → 承诺。页码已与当前 15 页版本对应；增删页面后请同步修改目录页码。")

# =====================================================================
# 03 · EXECUTIVE SUMMARY
# =====================================================================
s = blank(prs, WHITE)
header(s, "EXECUTIVE SUMMARY  /  开篇", "一页看懂：三个结果，回答我的试用期",
       "证据比表态更有说服力。先用 60 秒，给各位评委一张完整的「试用期答卷」。")
# left conclusion card
lx, ly, lw, lh = 0.72, 2.07, 4.17, 4.52
rect(s, lx, ly, lw, lh, fill=INK, rounded=True, radius=0.065)
rect(s, lx + 0.33, ly + 0.34, 0.36, 0.06, fill=RED_BRIGHT)
text(s, lx + 0.33, ly + 0.51, 3.4, 0.25, "核心结论  /  BOTTOM LINE", size=10.8, color=RED_BRIGHT, bold=True, spc=1.2, font_en=FONT_NUM)
rich(s, lx + 0.30, ly + 0.89, 3.56, 0.96,
     [[("3", {"size": 68, "color": WHITE, "bold": True, "font_en": FONT_NUM}),
       ("  /  3", {"size": 40, "color": RED_BRIGHT, "bold": True, "font_en": FONT_NUM})]], line_spacing=0.95)
text(s, lx + 0.33, ly + 1.88, 3.45, 0.42, "项试用期目标全部达成", size=22.5, color=WHITE, bold=True)
text(s, lx + 0.33, ly + 2.43, 3.50, 0.92,
     "从跟岗学习到独立负责模块交付，\n我已完成从「被带着做」\n到「对结果负责」的转变。",
     size=14.2, color=ON_DARK, line_spacing=1.38)
rect(s, lx + 0.33, ly + 3.72, 3.50, 0.50, fill=RED, rounded=True, radius=0.17)
text(s, lx + 0.33, ly + 3.72, 3.50, 0.50, "拟申请：按期转正", size=14.5, color=WHITE, bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
# three evidence rows
rx, rw = 5.17, 7.443
rows = [("12 项", "关键任务按期闭环",
         "共承接 13 项任务、全部闭环：12 项按期并一次通过验收；1 项延期，提前预警、次月首周闭环。"),
        ("78%", "单份报告整理提效",
         "把 4 类设备数据汇总从平均 3 小时缩短到 40 分钟，方案已沉淀为 SOP 与模板。"),
        ("5 份", "可复用方法资产沉淀",
         "2 份 SOP、2 份模板、1 个自动化脚本，试用期内被团队引用 30+ 次。")]
for i, (num, lab, desc) in enumerate(rows):
    yy = 2.07 + i * 1.54
    rect(s, rx, yy, rw, 1.37, fill=PAPER, line=LINE, lw=0.75, rounded=True, radius=0.09)
    # big number with smaller unit
    parts = [("12", {"size": 43, "color": RED, "bold": True, "font_en": FONT_NUM}), (" ", {"size": 21, "color": RED, "bold": True}), ("项", {"size": 22, "color": RED, "bold": True})] if i == 0 else ([("78", {"size": 43, "color": RED, "bold": True, "font_en": FONT_NUM}), ("%", {"size": 25, "color": RED, "bold": True})] if i == 1 else [("5", {"size": 43, "color": RED, "bold": True, "font_en": FONT_NUM}), (" ", {"size": 21, "color": RED, "bold": True}), ("份", {"size": 22, "color": RED, "bold": True})])
    rich(s, rx + 0.30, yy + 0.19, 2.02, 0.78, [parts], line_spacing=1.0)
    text(s, rx + 0.32, yy + 0.98, 1.9, 0.23, ["RESULT  /  交付", "EFFICIENCY  /  效率", "ASSETS  /  沉淀"][i],
         size=8.6, color=MUTED_2, bold=True, spc=0.9, font_en=FONT_NUM)
    line(s, rx + 2.19, yy + 0.27, rx + 2.19, yy + 1.10, LINE, 1.0)
    text(s, rx + 2.49, yy + 0.22, 4.68, 0.34, lab, size=19.5, color=TEXT, bold=True)
    text(s, rx + 2.49, yy + 0.66, 4.69, 0.60, desc, size=12.7, color=MUTED, line_spacing=1.25)
text(s, 0.72, 6.69, 11.89, 0.22,
     "口径说明：本页为演示用示例数据，按「按期完成里程碑并通过验收」统计；请替换为你的真实 OKR、项目台账或主管认可的证据。",
     size=8.6, color=MUTED_2)
footer(s, 3, TOTAL)
set_notes(s, "【60 秒结论】先用一句话回答：我的三项试用期目标全部达成。接着用手指或动画依次点出三个证据：任务交付 12 项按期闭环；效率上把单份报告从 3 小时缩短到 40 分钟、提效 78%；还把做法沉淀为 5 份可复用资产。最后明确表达：我申请按期转正。\n\n【替换指引】\n1. 三个数字换成你最有把握、能拿出证据的结果；不要为了好看编数据。\n2. 每个数字旁边备注口径、统计周期和证据来源。\n3. 页面底部「演示用示例数据」的说明在换成真实数据后删除。\n【可能追问】13 项里为什么有 1 项延期？→ 第 7 页有复盘，主动承认并说明改进。")

# =====================================================================
# 04 · ROLE & OBJECTIVES
# =====================================================================
s = blank(prs, WHITE)
header(s, "01  答卷 · 岗位与目标  /  ROLE & OBJECTIVES", "先对齐期待：我的岗位、目标与衡量方式",
       "转正答辩的第一个问题不是「我有多努力」，而是「我是否达到岗位要求」。")
text(s, 0.72, 2.10, 3.3, 0.26, "我的角色  /  MY ROLE", size=10.8, color=RED, bold=True, spc=1.0, font_en=FONT_NUM)
text(s, 0.69, 2.42, 3.48, 1.30, "区域交付的\n「最后一公里」", size=29.0, color=INK, bold=True, line_spacing=1.35)
rect(s, 0.73, 3.985, 0.56, 0.065, fill=RED)
text(s, 0.72, 4.20, 3.34, 1.26,
     "作为解决方案交付工程师（示例），我负责把方案从纸面落到客户现场：澄清需求、推进落地、完成验收，并把经验带回团队。",
     size=14.0, color=TEXT, line_spacing=1.42)
# three role keywords
for i, (lab, kw) in enumerate([("需求", "澄清"), ("现场", "落地"), ("验收", "复盘")]):
    xx = 0.72 + i * 1.135
    rect(s, xx, 5.66, 1.02, 0.49, fill=SOFT_BLUE, rounded=True, radius=0.18)
    text(s, xx, 5.66, 1.02, 0.49, lab + kw, size=12.2, color=NAVY, bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    if i < 2:
        text(s, xx + 1.02, 5.66, 0.115, 0.49, "›", size=17, color=RED, bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
text(s, 0.72, 6.42, 3.4, 0.25, "岗位使命：让方案在现场真正跑起来", size=10.6, color=MUTED_2)
# goal matrix
tx, tw = 4.45, 8.16
rect(s, tx, 2.09, tw, 0.55, fill=INK, rounded=True, radius=0.12)
cols_x = [tx + 0.24, tx + 3.47, tx + 5.95]
for cx_, head in zip(cols_x, ["试用期目标  /  主管的期待", "衡量方式  /  怎么算做到", "我的结果  /  证据"]):
    text(s, cx_, 2.09, 2.60 if cx_ == cols_x[1] else 2.55, 0.55, head, size=11.6 if cx_ == cols_x[1] else 12.0, color=WHITE, bold=True, anchor=MSO_ANCHOR.MIDDLE)
goals = [("G1", "融入业务，站稳岗位", "掌握核心产品线与标准交付流程", "通过产品与流程上岗测评", "✓ 第 2 月达标"),
         ("G2", "独立交付，对结果负责", "作为模块负责人完成端到端交付", "按期交付率 ≥ 90%，一次验收通过", "✓ 12 / 13 · 92%"),
         ("G3", "沉淀方法，帮助团队", "把个人经验转化为可复用资产", "可复用资产 ≥ 3 份，团队引用 ≥ 20 次", "✓ 5 份 · 复用 30+")]
for i, (g, title, detail, measure, result) in enumerate(goals):
    yy = 2.79 + i * 1.29
    rect(s, tx, yy, tw, 1.16, fill=WHITE, line=LINE, lw=0.9, rounded=True, radius=0.085)
    rect(s, tx + 0.235, yy + 0.24, 0.43, 0.29, fill=RED_WASH, rounded=True, radius=0.18)
    text(s, tx + 0.235, yy + 0.24, 0.43, 0.29, g, size=10.2, color=RED, bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, font_en=FONT_NUM)
    text(s, cols_x[0] + 0.58, yy + 0.18, 2.77, 0.32, title, size=17.2, color=INK, bold=True)
    text(s, cols_x[0], yy + 0.64, 3.15, 0.28, detail, size=12.2, color=MUTED)
    text(s, cols_x[1], yy + 0.27, 2.36, 0.64, measure, size=13.2, color=TEXT, bold=False, line_spacing=1.25, anchor=MSO_ANCHOR.MIDDLE)
    text(s, cols_x[2], yy + 0.27, 2.0, 0.64, result, size=14.5, color=RED, bold=True, anchor=MSO_ANCHOR.MIDDLE)
    if i < 2:
        pass
text(s, 4.46, 6.66, 8.1, 0.24, "目标来源：入职 30 / 60 / 90 天沟通 + 主管确认的试用期 OKR（演示示例）", size=9.0, color=MUTED_2)
footer(s, 4, TOTAL)
set_notes(s, "【45 秒】这一页回答「岗位要求我做成什么」。我先把岗位翻译成一句话：区域交付的最后一公里。然后用主管确认的三项试用期目标建立评价坐标：融入业务、独立交付、沉淀方法。每项目标都有明确的衡量方式和结果，分别是 G1、G2、G3。\n\n【替换指引】\n· 左侧换成你的岗位使命和 3 个核心职责关键词。\n· 三行目标优先用入职时主管确认的 OKR / 试用期任务书原文改写，避免自己发明标准。\n· 「我的结果」写到能验证的粒度；证据可以是台账、验收单、邮件、代码合并记录、测评成绩等。\n【可能追问】目标是谁定的？→ 说明与主管 1v1 对齐的时间和调整过程。")

# =====================================================================
# 05 · TIMELINE (dark)
# =====================================================================
s = blank(prs, INK)
header(s, "01  答卷 · 试用期跃迁  /  GROWTH TIMELINE", "四个阶段：从「跟着做」到「我来扛」",
       "回头看，试用期不是一条平线，而是四个清晰的能力台阶。以下为示例成长路径。", dark=True)
# rail
xs_cards = [0.72 + i * 3.03 for i in range(4)]
line(s, xs_cards[0] + 0.38, 2.16, xs_cards[3] + 0.38, 2.16, INK_LINE, 1.6)
for x in xs_cards:
    oval(s, x + 0.29, 2.07, 0.18, 0.18, fill=RED_BRIGHT)
stages = [
    ("07月 · M1", "融入", "从学生到职场人",
     ["学完 3 条核心产品线，通过上岗测评", "跟访 3 个交付现场，整理 20 条常见问题", "建立每周复盘习惯，主动向导师请教"],
     "通过上岗测评"),
    ("08–09月 · M2–M3", "上手", "在带教下独立完成任务",
     ["在导师把关下，独立完成 4 项子任务", "产出首份验收材料，获客户确认", "建立问题台账，同类问题不再重复问"],
     "产出首份验收材料"),
    ("10–11月 · M4–M5", "独立", "从「我做」到「我负责」",
     ["首次担任模块负责人，对接客户与研发", "提前 3 天预警外部接口延期风险", "推动可先行部分先验收，剩余次月闭环"],
     "首次独立负责交付"),
    ("12月 · M6", "增效", "把经验变成团队资产",
     ["用脚本和模板重构报告整理流程", "单份报告耗时从 3 小时降到 40 分钟", "输出 1 份 SOP，完成 2 次内部分享"],
     "沉淀 1 套可复用方法"),
]
for i, (period, name, sub, bullets, milestone) in enumerate(stages):
    x = xs_cards[i]
    y, w, h = 2.43, 2.80, 4.32
    rect(s, x, y, w, h, fill=INK_CARD, line=INK_LINE, lw=0.9, rounded=True, radius=0.07)
    text(s, x + 0.26, y + 0.28, 1.88, 0.27, period, size=11.4, color=RED_BRIGHT, bold=True, spc=0.9, font_en=FONT_NUM)
    text(s, x + w - 0.82, y + 0.15, 0.58, 0.46, f"0{i+1}", size=26, color=INK_LINE, bold=True, align=PP_ALIGN.RIGHT, font_en=FONT_NUM)
    text(s, x + 0.24, y + 0.64, 1.9, 0.54, name, size=27.5, color=WHITE, bold=True)
    text(s, x + 0.26, y + 1.205, w - 0.4, 0.28, sub, size=13.0, color=ON_DARK_MUTED)
    for j, b in enumerate(bullets):
        by = y + 1.70 + j * 0.68
        rect(s, x + 0.275, by + 0.114, 0.065, 0.065, fill=RED_BRIGHT)
        text(s, x + 0.46, by, w - 0.68, 0.57, b, size=13.3, color=ON_DARK, line_spacing=1.38)
    line(s, x + 0.26, y + 3.69, x + w - 0.26, y + 3.69, INK_LINE, 0.9)
    text(s, x + 0.26, y + 3.76, w - 0.40, 0.20, "里程碑  /  MILESTONE", size=8.4, color=ON_DARK_MUTED, bold=True, spc=0.9, font_en=FONT_NUM)
    text(s, x + 0.26, y + 3.99, w - 0.38, 0.30, milestone, size=12.6, color=RED_BRIGHT, bold=True)
footer(s, 5, TOTAL, dark=True)
set_notes(s, "【60 秒】这一页讲成长曲线，不是流水账。M1 我重点在融入，拿到上岗测评；M2–M3 在导师把关下开始产出；M4–M5 第一次独立负责模块；M6 开始把经验变成方法，帮助团队。从「看懂」到「会做」，再到「能扛」，最后「善总结」。\n\n【替换指引】\n· 阶段名称可以保留作为叙事框架，时间范围按你的试用期改动。\n· 每个阶段只写 1 个最典型的成长事件 + 1 条可验证的证据。\n· 里程碑用可核对的节点，如通过测评、独立值班、首次主汇报、获得导师认可等。\n【注意】页面数据为示例，必须换成你的真实经历。")

# =====================================================================
# 06 · PROJECT CASE (STAR)
# =====================================================================
s = blank(prs, WHITE)
header(s, "01  答卷 · 关键交付①  /  PROJECT CASE", "把一件重复工作，做成可复用的方法",
       "示例项目｜巡检报告自动化：从「每月手工汇总」到「40 分钟出报告」。")
# left S/T card
lx, ly, lw, lh = 0.72, 2.07, 3.34, 4.50
rect(s, lx, ly, lw, lh, fill=INK, rounded=True, radius=0.07)
rect(s, lx + 0.29, ly + 0.33, 0.34, 0.055, fill=RED_BRIGHT)
text(s, lx + 0.29, ly + 0.48, 2.8, 0.26, "S / T  ·  情境与任务", size=10.8, color=RED_BRIGHT, bold=True, spc=1.2, font_en=FONT_NUM)
text(s, lx + 0.28, ly + 0.92, 2.84, 0.98, "一份报告，\n牵动 4 类数据", size=25.5, color=WHITE, bold=True, line_spacing=1.25)
text(s, lx + 0.29, ly + 1.98, 2.84, 1.15,
     "客户每月需人工汇总 4 类设备巡检数据，口径不一。我的任务：两周内独立给出标准化方案并完成交接。",
     size=13.1, color=ON_DARK, line_spacing=1.38)
line(s, lx + 0.29, ly + 3.27, lx + lw - 0.29, ly + 3.27, INK_LINE, 0.9)
for j, (k, v) in enumerate([("我的角色", "模块负责人 · 独立交付"), ("交付周期", "2 周，按期完成"), ("协作对象", "客户 · 研发 · 同事")]):
    ry = ly + 3.40 + j * 0.335
    text(s, lx + 0.29, ry, 0.92, 0.26, k, size=11.1, color=ON_DARK_MUTED)
    text(s, lx + 1.18, ry, 1.96, 0.26, v, size=11.7, color=WHITE, bold=True)
# right actions
ax, aw = 4.32, 8.293
text(s, ax, 2.09, 5.0, 0.26, "A  ·  我采取的行动  /  ACTION", size=10.8, color=RED, bold=True, spc=1.1, font_en=FONT_NUM)
acts = [("01", "对齐口径", "访谈 2 位客户接口人，把验收标准拆成 18 个可核验字段。"),
        ("02", "打通数据", "编写整理脚本，合并 4 类台账，自动标记 6 项异常。"),
        ("03", "教会别人", "输出 1 份 SOP 与模板，培训接口人，完成 2 轮试跑。")]
cw = (aw - 0.36) / 3
for i, (n, t, b) in enumerate(acts):
    x = ax + i * (cw + 0.18)
    y = 2.47
    rect(s, x, y, cw, 2.56, fill=PAPER, line=LINE, lw=0.9, rounded=True, radius=0.075)
    rect(s, x + 0.23, y + 0.24, 0.43, 0.045, fill=RED)
    text(s, x + 0.21, y + 0.38, 0.90, 0.51, n, size=29, color=RED, bold=True, font_en=FONT_NUM, line_spacing=1.0)
    text(s, x + 0.23, y + 0.97, cw - 0.46, 0.35, t, size=19.2, color=INK, bold=True)
    text(s, x + 0.23, y + 1.42, cw - 0.44, 0.96, b, size=13.3, color=TEXT, line_spacing=1.42)
# result band
by, bh = 5.24, 1.32
rect(s, ax, by, aw, bh, fill=INK, rounded=True, radius=0.085)
text(s, ax + 0.29, by + 0.16, 2.7, 0.24, "R  ·  结果  /  RESULT", size=10.3, color=RED_BRIGHT, bold=True, spc=1.1, font_en=FONT_NUM)
rich(s, ax + 0.29, by + 0.48, 2.72, 0.44,
     [[("3h", {"size": 27, "color": WHITE, "bold": True, "font_en": FONT_NUM}),
       ("  →  ", {"size": 23, "color": RED_BRIGHT, "bold": True}),
       ("40min", {"size": 27, "color": WHITE, "bold": True, "font_en": FONT_NUM})]], line_spacing=1.0)
text(s, ax + 0.31, by + 0.97, 2.65, 0.24, "单份报告整理耗时", size=10.8, color=ON_DARK_MUTED)
line(s, ax + 2.92, by + 0.31, ax + 2.92, by + 1.02, INK_LINE, 1.0)
rich(s, ax + 3.15, by + 0.48, 1.65, 0.44,
     [[("↓ 78%", {"size": 27, "color": RED_BRIGHT, "bold": True, "font_en": FONT_NUM})]], line_spacing=1.0)
text(s, ax + 3.17, by + 0.97, 1.7, 0.24, "整理耗时降低", size=10.8, color=ON_DARK_MUTED)
line(s, ax + 4.80, by + 0.31, ax + 4.80, by + 1.02, INK_LINE, 1.0)
text(s, ax + 5.03, by + 0.48, 2.98, 0.44, "一次通过验收", size=23.5, color=WHITE, bold=True)
text(s, ax + 5.05, by + 0.97, 2.98, 0.24, "连续 2 个月零返工（示例）", size=10.8, color=ON_DARK_MUTED)
text(s, 0.72, 6.69, 11.89, 0.22,
     "注：以上为演示用虚构案例与数据，仅示范「情境—任务—行动—结果」的写法；请替换为你的真实项目、个人贡献与可核验结果。",
     size=8.6, color=MUTED_2)
footer(s, 6, TOTAL)
set_notes(s, "【75 秒，STAR 叙事】\nS 情境：客户每月要人工汇总 4 类设备巡检数据，口径不统一。\nT 任务：我作为模块负责人，要在 2 周内独立完成标准化方案并交接。\nA 行动：三件事——先访谈接口人对齐验收口径，把标准拆成 18 个字段；再用脚本整合数据和异常；最后不是自己会用就完了，而是写 SOP、做培训、两轮试跑，让别人也能用。\nR 结果：单份报告从 3 小时降到 40 分钟，提效 78%，一次通过验收。\n\n【替换指引】\n· 选择 1 个你最能讲清个人贡献的项目，不要讲成团队成果汇报。\n· 行动部分用第一人称，突出你的判断与动作；用数字说明规模、速度、质量。\n· 结果必须有对比基线（之前 vs 之后）。无数据的部分可用客户/导师原话，但需征得同意。\n【可能追问】哪一部分是你独立完成的？→ 明确边界，别把团队功劳都归为自己。")

# =====================================================================
# 07 · DELIVERY DASHBOARD
# =====================================================================
s = blank(prs, WHITE)
header(s, "01  答卷 · 关键交付②  /  DELIVERY DASHBOARD", "用数据看交付：任务量上来了，质量没有掉队",
       "试用期共承接 13 项任务，全部通过验收；其中 12 项按期闭环，1 项延期后次月首周闭环。")
# chart card
cx0, cy0, cw0, ch0 = 0.72, 2.08, 6.56, 4.50
rect(s, cx0, cy0, cw0, ch0, fill=PAPER, line=LINE, lw=0.9, rounded=True, radius=0.07)
text(s, cx0 + 0.32, cy0 + 0.27, 3.2, 0.32, "月度任务闭环（项）", size=17.0, color=INK, bold=True)
# legend
rect(s, cx0 + 4.22, cy0 + 0.35, 0.125, 0.125, fill=NAVY, rounded=True, radius=0.25)
text(s, cx0 + 4.40, cy0 + 0.285, 0.78, 0.24, "按期闭环", size=10.2, color=MUTED)
rect(s, cx0 + 5.28, cy0 + 0.35, 0.125, 0.125, fill=RED_WASH, line="EAB9C0", lw=0.6, rounded=True, radius=0.25)
text(s, cx0 + 5.47, cy0 + 0.285, 0.80, 0.24, "未按期", size=10.2, color=MUTED)
# plot coordinates
left_axis = cx0 + 0.82
right_plot = cx0 + cw0 - 0.34
base_y = cy0 + 3.53
top_y = cy0 + 1.03
unit = (base_y - top_y) / 3.0
for v in [1, 2, 3]:
    gy = base_y - v * unit
    line(s, left_axis, gy, right_plot, gy, LINE, 0.85)
    text(s, cx0 + 0.30, gy - 0.13, 0.38, 0.26, str(v), size=10.6, color=MUTED_2, align=PP_ALIGN.RIGHT, font_en=FONT_NUM, anchor=MSO_ANCHOR.MIDDLE)
line(s, left_axis, base_y, right_plot, base_y, "BDC9D9", 0.9)
text(s, cx0 + 0.30, base_y - 0.13, 0.38, 0.26, "0", size=10.6, color=MUTED_2, align=PP_ALIGN.RIGHT, font_en=FONT_NUM, anchor=MSO_ANCHOR.MIDDLE)
months = ["07月", "08月", "09月", "10月", "11月", "12月"]
plan = [1, 2, 2, 3, 3, 2]
done = [1, 2, 2, 3, 2, 2]
plot_w = right_plot - left_axis
for i in range(6):
    center_x = left_axis + (i + 0.5) * plot_w / 6
    bw = 0.44
    # planned capsule
    ph = plan[i] * unit
    rect(s, center_x - bw / 2, base_y - ph, bw, ph, fill=RED_WASH if plan[i] > done[i] else SOFT_BLUE, rounded=True, radius=0.5)
    # completed overlay
    dh = done[i] * unit
    rect(s, center_x - bw / 2, base_y - dh, bw, dh, fill=NAVY, rounded=True, radius=0.5)
    lab = f"{done[i]}/{plan[i]}"
    is_gap = plan[i] > done[i]
    text(s, center_x - 0.52, base_y - ph - 0.39, 1.04, 0.30, lab, size=14.0 if not is_gap else 14.4,
         color=RED if is_gap else NAVY, bold=True, align=PP_ALIGN.CENTER, font_en=FONT_NUM)
    text(s, center_x - 0.42, base_y + 0.15, 0.84, 0.27, months[i], size=11.9, color=TEXT if not is_gap else RED, bold=is_gap, align=PP_ALIGN.CENTER)
# annotation under chart
text(s, cx0 + 0.32, cy0 + 4.025, cw0 - 0.64, 0.40,
     "口径：按期 = 在承诺里程碑当日或之前完成并通过验收；柱顶标注「按期闭环数 / 计划数」。数据为演示示例。",
     size=9.3, color=MUTED_2, line_spacing=1.25)
# right key takeaways
rx, rw = 7.59, 5.023
right_cards = [
    ("01", "交付量  /  VOLUME", "从 1 项/月，到最高 3 项/月", "任务承接量稳步提升，逐步独立承担更完整的交付任务。"),
    ("02", "交付质量  /  QUALITY", "13 项全部闭环，验收一次通过", "含 1 项延期闭环，无重大返工；检查清单让交付可追溯。"),
    ("03", "风险意识  /  RISK", "提前 3 天预警，把影响降到最低", "外部接口延期：可先行部分先验收，剩余项次月首周闭环。"),
]
for i, (num, kick, title, desc) in enumerate(right_cards):
    yy = 2.08 + i * 1.56
    rect(s, rx, yy, rw, 1.38, fill=WHITE, line=LINE, lw=0.9, rounded=True, radius=0.085)
    rect(s, rx + 0.28, yy + 0.245, 0.36, 0.05, fill=RED)
    text(s, rx + 0.28, yy + 0.36, 4.4, 0.23, num + "  ·  " + kick, size=10.4, color=RED, bold=True, spc=0.9, font_en=FONT_NUM)
    text(s, rx + 0.28, yy + 0.64, rw - 0.56, 0.34, title, size=17.0, color=INK, bold=True)
    text(s, rx + 0.28, yy + 0.99, rw - 0.52, 0.32, desc, size=11.9, color=MUTED)
footer(s, 7, TOTAL)
set_notes(s, "【60 秒】先读标题：任务量上来了，质量没有掉队。左边柱状图按月份看：从 7 月 1 项，到 10、11 月每月计划 3 项。柱顶标注是「按期闭环数 / 计划数」：1/1、2/2、2/2、3/3、2/2 都按期闭环；只有 11 月是 2/3，粉色那一段就是未按期的那 1 项。右边三个读数：交付量稳步提升；13 项全部闭环、验收一次通过（其中 1 项延期闭环）；对 11 月的延期，我提前 3 天预警，把可先行部分先验收，剩余项次月首周闭环。\n\n【替换指引】\n· 把 6 个月的计划数/按期数改成你的真实台账，重新画柱形即可（形状可直接编辑）；总数要一致：本例计划 13，按期 12，另有 1 项延期后闭环。\n· 如果任务不是按「项」计，可以换成需求数、活动场次、交付批次等。\n· 有延期不丢人，讲清楚原因、你的动作和最终结果，比全绿的假数据更可信。\n【可能追问】11 月那项为什么延期？→ 主责在外部接口，但我没有等，提前同步风险并拆解可先行工作；最终次月首周闭环。")

# ---------------------------------------------------------------------
# 08 · CAPABILITY GROWTH
# =====================================================================
s = blank(prs, WHITE)
header(s, "02  复盘 · 能力进阶  /  CAPABILITY MAP", "六项能力：从「达到期待」到「交出惊喜」",
       "结合项目复盘、主管 1v1 反馈与同事观察的自我校准（示例）。把抽象成长，翻译成可被观察的行为变化。")
caps = [
    ("01", "专业交付", "达到期待", "按流程完成交待的任务", "独立识别风险，对结果负责", "独立负责 2 次模块交付，12 项按期闭环"),
    ("02", "问题解决", "超出期待", "遇阻第一反应是问导师", "先拆问题，再带方案求助", "主导巡检报告自动化，单份耗时 ↓78%"),
    ("03", "协作沟通", "达到期待", "被动等待任务同步", "主动对齐预期，提前预警", "提前 3 天预警接口风险，协调三方推进"),
    ("04", "客户意识", "达到期待", "关注交付动作本身", "从使用场景反推方案", "跟访 3 个现场，沉淀 20 条高频问题清单"),
    ("05", "学习迁移", "超出期待", "按需、零散地学习", "体系化学习并输出分享", "通过上岗测评；完成 2 次内部分享"),
    ("06", "复盘沉淀", "超出期待", "做完就过，缺少复盘", "每次复盘都留下资产", "产出 5 份复用资产，团队引用 30+ 次"),
]
cw8, ch8 = 3.8177, 2.215
for i, (num, name, level, before, after, evidence) in enumerate(caps):
    col, row = i % 3, i // 3
    x = 0.72 + col * (cw8 + 0.22)
    y = 2.08 + row * (ch8 + 0.20)
    rect(s, x, y, cw8, ch8, fill=WHITE, line=LINE, lw=0.9, rounded=True, radius=0.075)
    rect(s, x + 0.27, y + 0.255, 0.38, 0.045, fill=RED)
    text(s, x + 0.25, y + 0.365, 0.5, 0.26, num, size=11.2, color=RED, bold=True, font_en=FONT_NUM)
    text(s, x + 0.77, y + 0.20, 1.55, 0.39, name, size=20.5, color=INK, bold=True)
    is_high = level == "超出期待"
    pill_fill = RED_WASH if is_high else SOFT_BLUE
    pill_fg = RED if is_high else NAVY
    px = x + cw8 - 1.24
    rect(s, px, y + 0.255, 1.00, 0.30, fill=pill_fill, rounded=True, radius=0.5)
    text(s, px, y + 0.255, 1.00, 0.30, level, size=9.4, color=pill_fg, bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    text(s, x + 0.27, y + 0.80, 0.8, 0.24, "试用期初", size=9.5, color=MUTED_2, bold=True, anchor=MSO_ANCHOR.MIDDLE)
    text(s, x + 1.06, y + 0.765, cw8 - 1.28, 0.31, before, size=13.3, color=MUTED)
    text(s, x + 0.27, y + 1.16, 0.8, 0.26, "试用期末", size=9.5, color=RED, bold=True, anchor=MSO_ANCHOR.MIDDLE)
    text(s, x + 1.06, y + 1.12, cw8 - 1.24, 0.34, after, size=14.5, color=INK, bold=True)
    line(s, x + 0.27, y + 1.615, x + cw8 - 0.27, y + 1.615, LINE, 0.8)
    rect(s, x + 0.27, y + 1.745, 0.32, 0.27, fill=RED_PALE, rounded=True, radius=0.2)
    text(s, x + 0.27, y + 1.745, 0.32, 0.27, "证", size=8.7, color=RED, bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    text(s, x + 0.69, y + 1.715, cw8 - 0.89, 0.42, evidence, size=10.5, color=MUTED, line_spacing=1.16)
text(s, 0.72, 6.715, 11.89, 0.22, "评级为自评示例（待主管校准）：超越期待＝主动超出岗位要求；达到期待＝稳定满足岗位要求。请替换为真实行为与证据。", size=8.6, color=MUTED_2)
footer(s, 8, TOTAL)
set_notes(s, "【50 秒】成长不只是一个形容词。我把试用期拆成六个能力维度，每个都给出起点、现在的行为变化和一条证据。重点讲一两个最有体感的，比如问题解决：以前遇到阻碍第一反应是问导师，现在会先拆问题、带着备选方案去求助；再比如复盘沉淀：把巡检报告的做法写成了 SOP，别人可以直接用。\n\n【替换指引】\n· 六个维度可保留，也可以换成岗位胜任力模型里的词。\n· 「试用期初 → 试用期末」用行为和动作描述，别只写「提高了沟通能力」。\n· 评级是自评示例，最好事先请主管确认口径；不要自封超出期待。\n【可能追问】你说超出期待，有什么依据？→ 指向具体证据 + 主管/同事反馈。")

# =====================================================================
# 09 · GAPS & ACTIONS (dark)
# =====================================================================
s = blank(prs, INK)
header(s, "02  复盘 · 差距与行动  /  GAPS & ACTIONS", "三个真实短板，和三件正在做的事",
       "不回避问题，也不空谈决心：每个短板都对应一个可量化、可检查的改进动作。", dark=True, title_size=30)
gaps = [
    ("01", "风险意识", "风险预警偏慢",
     "外部接口延期时，我想着自己先扛，风险上报比实际晚了 2 天。",
     ["阻塞 48 小时内升级，附影响判断和两个备选方案。", "每周五更新红黄绿清单，同步项目群。"],
     "12 月起连续 4 周清单准时更新；最近一次风险提前 3 天暴露。"),
    ("02", "表达方式", "结论不够前置",
     "导师反馈：向非技术同事汇报时术语偏多，重点不够突出。",
     ["用「结论—依据—请求」写周报；重要汇报前做 10 分钟试讲。", "汇报后记录反馈，下次逐项检查。"],
     "连续 4 周按新结构写周报，主管反馈「结论清晰」；本次答辩约 12 分钟。"),
    ("03", "业务思维", "建议缺少量化",
     "第一版改进建议只写「提升效率」，没算清能省多少、要花多少。",
     ["每条建议附「问题规模 × 改善幅度 × 实施成本」估算。", "先小范围试点，用数据验证后再推广。"],
     "月底前产出 1 份带测算的试点提案，并拿到主管反馈。"),
]
gw9 = (11.893 - 2 * 0.24) / 3
for i, (num, tag, title, observed, actions, proof) in enumerate(gaps):
    x = 0.72 + i * (gw9 + 0.24)
    y, h = 2.06, 4.70
    rect(s, x, y, gw9, h, fill=INK_CARD, line=INK_LINE, lw=0.9, rounded=True, radius=0.065)
    rect(s, x + 0.29, y + 0.28, 0.40, 0.28, fill=RED, rounded=True, radius=0.2)
    text(s, x + 0.29, y + 0.28, 0.40, 0.28, num, size=10.2, color=WHITE, bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, font_en=FONT_NUM)
    text(s, x + 0.83, y + 0.295, 2.6, 0.26, tag + "  /  GAP " + num, size=10.3, color=RED_BRIGHT, bold=True, spc=0.8, font_en=FONT_NUM)
    text(s, x + 0.28, y + 0.70, gw9 - 0.52, 0.43, title, size=23.5, color=WHITE, bold=True)
    # observed
    text(s, x + 0.29, y + 1.27, 3.0, 0.22, "我看到的  /  OBSERVED", size=9.6, color=ON_DARK_MUTED, bold=True, spc=0.8, font_en=FONT_NUM)
    text(s, x + 0.29, y + 1.52, gw9 - 0.53, 0.60, observed, size=12.4, color=ON_DARK, line_spacing=1.34)
    line(s, x + 0.29, y + 2.19, x + gw9 - 0.29, y + 2.19, INK_LINE, 0.9)
    # actions: one-line and two-line variants occupy fixed slots
    text(s, x + 0.29, y + 2.32, 3.0, 0.22, "我正在做的  /  ACTION", size=9.6, color=RED_BRIGHT, bold=True, spc=0.8, font_en=FONT_NUM)
    slot_y = [y + 2.61, y + 3.15]
    for j, act in enumerate(actions):
        ay = slot_y[j]
        rect(s, x + 0.30, ay + 0.105, 0.065, 0.065, fill=RED_BRIGHT)
        text(s, x + 0.49, ay, gw9 - 0.78, 0.52, act, size=12.4, color=WHITE, line_spacing=1.33)
    # proof pinned bottom
    rect(s, x + 0.24, y + h - 1.04, gw9 - 0.48, 0.83, fill="0D203A", rounded=True, radius=0.10)
    text(s, x + 0.40, y + h - 0.96, 3.15, 0.21, "怎样算改好  /  CHECKPOINT", size=9.0, color=ON_DARK_MUTED, bold=True, spc=0.9, font_en=FONT_NUM)
    text(s, x + 0.40, y + h - 0.715, gw9 - 0.78, 0.44, proof, size=10.6, color=ON_DARK, line_spacing=1.24)
footer(s, 9, TOTAL, dark=True)
set_notes(s, "【70 秒】讲缺点最忌讳两点：一是假谦虚「我的缺点是太追求完美」，二是只认错没有行动。我选三个真实的、和岗位相关的短板：第一，风险预警偏慢，我曾经想自己先扛，结果晚上报了 2 天，现在我的规则是阻塞 48 小时内升级并带两个备选方案；第二，表达不够结论前置，导师提醒我术语太多，现在我按结论、依据、请求三段式准备周报和汇报，本次答辩也在刻意练习；第三，建议缺少量化，所以我要求每条建议先算账，再小范围试点。\n\n【替换指引】\n· 每个短板要有一个具体的小例子（不点名、不指责他人），以及正在做的行动和可验证的时间点。\n· 不要写致命诚信问题或岗位硬门槛缺陷；选「能改、正在改、已有初步变化」的短板。\n· 以上为示例，请换成主管真实反馈过、你自己认可的问题。")

# =====================================================================
# 10 · VOICES / FEEDBACK
# =====================================================================
s = blank(prs, WHITE)
header(s, "02  复盘 · 他评与反馈  /  VOICES FROM THE TEAM", "他们怎么说：来自主管、导师与伙伴的反馈",
       "自评只是起点，他评校准偏差。以下为示范表述，公开发布前请取得对方同意并据实替换。")
quotes = [
    ("主管视角  /  MANAGER", "交给 TA 的模块，我不用反复追进度。TA 会主动带着方案来讨论，而不是只带着问题来。", "【直属主管】", "关注点：结果担当 · 主动性"),
    ("带教导师  /  MENTOR", "上手比预期快。更难得的是，TA 把自己踩过的坑写成了 SOP，新同事现在可以直接用。", "【带教导师】", "关注点：学习速度 · 沉淀分享"),
    ("协作伙伴  /  PEERS", "需求变更时会第一时间同步影响范围；验收材料清楚，配合起来很省心。", "【协作伙伴】", "关注点：协作透明 · 交付靠谱"),
]
qw10 = (11.893 - 2 * 0.22) / 3
for i, (role, quote, sign, focus) in enumerate(quotes):
    x = 0.72 + i * (qw10 + 0.22)
    y, h = 2.06, 3.25
    rect(s, x, y, qw10, h, fill=WHITE, line=LINE, lw=0.9, rounded=True, radius=0.075)
    rect(s, x, y, 0.10, h, fill=RED, rounded=True, radius=0.5)
    text(s, x + 0.32, y + 0.23, 2.6, 0.47, "“", size=50, color=RED, bold=True, font_en="Georgia", line_spacing=0.9)
    text(s, x + 1.02, y + 0.34, qw10 - 1.30, 0.26, role, size=10.5, color=RED, bold=True, spc=1.0, font_en=FONT_NUM)
    text(s, x + 0.34, y + 0.92, qw10 - 0.62, 1.45, quote, size=15.4, color=INK, bold=True, line_spacing=1.52)
    line(s, x + 0.34, y + 2.42, x + qw10 - 0.32, y + 2.42, LINE, 0.9)
    text(s, x + 0.34, y + 2.57, 2.0, 0.26, sign, size=12.6, color=INK, bold=True)
    text(s, x + 0.34, y + 2.87, qw10 - 0.64, 0.22, focus, size=10.1, color=MUTED)
# feedback-to-action strip
sy = 5.54
rect(s, 0.72, sy, 11.893, 1.18, fill=INK, rounded=True, radius=0.085)
text(s, 0.99, sy + 0.18, 4.2, 0.25, "从反馈到行动  /  FROM FEEDBACK TO ACTION", size=10.2, color=RED_BRIGHT, bold=True, spc=1.0, font_en=FONT_NUM)
actions10 = [("01", "风险前置", "阻塞 48 小时内升级"), ("02", "结论先行", "汇报第一句先给结论"), ("03", "文档先行", "交接前写清责任与时间")]
wid = (11.893 - 0.56) / 3
for i, (n, t, b) in enumerate(actions10):
    ax = 0.99 + i * wid
    text(s, ax, sy + 0.615, 0.36, 0.26, n, size=11.2, color=RED_BRIGHT, bold=True, font_en=FONT_NUM)
    text(s, ax + 0.39, sy + 0.59, 1.08, 0.30, t, size=13.3, color=WHITE, bold=True)
    text(s, ax + 1.43, sy + 0.61, wid - 1.60, 0.28, b, size=10.1, color=ON_DARK)
    if i < 2:
        line(s, ax + wid - 0.10, sy + 0.60, ax + wid - 0.10, sy + 0.92, INK_LINE, 1.0)
text(s, 0.72, 6.795, 11.893, 0.21, "注：以上为示例反馈，非真实评价。请替换为你实际听过的反馈并征得授权；无授权时不引用原话，改为匿名概括。", size=8.4, color=MUTED_2)
footer(s, 10, TOTAL)
set_notes(s, "【45 秒】这一页用他评校准自评，三个视角分别对应三组期待：主管最看重结果担当和主动带着方案来；导师看到的是学习速度和分享意愿；协作伙伴的感受最直接，需求变更时能否第一时间同步影响范围，验收材料是否清楚。引用的每一句评价都必须真实、经对方同意，不要编造或夸大。\n\n【替换指引】\n· 分别向主管、导师、经常协作的同事各要 1 句具体反馈（最好含一个细节）。\n· 如果没有正式引用授权，就用匿名概括，例如「主管反馈：交付可靠性明显提升」。\n· 下方三行写出你针对反馈做了什么，别让反馈只停留在装饰。\n【注意】页面为示范文案，不代表任何真实个人评价。")

# =====================================================================
# 11 · PROPOSALS
# =====================================================================
s = blank(prs, WHITE)
header(s, "03  行动 · 建设性建议  /  PROPOSALS", "两点来自一线的建议：小改动，真省力",
       "先讲观察到的问题，再给低成本、可试点的方案，最后说明预期收益与验证方式。以下为示例。")
props = [
    ("01", "知识复用  /  KNOWLEDGE REUSE", "建立「避坑清单」\n共享知识库",
     "同类问题在 3 个项目重复出现，新同学平均要问 5 次以上，老同事被反复打断。",
     "按产品线整理 1 页「常见问题 × 解法 × 责任人」清单；每次复盘更新一条，新项目启动必读。",
     "目标：新同学上手周期缩短约 20%（待验证）。先在 1 个小组试点 1 个月，用前后对比数据复盘。"),
    ("02", "流程提效  /  PROCESS EFFICIENCY", "统一月度报告的\n「一套口径」",
     "4 类设备数据由不同同事手工汇总，同一指标口径不一，平均每份返工约 2 小时。",
     "用 1 份标准模板 + 1 个校验脚本，字段和口径一次定义、多次复用；变更留版本记录。",
     "本岗已验证：单份整理耗时 ≤ 40 分钟。建议在 1 条交付线试跑 2 个月，再评估是否推广。"),
]
for i, (num, tag, title, obs, sug, exp) in enumerate(props):
    y, h = 2.06 + i * 2.23, 2.06
    rect(s, 0.72, y, 11.893, h, fill=WHITE, line=LINE, lw=0.9, rounded=True, radius=0.075)
    # dark panel sits on top of the card (avoids a visible seam between rounded blocks)
    rect(s, 0.74, y + 0.02, 3.48, h - 0.04, fill=INK, rounded=True, radius=0.09)
    rect(s, 1.04, y + 0.23, 0.36, 0.05, fill=RED_BRIGHT)
    text(s, 1.04, y + 0.40, 2.90, 0.26, num + "  /  " + tag, size=9.9, color=RED_BRIGHT, bold=True, spc=0.45, font_en=FONT_NUM)
    text(s, 1.035, y + 0.83, 3.05, 0.96, title, size=23.5, color=WHITE, bold=True, line_spacing=1.30)
    # right columns
    cxs = [4.49, 6.80, 9.93]
    cws = [2.06, 2.88, 2.49]
    headers11 = ["我观察到的  /  OBSERVATION", "我建议这样做  /  PROPOSAL", "预期收益与试点  /  IMPACT & PILOT"]
    bodies11 = [obs, sug, exp]
    for j in range(3):
        cx_, cw_ = cxs[j], cws[j]
        text(s, cx_, y + 0.27, cw_ + 0.12, 0.25, headers11[j], size=9.5, color=RED if j < 2 else NAVY, bold=True, spc=0.65, font_en=FONT_NUM)
        text(s, cx_, y + 0.68, cw_, h - 0.88, bodies11[j], size=12.8 if j != 1 else 12.9, color=TEXT if j != 2 else NAVY, bold=(j == 1), line_spacing=1.42)
        if j > 0:
            line(s, cx_ - 0.22, y + 0.32, cx_ - 0.22, y + h - 0.32, LINE, 0.9)
text(s, 0.72, 6.54, 11.893, 0.32, "", size=9)
rect(s, 0.72, 6.54, 11.893, 0.34, fill=PAPER, line=LINE, lw=0.75, rounded=True, radius=0.22)
rect(s, 0.94, 6.665, 0.085, 0.085, fill=RED)
text(s, 1.10, 6.585, 11.25, 0.27, "提建议的分寸：对事不对人  ·  先试点再推广  ·  用数据说话  ·  涉及跨团队的事项先与主管沟通", size=10.8, color=TEXT, bold=True, anchor=MSO_ANCHOR.MIDDLE)
set_notes(s, "【50 秒】提建议不是挑毛病，而是帮团队解决问题。建议一：我观察到同类问题在 3 个项目重复出现，新人要反复问，老同事被反复打断。我建议做一页「避坑清单」，按产品线整理常见问题、解法和责任人，每次复盘更新，新项目启动必读。预期新同学上手周期缩短约 20%，这是待验证的目标，所以建议先在一个小组试点一个月。\n建议二：月度报告数据来自不同同事手工汇总，口径不一，平均每份返工约 2 小时。建议一套标准模板加一个校验脚本，一次定义口径、多次复用；本岗已经验证整理可以控制在 40 分钟内，建议一条交付线试跑两个月再评估。\n\n【替换指引】\n· 只提 1–2 个你亲眼观察、且与你的岗位相关的问题；不要跨部门指点别人。\n· 建议要具体到「做什么、谁来做、多久、怎么评估」，预期收益诚实标注为预估或已验证。\n· 不提超出权限、需要大额预算或会否定其他团队的方案。")

# =====================================================================
# 12 · 30–60–90 DAY PLAN
# =====================================================================
s = blank(prs, WHITE)
header(s, "03  行动 · 转正后规划  /  30–60–90 DAY PLAN", "转正不是终点：我的 30 / 60 / 90 天计划",
       "从「能独立交付」到「让团队更省心」：每个阶段都有目标、关键动作和可衡量结果（示例规划）。")
plans = [
    ("30", "站稳脚跟", "DAY 01–30", "独立负责 1 个模块，交付零延误。",
     ["复盘 13 项交付，清零遗留行动项。", "与主管对齐季度目标与优先级。", "固化任务台账，每周做一次复盘。"],
     "季度工作台账、遗留问题清零清单", "负责模块按期交付率 100%", INK, "FFFFFF"),
    ("60", "主动破题", "DAY 31–60", "主导 1 项小型改进，提升团队效率。",
     ["试点「避坑清单」，收集 10 条反馈。", "把自动化脚本扩到 2 类新数据源。", "完成 1 次跨组分享，迭代 SOP。"],
     "试点复盘报告、SOP 第二版", "覆盖 ≥80% 常见场景；整理 ≤30 分钟/份", "2F5497", "E7EFFA"),
    ("90", "带动他人", "DAY 61–90", "成为可托付的骨干，开始带教新人。",
     ["带教 1 名新同事，完成首份验收。", "沉淀新人上手地图，完成 1 次内训。", "向主管汇报季度成果，共创下季 OKR。"],
     "新人带教记录、下一季度 OKR 提案", "新人独立完成 1 项任务；反馈 ≥4/5 分", RED, "FFFFFF"),
]
pw12 = (11.893 - 2 * 0.22) / 3
for i, (days, theme, span, goal, acts, deliverable, measure, col_bg, col_fg) in enumerate(plans):
    x, y, h = 0.72 + i * (pw12 + 0.22), 2.06, 4.74
    rect(s, x, y, pw12, h, fill=WHITE, line=LINE, lw=0.9, rounded=True, radius=0.075)
    rect(s, x, y, pw12, 0.90, fill=col_bg, rounded=True, radius=0.13)
    rect(s, x + 0.02, y + 0.55, pw12 - 0.04, 0.35, fill=col_bg)
    text(s, x + 0.28, y + 0.15, 1.02, 0.58, days, size=37.5, color=col_fg if i != 1 else "FFFFFF", bold=True, font_en=FONT_NUM, line_spacing=1.0)
    text(s, x + 1.22, y + 0.38, 0.32, 0.25, "天", size=12.0, color=col_fg if i != 1 else "C6D8F4", bold=True)
    line(s, x + 1.65, y + 0.22, x + 1.65, y + 0.68, col_fg if i != 1 else "6385B9", 0.9)
    text(s, x + 1.85, y + 0.20, 1.78, 0.39, theme, size=20.3, color=col_fg if i != 1 else "FFFFFF", bold=True)
    text(s, x + 0.30, y + 0.99, pw12 - 0.6, 0.0, "", size=3)
    text(s, x + 1.85, y + 0.59, 1.78, 0.22, span, size=9.6, color=col_fg if i != 1 else "C6D8F4", bold=True, font_en=FONT_NUM, spc=0.8)
    # goal
    gy = y + 1.085
    text(s, x + 0.29, gy, 0.8, 0.22, "阶段目标", size=9.4, color=RED if i != 1 else "FF8590", bold=True, spc=0.6)
    text(s, x + 0.29, gy + 0.235, pw12 - 0.54, 0.55, goal, size=14.7, color=INK, bold=True, line_spacing=1.24)
    # actions: one-line slots with fixed rhythm
    ay = gy + 0.88
    for act in acts:
        rect(s, x + 0.31, ay + 0.09, 0.065, 0.065, fill=RED if i != 1 else "FF6574")
        text(s, x + 0.49, ay, pw12 - 0.74, 0.30, act, size=12.3, color=TEXT, line_spacing=1.20)
        ay += 0.365
    # deliverable & measure
    fy = y + 3.30
    line(s, x + 0.29, fy, x + pw12 - 0.29, fy, LINE, 0.85)
    text(s, x + 0.29, fy + 0.13, 1.65, 0.22, "关键交付物", size=9.4, color=RED, bold=True, spc=0.6)
    text(s, x + 0.29, fy + 0.36, pw12 - 0.52, 0.34, deliverable, size=11.7, color=INK, bold=True)
    text(s, x + 0.29, fy + 0.735, 1.65, 0.22, "衡量标准", size=9.4, color=RED, bold=True, spc=0.6)
    text(s, x + 0.29, fy + 0.965, pw12 - 0.48, 0.30, measure, size=10.2, color=MUTED, line_spacing=1.15)
footer(s, 12, TOTAL)
set_notes(s, "【50 秒】如果顺利转正，我给自己定了三个台阶。前 30 天先站稳：独立负责一个完整模块，清零试用期遗留的两项行动，并和主管对齐季度目标。第 31 到 60 天主动破题：把报告自动化和避坑清单推出去试点，用真实反馈迭代，争取把整理耗时压到 30 分钟以内。第 61 到 90 天带动他人：带一名新人独立完成首份验收，沉淀新人上手地图，同时和主管共创下季度 OKR。\n\n【替换指引】\n· 30/60/90 天计划必须与你所在团队的真实重点对齐，最好请主管看过。\n· 每个阶段只保留 3 个关键动作、1 个交付物、1–2 个量化标准；不要写成愿望清单。\n· 目标值要合理，过高的承诺反而让评委担心你缺乏判断。\n【可能追问】如果资源和时间不允许怎么办？→ 说明优先级和会主动与主管对齐取舍。")

# =====================================================================
# 13 · SUPPORT & COMMITMENT (dark)
# =====================================================================
s = blank(prs, INK)
header(s, "04  承诺 · 双向约定  /  SUPPORT & COMMITMENT", "把转正申请，写成一份双向承诺",
       "我坦诚说明需要什么支持，也把转正后的承诺写成可检查的行为与结果。", dark=True)
# left supports
lx13, lw13 = 0.72, 5.30
text(s, lx13, 2.075, lw13, 0.25, "希望得到的支持  /  SUPPORT I NEED", size=10.6, color=RED_BRIGHT, bold=True, spc=1.0, font_en=FONT_NUM)
supports = [
    ("01", "及时反馈", "希望每月 1 次 30 分钟复盘，直指判断力与优先级问题。"),
    ("02", "试点空间", "支持自动化扩展到 2 类新数据源，允许小范围试错。"),
    ("03", "学习资源", "Q1 完成 1 项岗位认证或课程，争取 1 次跨部门交流。"),
]
for i, (n, t, b) in enumerate(supports):
    yy = 2.43 + i * 1.29
    rect(s, lx13, yy, lw13, 1.12, fill=INK_CARD, line=INK_LINE, lw=0.9, rounded=True, radius=0.09)
    oval(s, lx13 + 0.26, yy + 0.28, 0.50, 0.50, fill=None, line=RED_BRIGHT, lw=1.3)
    text(s, lx13 + 0.26, yy + 0.28, 0.50, 0.50, n, size=13.0, color=RED_BRIGHT, bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, font_en=FONT_NUM)
    text(s, lx13 + 0.99, yy + 0.24, lw13 - 1.2, 0.33, t, size=18.0, color=WHITE, bold=True)
    text(s, lx13 + 0.99, yy + 0.635, lw13 - 1.20, 0.42, b, size=11.8, color=ON_DARK, line_spacing=1.28)
# right commitments
rx13, rw13 = 6.30, 5.40 - 0.18
rx13, rw13 = 6.33, 6.283
text(s, rx13, 2.075, rw13, 0.25, "我的承诺  /  MY COMMITMENT", size=10.6, color=RED_BRIGHT, bold=True, spc=1.0, font_en=FONT_NUM)
commits = [
    ("结果", "负责模块按期交付率 ≥ 95%；质量问题 24 小时内响应，重要风险 48 小时内升级。"),
    ("成长", "每季度完成 1 个岗位相关的能力提升目标，并做 1 次团队内分享。"),
    ("团队", "每月至少沉淀 1 份可复用模板或复盘；转正后 90 天内带教 1 名新同事。"),
]
for i, (k, b) in enumerate(commits):
    yy = 2.43 + i * 1.29
    rect(s, rx13, yy, rw13, 1.12, fill=INK_CARD, line=INK_LINE, lw=0.9, rounded=True, radius=0.09)
    rect(s, rx13, yy + 0.22, 0.075, 0.68, fill=RED_BRIGHT)
    text(s, rx13 + 0.32, yy + 0.235, 1.05, 0.64, k, size=21.5, color=RED_BRIGHT, bold=True, anchor=MSO_ANCHOR.MIDDLE)
    line(s, rx13 + 1.50, yy + 0.24, rx13 + 1.50, yy + 0.88, INK_LINE, 1.0)
    text(s, rx13 + 1.78, yy + 0.19, rw13 - 2.0, 0.76, b, size=13.6, color=WHITE, line_spacing=1.40, anchor=MSO_ANCHOR.MIDDLE)
# bottom values ribbon
ry13 = 6.335
rect(s, 0.72, ry13, 11.893, 0.37, fill="0D203A", rounded=True, radius=0.2)
text(s, 0.72, ry13, 11.893, 0.37, "把承诺变成习惯：每项任务有回音  ·  每个风险有预案  ·  每次复盘有沉淀", size=11.6, color=ON_DARK, bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, spc=0.3)
footer(s, 13, TOTAL, dark=True)
set_notes(s, "【45 秒】转正不是单方面的请求，而是一份双向承诺。我需要三方面支持：主管每月一次的及时反馈、在小范围内试点新方法的信任，以及岗位相关的学习资源。作为交换，我做出三项承诺：结果上，负责模块按期交付率 95% 以上，质量和风险及时响应；成长上，每季度完成一个能力目标并做内部分享；团队上，每月留下可复用资产，90 天内带教一名新同事。这些都不是口号，是可以按季度检查的。\n\n【替换指引】\n· 支持要合理、具体，不要提导师很难答应的条件（如升职加薪、脱产学习）。\n· 承诺要可衡量、可被检查，且与上一页的 30/60/90 天计划一致。\n· 示例指标为演示，请按岗位实际情况调整。")

# =====================================================================
# 14 · CLOSING (dark with ascending bars)
# =====================================================================
s = blank(prs, INK)
# faint grid background right
for gx in [7.8 + i * 0.58 for i in range(10)]:
    line(s, gx, 0.0, gx, 7.5, INK_LINE, 0.4, alpha=65)
for gy in [0.35 + i * 0.58 for i in range(13)]:
    line(s, 7.8, gy, SLIDE_W, gy, INK_LINE, 0.4, alpha=65)
# rising bars at right
bars = [(9.36, 3.48, "现在", "试用期", "打基础", INK_CARD_2, ON_DARK_MUTED),
        (10.56, 2.33, "转正", "独立交付", "主动破题", "203A66", WHITE),
        (11.76, 1.18, "下一程", "带动他人", "持续创造", RED, WHITE)]
for bx, by, lab, sub1, sub2, col, fg in bars:
    rect(s, bx, by, 0.94, 6.30 - by, fill=col, line=INK_LINE if col != RED else "D34B5B", lw=0.9, rounded=True, radius=0.06)
    text(s, bx + 0.05, by + 0.235, 0.84, 0.30, lab, size=11.6 if len(lab) < 3 else 10.7, color=fg, bold=True, align=PP_ALIGN.CENTER, spc=0.25)
    text(s, bx + 0.045, by + 0.63, 0.85, 0.25, sub1, size=8.7, color=fg, align=PP_ALIGN.CENTER, bold=True)
    text(s, bx + 0.045, by + 0.89, 0.85, 0.25, sub2, size=8.7, color=fg, align=PP_ALIGN.CENTER, bold=True)
# upward connecting line and arrowhead
from pptx.enum.shapes import MSO_SHAPE
for bx, by, *_ in bars:
    oval(s, bx + 0.43, by - 0.45, 0.14, 0.14, fill=RED_BRIGHT, line=INK, lw=1.5)
line(s, 9.20, 3.24, 12.56, 0.79, RED_BRIGHT, 1.75)
arrow = s.shapes.add_shape(MSO_SHAPE.ISOSCELES_TRIANGLE, Inches(12.44), Inches(0.635), Inches(0.25), Inches(0.30))
arrow.rotation = 55
arrow.fill.solid(); arrow.fill.fore_color.rgb = rgb(RED_BRIGHT); arrow.line.fill.background()
try:
    arrow.shadow.inherit = False
except Exception:
    pass
text(s, 8.06, 6.50, 5.05, 0.25, "GROWTH ROADMAP  /  以正式员工标准要求自己", size=8.8, color=ON_DARK_MUTED, bold=True, spc=1.0, font_en=FONT_NUM)
# kicker + headline
rect(s, 0.86, 0.70, 0.34, 0.055, fill=RED_BRIGHT)
text(s, 1.35, 0.58, 7.4, 0.30, "THANK YOU  /  恳请各位评委批评指正", size=12.0, color=ON_DARK, bold=True, spc=1.35, font_en=FONT_NUM)
text(s, 0.79, 1.74, 8.25, 2.42, "转正，是新的起点。\n向新而行，行稳致远。", size=50.5, color=WHITE, bold=True, line_spacing=1.42, spc=1.0)
rect(s, 0.86, 4.49, 0.62, 0.065, fill=RED_BRIGHT)
text(s, 0.86, 4.84, 7.17, 0.88,
     "感谢试用期里每一位给予我信任、反馈与帮助的同事。\n无论结果如何，我都会以正式员工的标准要求自己，把下一件事做好。",
     size=15.4, color=ON_DARK, line_spacing=1.62)
line(s, 0.86, 6.05, 7.25, 6.05, INK_LINE, 0.9)
text(s, 0.86, 6.24, 7.1, 0.32, "汇报人：【你的姓名】  ·  【部门 · 岗位】", size=16.0, color=WHITE, bold=True)
text(s, 0.86, 6.67, 7.1, 0.27, "【YYYY.MM.DD】  ·  试用期转正答辩", size=12.0, color=ON_DARK_MUTED)
text(s, 0.86, 7.145, 11.4, 0.21, "原创非官方模板 · 与海康威视及其关联公司无任何关联、未获其授权或背书 · 不含官方 Logo", size=8.6, color=ON_DARK_MUTED)
set_notes(s, "【收尾 30–45 秒】最后我想说，转正对我而言不是终点，而是以正式员工的标准要求自己的开始。感谢各位评委和同事在试用期给我的信任、反馈和帮助。我郑重申请按期转正，也请各位评委批评指正。谢谢！\n\n【答辩小贴士】\n· 说完「谢谢」后停顿，保持眼神看向评委，等待提问；不要马上低头或收拾东西。\n· 进入问答时，记下问题关键词；可以短暂思考，不必抢答。\n· 被问到没准备的数据，诚实说明「这个数字我现在不能准确确认，会后核对台账回复」，不要编造。")

# =====================================================================
# 15 · APPENDIX · Q&A PREP
# =====================================================================
s = blank(prs, WHITE)
header(s, "APPENDIX  /  答辩准备", "附录：六个高频追问 · 备答卡片",
       "评委通常在验证三件事：成果是否真实、个人贡献是否清晰、是否有持续成长的潜力。每道题先给结论，再给一个证据。")
qs = [
    ("Q1", "你最大的贡献是什么？", "用 1 个最能代表你的案例：你的关键动作 + 可验证结果。", "P.06"),
    ("Q2", "遇到的最大困难是什么？", "讲清真正的卡点、你的判断取舍与动作，别只讲「加班」。", "P.06–07"),
    ("Q3", "你最大的不足是什么？", "真实短板 + 正在做的改进行动 + 目前验证到的变化。", "P.09"),
    ("Q4", "哪些是团队的功劳，哪些是你的？", "主动划清角色边界：我负责哪一段、主导了哪个决策。", "P.06"),
    ("Q5", "转正后有什么规划？", "30 / 60 / 90 天目标与可交付物，贴合团队当前重点。", "P.12"),
    ("Q6", "为什么要给你转正，而不是别人？", "不贬低他人，回到岗位标准对照结果，并说明独特价值。", "P.03–04"),
]
qw15 = (11.893 - 0.24) / 2
for i, (q, question, tip, ref) in enumerate(qs):
    col, row = i % 2, i // 2
    x = 0.72 + col * (qw15 + 0.24)
    y = 2.06 + row * 1.46
    rect(s, x, y, qw15, 1.29, fill=WHITE, line=LINE, lw=0.9, rounded=True, radius=0.08)
    rect(s, x + 0.24, y + 0.20, 0.52, 0.33, fill=RED_PALE, rounded=True, radius=0.22)
    text(s, x + 0.24, y + 0.20, 0.52, 0.33, q, size=10.8, color=RED, bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, font_en=FONT_NUM)
    text(s, x + 0.91, y + 0.165, qw15 - 1.9, 0.37, question, size=16.7, color=INK, bold=True)
    text(s, x + qw15 - 1.02, y + 0.255, 0.78, 0.24, ref, size=9.8, color=RED, bold=True, align=PP_ALIGN.RIGHT, font_en=FONT_NUM)
    text(s, x + 0.28, y + 0.675, qw15 - 0.56, 0.47, tip, size=12.4, color=MUTED, line_spacing=1.33)
# bottom tips bar
rect(s, 0.72, 6.535, 11.893, 0.37, fill=INK, rounded=True, radius=0.22)
rect(s, 0.98, 6.675, 0.34, 0.09, fill=RED_BRIGHT, rounded=True, radius=0.5)
text(s, 1.48, 6.535, 10.9, 0.37, "遇到不会的问题：先确认问题  →  说明已知与边界  →  给出下一步验证方式。忌：编造数据、贬低他人、过度承诺。",
     size=10.9, color=WHITE, bold=True, anchor=MSO_ANCHOR.MIDDLE)
footer(s, 15, TOTAL, left_note="PROBATION REVIEW  ·  原创非官方模板  ·  APPENDIX  /  答辩准备")
set_notes(s, "【附录页用法】这一页不是答辩时必须讲的正文，而是你准备问答时的自检清单。建议正式答辩前，找一位同事或朋友按这六个问题逐条模拟追问，每个回答控制在 90 秒以内，并尽量指向正文的具体页码和证据。\n\n【通用答题结构】\n1. 先复述或确认问题：您关心的是……对吗？\n2. 先给结论：一句话回答。\n3. 再给证据：一个具体例子 + 数据/反馈。\n4. 如需要，补充反思或下一步。\n【遇到不会答】承认不知道不丢分，编造数据很致命。可说：「这一项我目前没有精确数据，不能贸然回答。我的理解是……，会后我会核对并补充准确口径。」\n【情绪管理】被质疑时不要防御或反驳评委，先接住问题中的合理部分，再说明事实与你的行动。")

# ---- Document metadata ----
cp = prs.core_properties
cp.title = "向新而行｜试用期转正答辩 · 原创非官方模板"
cp.subject = "试用期转正答辩演示模板（含示例内容与备答讲稿）"
cp.author = "2394678459-code"
cp.last_modified_by = "2394678459-code"
cp.keywords = "试用期,转正答辩,工作汇报,原创模板,非官方"
cp.comments = "Original, unofficial template. Not affiliated with, authorized by, or endorsed by Hikvision or any affiliate. All data, stories and quotes are illustrative placeholders. MIT licensed."
cp.category = "Career / Presentation Template"

prs.save(str(OUT))
print("saved", OUT, "slides:", len(prs.slides))
