"""Create an editable 16:9 presentation. Requires: pip install python-pptx."""

import math
from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt


BASE = Path(__file__).resolve().parent
OUT = BASE / "loi-ich-cua-viec-tam-nang.pptx"
prs = Presentation()
prs.slide_width = Inches(13.333333)
prs.slide_height = Inches(7.5)

C = {
    "bg": "F7F3E9", "ink": "253E34", "muted": "59675D",
    "green": "355A47", "light": "E5EDDF", "gold": "EAB650",
    "white": "FFFEFA", "rust": "A6533D", "rose": "F3E2D9",
    "line": "D8DDCE", "blue": "DCE8E9", "pale": "F8E9C7",
}
FONT = "Arial"


def color(key):
    return RGBColor.from_string(C.get(key, key))


def shape(slide, x, y, w, h, fill, kind=MSO_SHAPE.RECTANGLE, line=None):
    obj = slide.shapes.add_shape(kind, Inches(x), Inches(y), Inches(w), Inches(h))
    obj.fill.solid()
    obj.fill.fore_color.rgb = color(fill)
    obj.line.fill.background()
    if line:
        obj.line.color.rgb = color(line)
    if kind == MSO_SHAPE.ROUNDED_RECTANGLE:
        obj.adjustments[0] = 0.12
    return obj


def text(slide, x, y, w, h, value, size=22, fill="ink", bold=False,
         align=PP_ALIGN.LEFT, valign=MSO_ANCHOR.TOP):
    obj = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    frame = obj.text_frame
    frame.clear()
    frame.word_wrap = True
    frame.margin_left = frame.margin_right = Inches(0.015)
    frame.margin_top = frame.margin_bottom = Inches(0.015)
    frame.vertical_anchor = valign
    for i, line in enumerate(value.split("\n")):
        p = frame.paragraphs[0] if i == 0 else frame.add_paragraph()
        p.text = line
        p.alignment = align
        p.font.name = FONT
        p.font.size = Pt(size)
        p.font.bold = bold
        p.font.color.rgb = color(fill)
        p.space_after = Pt(6)
        p.line_spacing = 1.12
    return obj


def base(section, title, subtitle=None, source=None):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = color("bg")
    shape(slide, 0.55, 0.5, 0.13, 0.22, "gold")
    text(slide, 0.82, 0.47, 11.7, 0.3, section.upper(), 12, "green", True)
    text(slide, 0.65, 1.02, 12.0, 0.92, title, 32, bold=True)
    if subtitle:
        text(slide, 0.67, 1.96, 11.9, 0.6, subtitle, 17, "muted")
    shape(slide, 0.65, 6.93, 12.0, 0.012, "line")
    text(slide, 0.67, 7.04, 10.9, 0.26, source or "TẮM NẮNG VÀ SỨC KHỎE CON NGƯỜI", 10, "muted")
    text(slide, 11.85, 7.0, 0.75, 0.32, f"{len(prs.slides):02d}", 13, "green", True, PP_ALIGN.RIGHT)
    return slide


def notes(slide, value):
    slide.notes_slide.notes_text_frame.text = value


def card(slide, x, y, w, h, tag, title, body, fill="white", size=20):
    shape(slide, x, y, w, h, fill, MSO_SHAPE.ROUNDED_RECTANGLE)
    text(slide, x + 0.24, y + 0.22, w - 0.48, 0.32, tag, 12, "green", True)
    text(slide, x + 0.24, y + 0.77, w - 0.48, 0.9, title, 25, bold=True)
    text(slide, x + 0.24, y + 1.83, w - 0.48, h - 1.98, body, size, "muted")


def band(slide, value, y=6.12, fill="green", ink="white", size=18):
    shape(slide, 0.67, y, 11.98, 0.61, fill, MSO_SHAPE.ROUNDED_RECTANGLE)
    text(slide, 0.92, y + 0.12, 11.48, 0.38, value, size, ink, True)


def sun(slide, cx, cy, radius, fill="gold"):
    shape(slide, cx - radius, cy - radius, radius * 2, radius * 2, fill, MSO_SHAPE.OVAL)
    for i in range(12):
        a = i * math.tau / 12
        r = radius * 1.45
        ray = shape(slide, cx + r * math.cos(a) - 0.04,
                    cy + r * math.sin(a) - radius * 0.18,
                    0.08, radius * 0.36, fill)
        ray.rotation = math.degrees(a) + 90


# 01 — User-specified title, without an extra subtitle in the title text.
s = prs.slides.add_slide(prs.slide_layouts[6])
s.background.fill.solid()
s.background.fill.fore_color.rgb = color("bg")
shape(s, 9.0, 0, 4.34, 7.5, "green")
shape(s, 9.0, 5.52, 4.34, 1.98, "light")
sun(s, 10.95, 2.66, 0.83)
shape(s, 9.5, 5.05, 2.9, 0.38, "gold", MSO_SHAPE.ROUNDED_RECTANGLE)
shape(s, 9.85, 4.44, 2.2, 0.38, "pale", MSO_SHAPE.ROUNDED_RECTANGLE)
text(s, 0.78, 0.65, 7.8, 0.4, "SỨC KHỎE CON NGƯỜI • ÁNH SÁNG MẶT TRỜI", 13, "green", True)
text(s, 0.75, 2.02, 7.8, 2.5, "Lợi ích của\nviệc tắm nắng", 50, bold=True)
text(s, 0.8, 5.08, 7.5, 0.95, "Cơ chế tác động · Lợi ích và tác hại\nTiếp xúc ánh nắng hợp lý", 23, "muted")
text(s, 0.8, 6.76, 7.5, 0.3, "BÀI THUYẾT TRÌNH NHÓM", 12, "green", True)
notes(s, "Thời lượng mở bài, gồm slide 1–3: 2 phút. Giới thiệu chủ đề Lợi ích của việc tắm nắng; bài trình bày xem xét cả cơ chế, lợi ích và điều kiện tiếp xúc hợp lý.")

# 02 — Team, preserving all names and roles exactly.
s = base("Nhóm thực hiện", "Thành viên nhóm")
shape(s, 0.67, 2.16, 4.45, 4.48, "green", MSO_SHAPE.ROUNDED_RECTANGLE)
text(s, 1.0, 2.55, 3.8, 0.35, "NHÓM TRƯỞNG", 13, "pale", True)
text(s, 1.0, 3.08, 3.8, 0.73, "Phạm Vũ Lê An", 28, "white", True)
shape(s, 1.0, 4.08, 3.75, 0.015, "light")
text(s, 1.0, 4.48, 3.8, 0.35, "THƯ KÍ", 13, "pale", True)
text(s, 1.0, 5.02, 3.8, 1.0, "Nguyễn Mai\nPhương Linh", 27, "white", True)
text(s, 5.55, 2.38, 6.7, 0.4, "THÀNH VIÊN", 14, "green", True)
members = ["Nguyễn Bảo Quốc", "Đoàn Lệ Quyên", "Nguyễn Hải Yến",
           "Trần Thị Thùy Linh", "Nguyễn Khánh Huyền", "Trần Thanh Hưng", "Nguyễn Việt Dũng"]
for i, name in enumerate(members):
    y = 2.99 + i * 0.47
    shape(s, 5.57, y + 0.13, 0.075, 0.075, "gold", MSO_SHAPE.OVAL)
    text(s, 5.86, y, 6.45, 0.4, name, 22)
notes(s, "Nhóm gồm 9 thành viên. Nhóm trưởng: Phạm Vũ Lê An. Thư kí: Nguyễn Mai Phương Linh. Thành viên: " + ", ".join(members))

# 03
s = base("I · Tổng quan", "Ánh nắng tác động theo nhiều cách",
         "Tắm nắng là chủ động để cơ thể tiếp xúc với ánh nắng mặt trời.")
card(s, 0.67, 2.78, 3.83, 3.11, "01 / QUA MẮT", "Ánh sáng\nnhìn thấy", "Nhịp sinh học\nSự tỉnh táo", "light", 21)
card(s, 4.75, 2.78, 3.83, 3.11, "02 / QUA DA", "Tia cực tím\n(UV)", "Tổng hợp vitamin D\nTác động lên da", "pale", 21)
card(s, 8.83, 2.78, 3.83, 3.11, "03 / TRAO ĐỔI NHIỆT", "Năng lượng\nvà nhiệt", "Điều hòa thân nhiệt\nĐáp ứng với nóng", "rose", 21)
band(s, "Bạn nghĩ đến điều gì trước tiên: vitamin D, giấc ngủ hay làn da?")
notes(s, "Câu hỏi tương tác ngắn. Tiếp xúc ánh sáng ban ngày cũng diễn ra khi sinh hoạt hoặc ở trong bóng râm; không nhất thiết phải phơi da trực tiếp.")

# 04
s = base("II · Cơ chế", "Ánh sáng mặt trời gồm những gì?",
         "Các thành phần khác nhau tạo ra những đáp ứng sinh học khác nhau.",
         "Nguồn: WHO — Ultraviolet radiation")
labels = [
    ("UVC", "Bị khí quyển\nhấp thụ", "blue", 2.12),
    ("UVB", "Một phần\nđến mặt đất", "pale", 2.12),
    ("UVA", "Đến mặt đất;\ntác động lên da", "rose", 2.12),
    ("Ánh sáng\nnhìn thấy", "Thị giác và\nnhịp sinh học", "light", 2.65),
    ("Hồng ngoại", "Góp phần vào\ntrao đổi nhiệt", "pale", 2.20),
]
x = 0.67
for label, desc, fill, width in labels:
    shape(s, x, 2.86, width, 1.38, fill, MSO_SHAPE.ROUNDED_RECTANGLE)
    text(s, x + 0.12, 3.02, width - 0.24, 1.0, label, 23, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    text(s, x + 0.08, 4.58, width - 0.16, 0.95, desc, 20, align=PP_ALIGN.CENTER)
    x += width + 0.18
band(s, "Phổ minh họa theo nhóm bức xạ; chiều rộng không biểu thị tỷ lệ năng lượng.", size=16)
notes(s, "Khoảng 1 phút. UVC ở đây là UVC từ Mặt Trời; nguồn UVC nhân tạo là tình huống khác. Phần lớn UVB bị khí quyển hấp thụ. Sơ đồ không theo tỷ lệ.")

# 05
s = base("II · Cơ chế qua da", "Từ UVB đến vitamin D",
         "Da tổng hợp vitamin D; gan và chủ yếu thận tiếp tục chuyển hóa.",
         "Nguồn: AAD — Vitamin D; Endocrine Society — Vitamin D, 2024")
stages = [
    ("DA", "UVB + chuyển đổi nhiệt", "7-dehydrocholesterol\n→ tiền vitamin D3\n→ vitamin D3", "pale"),
    ("GAN", "Chuyển hóa", "Vitamin D3\n→ 25(OH)D", "light"),
    ("CHỦ YẾU THẬN", "Dạng có hoạt tính", "25(OH)D\n→ 1,25(OH)₂D", "blue"),
]
for i, (tag, title, desc, fill) in enumerate(stages):
    x = 0.67 + i * 4.12
    shape(s, x, 2.83, 3.74, 2.92, fill, MSO_SHAPE.ROUNDED_RECTANGLE)
    text(s, x + 0.22, 3.07, 3.3, 0.33, tag, 14, "green", True)
    text(s, x + 0.22, 3.64, 3.3, 0.45, title, 18, bold=True)
    text(s, x + 0.22, 4.25, 3.3, 1.32, desc, 22)
    if i < 2:
        text(s, x + 3.75, 3.85, 0.35, 0.55, "→", 24, "green", True)
band(s, "Vitamin D hỗ trợ hấp thu canxi, phosphat và quá trình khoáng hóa xương.", size=17)
notes(s, "Khoảng 1 phút 15 giây. Vai trò sinh lý đối với xương đã được xác lập. Vitamin D cũng có từ thực phẩm hoặc chế phẩm bổ sung. Hiệu quả của việc bổ sung để phòng các bệnh cụ thể là câu hỏi khác.")

# 06
s = base("II · Cơ chế qua mắt", "Ánh sáng giúp cơ thể nhận biết ngày – đêm",
         "Tín hiệu qua mắt góp phần đồng bộ đồng hồ sinh học.",
         "Nguồn: NIGMS — Circadian Rhythms")
for i, (title, body) in enumerate([
    ("Võng mạc", "Tế bào hạch\nchứa melanopsin"),
    ("Đồng hồ trung tâm", "Nhân trên chéo\n(SCN)"),
    ("Nhịp sinh học", "Tỉnh táo, thức–ngủ\nvà melatonin"),
]):
    x = 0.67 + i * 4.12
    shape(s, x, 2.9, 3.73, 2.43, "light" if i != 1 else "pale", MSO_SHAPE.ROUNDED_RECTANGLE)
    text(s, x + 0.22, 3.18, 3.3, 0.55, title, 23, bold=True)
    text(s, x + 0.22, 4.02, 3.3, 1.03, body, 21, "muted")
    if i < 2:
        text(s, x + 3.74, 3.75, 0.36, 0.55, "→", 24, "green", True)
text(s, 0.86, 5.66, 11.6, 0.4, "Đáp ứng thay đổi theo thời điểm, cường độ và thời lượng ánh sáng.", 20, "muted")
band(s, "Cơ chế này sử dụng ánh sáng nhìn thấy, không cần tia UV.", size=19)
notes(s, "Khoảng 1 phút. Ánh sáng góp phần đồng bộ đồng hồ sinh học, không phải là thuốc ngủ có tác dụng giống nhau cho mọi người. Ánh sáng buổi tối và ban đêm có thể làm thay đổi thời điểm ngủ. Không nhìn trực tiếp Mặt Trời.")

# 07
s = base("II · Cơ chế nhiệt", "Cơ thể cân bằng nhiệt như thế nào?",
         "Hấp thu năng lượng và khả năng tản nhiệt cùng quyết định đáp ứng.")
card(s, 0.67, 2.75, 5.87, 2.95, "NHIỆT NHẬN VÀO", "Môi trường + hoạt động", "Bức xạ mặt trời, nhiệt độ không khí,\nđộ ẩm và mức gắng sức.", "pale", 21)
card(s, 6.79, 2.75, 5.87, 2.95, "NHIỆT TẢN RA", "Đáp ứng điều hòa", "Giãn mạch da và tiết mồ hôi;\nhiệu quả phụ thuộc môi trường.", "blue", 21)
band(s, "Bệnh do nóng và tổn thương do UV là hai cơ chế khác nhau.", size=19)
notes(s, "Khoảng 45 giây. Hồng ngoại góp phần trao đổi nhiệt, nhưng không giải thích toàn bộ gánh nặng nhiệt. Quần áo, độ ẩm, mức vận động, tuổi và tình trạng cơ thể đều ảnh hưởng.")

# 08
s = base("III · Lợi ích", "Những lợi ích đối với sức khỏe",
         "Mỗi lợi ích gắn với một cơ chế và điều kiện tiếp xúc cụ thể.")
card(s, 0.67, 2.78, 3.83, 3.1, "VITAMIN D", "Xương và\nkhoáng chất", "Hấp thu canxi, phosphat;\nduy trì khoáng hóa xương.", "pale", 20)
card(s, 4.75, 2.78, 3.83, 3.1, "ÁNH SÁNG BAN NGÀY", "Nhịp thức–ngủ\nvà tỉnh táo", "Hỗ trợ đồng bộ nhịp\nsinh học theo ngày–đêm.", "light", 20)
card(s, 8.83, 2.78, 3.83, 3.1, "SINH HOẠT NGOÀI TRỜI", "Trải nghiệm\nvà tâm trạng", "Gắn với ánh sáng,\nvận động và môi trường.", "blue", 20)
band(s, "Thiếu vitamin D có thể gây còi xương ở trẻ em, nhuyễn xương ở người lớn.", size=17)
notes(s, "Phần III: 5 phút cho slide 8–10. Slide này khoảng 2 phút. Vai trò vitamin D đối với khoáng hóa xương là cơ sở sinh lý; không đồng nghĩa chủ động phơi nắng đã được chứng minh phòng mọi bệnh. Lợi ích giấc ngủ phụ thuộc lịch tiếp xúc. Tâm trạng khi ra ngoài còn liên quan hoạt động thể lực, giao tiếp và môi trường; không quy mọi hiệu ứng cho riêng tia nắng.")

# 09
s = base("III · Ánh sáng trong y học", "Quang trị liệu: ánh sáng được kiểm soát",
         "Bước sóng, liều chiếu và chỉ định được lựa chọn theo bệnh.",
         "Nguồn: NICE — Jaundice; NIMH — Seasonal Affective Disorder")
rows = [
    ("UVB", "Một số bệnh da", "Điều trị theo chỉ định chuyên khoa."),
    ("Ánh sáng nhìn thấy", "Một số rối loạn khí sắc", "Thời điểm và cường độ có ý nghĩa."),
    ("Ánh sáng xanh", "Vàng da sơ sinh", "Thiết bị chuyên dụng; theo dõi bilirubin."),
]
for i, (a, b, c) in enumerate(rows):
    y = 2.8 + i * 0.96
    shape(s, 0.67, y, 11.98, 0.79, "white", MSO_SHAPE.ROUNDED_RECTANGLE)
    text(s, 0.9, y + 0.15, 3.2, 0.43, a, 21, "green", True)
    text(s, 4.05, y + 0.15, 3.7, 0.43, b, 21)
    text(s, 7.65, y + 0.11, 4.75, 0.6, c, 17, "muted")
band(s, "Quang trị liệu khác với tắm nắng; nắng không thay thế điều trị vàng da sơ sinh.", size=16)
notes(s, "Khoảng 45 giây. Đây là ứng dụng ánh sáng trong y học, không phải bằng chứng để tự điều trị bằng nắng. UVB dải hẹp được sử dụng trong một số bệnh da. Ánh sáng xanh trong vàng da không phải đèn UV.")

# 10
s = base("III · Tác hại", "Khi mức tiếp xúc vượt khả năng bảo vệ",
         "Tổn thương phụ thuộc kiểu phơi nhiễm và đặc điểm mỗi người.",
         "Nguồn: WHO — Ultraviolet radiation; IARC")
panels = [
    (0.67, 2.75, "DA", "Bỏng nắng, tăng sắc tố;\nlão hóa và tổn thương DNA.", "rose"),
    (6.79, 2.75, "MẮT", "Viêm giác mạc do UV;\ntăng nguy cơ đục thủy tinh thể.", "blue"),
    (0.67, 4.35, "UNG THƯ DA", "UV là tác nhân gây ung thư nhóm 1\n(theo phân loại của IARC).", "pale"),
    (6.79, 4.35, "TOÀN THÂN", "Mất nước, kiệt sức vì nóng,\nsốc nhiệt khi quá tải nhiệt.", "light"),
]
for x, y, title, body, fill in panels:
    shape(s, x, y, 5.87, 1.39, fill, MSO_SHAPE.ROUNDED_RECTANGLE)
    text(s, x + 0.22, y + 0.14, 5.43, 0.29, title, 13, "green", True)
    text(s, x + 0.22, y + 0.53, 5.43, 0.8, body, 21)
band(s, "Da chưa cháy nắng vẫn có thể đã chịu tổn thương do tia UV.", size=19)
notes(s, "Khoảng 2 phút 15 giây. IARC nhóm 1 thể hiện độ chắc chắn của bằng chứng gây ung thư, không có nghĩa mọi liều UV gây nguy cơ giống nhau. Các ung thư da chính gồm biểu mô tế bào đáy, tế bào vảy và u hắc tố. Bệnh do nóng là cơ chế khác với UV.")

# 11
s = base("IV · Tiếp xúc hợp lý", "Chỉ số UV giúp lựa chọn cách bảo vệ",
         "Cùng một thời gian ngoài trời có thể tạo ra mức phơi nhiễm rất khác nhau.",
         "Nguồn: WHO — Ultraviolet radiation; Global Solar UV Index")
levels = [
    ("1–2", "Thấp", "light"), ("3–5", "Trung bình", "pale"),
    ("6–7", "Cao", "gold"), ("8–10", "Rất cao", "rose"),
    ("11+", "Cực cao", "blue"),
]
for i, (value, label, fill) in enumerate(levels):
    x = 0.67 + i * 2.44
    shape(s, x, 2.8, 2.22, 1.45, fill, MSO_SHAPE.ROUNDED_RECTANGLE)
    text(s, x + 0.1, 2.96, 2.02, 0.65, value, 31, bold=True, align=PP_ALIGN.CENTER)
    text(s, x + 0.1, 3.68, 2.02, 0.38, label, 18, align=PP_ALIGN.CENTER)
text(s, 0.82, 4.63, 11.7, 0.65, "UVI ≥ 3: WHO khuyến nghị áp dụng biện pháp chống nắng.", 25, bold=True)
text(s, 0.82, 5.39, 11.6, 0.4, "Thời điểm · Mùa · Địa điểm · Độ cao · Mây · Bề mặt phản xạ", 20, "muted")
band(s, "UVI thấp không đồng nghĩa nguy cơ bằng không.", size=19)
notes(s, "Phần IV: 5 phút cho slide 11–14. Slide này khoảng 1 phút 15 giây. Bảng dùng màu thiết kế minh họa, không phải bảng màu cảnh báo UVI chuẩn. Không suy từ trời mát hay nhiều mây sang UV thấp. Độ nhạy da, tuổi, quần áo, thời gian và thuốc cũng ảnh hưởng. Không có thời lượng phơi nắng áp dụng cho tất cả.")

# 12
s = base("IV · Thực hành hằng ngày", "Ngoài trời, chủ động và có bảo vệ",
         "Tận dụng ánh sáng ban ngày trong sinh hoạt và vận động.")
steps = [
    ("01", "Chọn nơi & thời điểm", "Bóng râm; điều chỉnh hoạt động theo UVI và điều kiện nhiệt."),
    ("02", "Che phủ da & bảo vệ mắt", "Quần áo, mũ rộng vành, kính chống UVA/UVB."),
    ("03", "Kem chống nắng", "Phổ rộng SPF ≥ 30; đủ lượng; thoa lại theo hướng dẫn."),
    ("04", "Giữ cân bằng nhiệt", "Uống đủ nước, nghỉ nơi mát; giảm gắng sức khi quá nóng."),
]
for i, (num, title, body) in enumerate(steps):
    y = 2.64 + i * 0.81
    shape(s, 0.75, y, 0.54, 0.54, "green", MSO_SHAPE.OVAL)
    text(s, 0.79, y + 0.095, 0.46, 0.31, num, 13, "white", True, PP_ALIGN.CENTER)
    text(s, 1.55, y - 0.01, 4.4, 0.43, title, 21, bold=True)
    text(s, 6.12, y, 6.2, 0.64, body, 19, "muted")
band(s, "Bảo vệ mắt khi ra ngoài; không nhìn trực tiếp Mặt Trời.", size=19)
notes(s, "Khoảng 1 phút 15 giây. Kem thoa vùng da hở, kháng nước khi cần. Thoa lại khoảng hai giờ khi ở ngoài trời và sớm hơn sau bơi hoặc đổ mồ hôi theo hướng dẫn. Kem không thay thế quần áo, bóng râm hay là lý do kéo dài phơi nắng.")

# 13
s = base("IV · Cá nhân hóa", "Vitamin D và nhu cầu bảo vệ của mỗi người",
         "Tuổi, bệnh lý, thuốc và sinh hoạt quyết định lựa chọn phù hợp.",
         "Nguồn: Endocrine Society 2024; Sun-D 2025; FDA")
card(s, 0.67, 2.75, 5.87, 2.95, "BẢO ĐẢM VITAMIN D", "Dinh dưỡng & bổ sung", "Theo nhu cầu và tình trạng sức khỏe;\nđiều trị thiếu hụt cần đánh giá riêng.", "pale", 21)
card(s, 6.79, 2.75, 5.87, 2.95, "NHÓM CẦN LƯU Ý", "Da nhạy cảm & thuốc", "Trẻ nhỏ, tiền sử ung thư da;\nthuốc như doxycycline, amiodarone.", "light", 21)
band(s, "Trẻ dưới 6 tháng: tránh nắng trực tiếp; hỏi nhân viên y tế về nhu cầu riêng.", size=17)
notes(s, "Khoảng 1 phút 15 giây. Không khuyến nghị xét nghiệm đại trà hay bổ sung liều cao thường quy cho mọi người khỏe mạnh. Một số nhóm có khuyến nghị riêng. Người rất ít ra ngoài, cao tuổi hoặc có bệnh lý có thể cần đánh giá. Kem chống nắng có thể làm giảm tổng hợp vitamin D; tác động phụ thuộc cách dùng và hoàn cảnh. Sun-D 2025 cho thấy khác biệt 25(OH)D giữa dùng SPF50+ thường quy và tùy ý, không phải lý do bỏ chống nắng. Không tự ngừng thuốc nhạy cảm ánh sáng.")

# 14
s = base("IV · Tình huống thường gặp", "Ba điều thường được hiểu khác nhau")
items = [
    ("Nắng buổi sáng", "UV thường thấp hơn giữa trưa;\nmức thực tế thay đổi theo nơi và mùa."),
    ("Nắng qua kính", "Kính thường chặn phần lớn UVB,\nnhưng truyền ánh sáng và một phần UVA."),
    ("Trời mát, nhiều mây", "Nhiệt độ và độ sáng không phản ánh\nđầy đủ cường độ tia UV."),
]
for i, (title, body) in enumerate(items):
    y = 2.52 + i * 1.19
    shape(s, 0.67, y, 11.98, 0.99, ["pale", "light", "blue"][i], MSO_SHAPE.ROUNDED_RECTANGLE)
    text(s, 0.94, y + 0.22, 3.6, 0.55, title, 24, bold=True)
    text(s, 4.78, y + 0.13, 7.55, 0.78, body, 22)
notes(s, "Khoảng 1 phút 15 giây. Ánh sáng qua kính vẫn có giá trị thị giác và nhịp sinh học nhưng không phải cách đáng tin cậy để tổng hợp vitamin D. Loại kính có thể thay đổi mức truyền UVA.")

# 15
s = base("V · Kết luận", "Ba thực hành để hưởng lợi từ ánh sáng")
for i, (title, body) in enumerate([
    ("Duy trì ánh sáng ban ngày", "Trong sinh hoạt, học tập và vận động."),
    ("Điều chỉnh theo môi trường", "Theo dõi UVI, điều kiện nhiệt; bảo vệ da và mắt."),
    ("Bảo đảm vitamin D", "Dinh dưỡng hoặc bổ sung phù hợp với nhu cầu."),
]):
    y = 2.52 + i * 0.95
    shape(s, 0.73, y, 0.56, 0.56, "gold", MSO_SHAPE.OVAL)
    text(s, 0.78, y + 0.08, 0.46, 0.35, str(i + 1), 18, bold=True, align=PP_ALIGN.CENTER)
    text(s, 1.59, y - 0.03, 4.85, 0.53, title, 24, bold=True)
    text(s, 6.62, y + 0.01, 5.8, 0.7, body, 20, "muted")
band(s, "Hiểu đúng ánh nắng để tận dụng lợi ích và chủ động bảo vệ sức khỏe.", size=18)
notes(s, "1 phút. Tổng kết trung tính: ánh nắng có vai trò sinh lý; lợi ích và tác hại phụ thuộc loại bức xạ, mức phơi nhiễm và đặc điểm mỗi người.")

# 16
s = base("VI · Trao đổi", "Cảm ơn thầy cô và các bạn")
text(s, 0.76, 2.72, 8.6, 1.1, "Câu hỏi & thảo luận", 42, bold=True)
text(s, 0.79, 4.2, 8.4, 1.12, "Ánh nắng · Sinh hoạt ngoài trời\nBảo vệ cơ thể · Vitamin D", 25, "muted")
sun(s, 10.55, 4.13, 0.77)
text(s, 0.8, 6.22, 10.4, 0.4, "03 PHÚT TRAO ĐỔI", 14, "green", True)
notes(s, "3 phút. Trả lời các câu hỏi dựa trên phạm vi giáo dục sức khỏe. Các quyết định điều trị hoặc liều vitamin D cá nhân cần được đánh giá bởi nhân viên y tế.")

# 17–18 — Clickable sources, not part of the 17-minute presentation.
references = [
    [
        ("WHO", "Ultraviolet radiation", "https://www.who.int/news-room/fact-sheets/detail/ultraviolet-radiation"),
        ("AAD", "Vitamin D", "https://www.aad.org/media/stats-vitamin-d"),
        ("AAD", "Sunscreen FAQs", "https://www.aad.org/media/stats-sunscreen"),
        ("NIGMS", "Circadian Rhythms", "https://www.nigms.nih.gov/education/fact-sheets/Pages/circadian-rhythms"),
        ("Endocrine Society", "Vitamin D for the Prevention of Disease (2024)", "https://www.endocrine.org/clinical-practice-guidelines/vitamin-d-for-prevention-of-disease"),
    ],
    [
        ("Tran và cộng sự", "Sun-D Trial · British Journal of Dermatology (2025)", "https://doi.org/10.1093/bjd/ljaf310"),
        ("FDA", "The Sun and Your Medicine", "https://www.fda.gov/drugs/understanding-over-counter-medicines/sun-and-your-medicine"),
        ("NICE", "Jaundice in newborn babies · Treating jaundice", "https://www.nice.org.uk/guidance/cg98/ifp/chapter/treating-jaundice"),
        ("NIMH", "Seasonal Affective Disorder", "https://www.nimh.nih.gov/health/publications/seasonal-affective-disorder"),
        ("IARC", "List of Classifications", "https://monographs.iarc.who.int/list-of-classifications/"),
    ],
]
for j, refs in enumerate(references):
    s = base("Tài liệu tham khảo", f"Nguồn đối chiếu · {j + 1}/2",
             "Bấm vào tên tài liệu để mở nguồn.")
    for i, (org, title, url) in enumerate(refs):
        y = 2.64 + i * 0.75
        text(s, 0.8, y, 2.92, 0.51, org, 18, "green", True)
        box = text(s, 3.88, y, 8.52, 0.65, title, 19)
        for paragraph in box.text_frame.paragraphs:
            for run in paragraph.runs:
                run.hyperlink.address = url
    notes(s, "Tài liệu tham khảo, tra cứu khi cần; không tính vào thời lượng thuyết trình chính.")

prs.core_properties.title = "Lợi ích của việc tắm nắng"
prs.core_properties.subject = "Cơ chế tác động, lợi ích, tác hại và tiếp xúc ánh nắng hợp lý"
prs.core_properties.author = "Nhóm Phạm Vũ Lê An"
prs.core_properties.keywords = "tắm nắng, vitamin D, ánh sáng, sức khỏe, UV"
prs.save(OUT)
print(f"Created {OUT.name}: {len(prs.slides)} slides, {OUT.stat().st_size:,} bytes")
