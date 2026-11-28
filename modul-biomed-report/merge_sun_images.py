"""Copy relevant embedded images between the two user-provided slide decks.

Run: python merge_sun_images.py
Requires python-pptx. Originals are never overwritten.
"""

from collections import Counter
import hashlib
from io import BytesIO
from pathlib import Path
import zipfile

from lxml import etree
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.opc.constants import RELATIONSHIP_TYPE as RT
from pptx.opc.package import Part
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt


BASE = Path(__file__).resolve().parent
SOURCE = BASE / "Thuyết trình thứ 4.pptx"
TARGET = BASE / "Vai-tro-cua-tam-nang.pptx"
OUTPUT = BASE / "Vai-tro-cua-tam-nang-co-hinh.pptx"
MANIFEST = BASE / "ghep-hinh-tam-nang.md"
COVER_IMAGE = BASE / "assets" / "cover-sunset.jpg"
SPECTRUM_SVG = BASE / "assets" / "solar-spectrum.svg"
SPECTRUM_PNG = BASE / "assets" / "solar-spectrum.png"
VITAMIN_SVG = BASE / "assets" / "vitamin-d-pathway.svg"
VITAMIN_PNG = BASE / "assets" / "vitamin-d-pathway.png"
CIRCADIAN_SVG = BASE / "assets" / "circadian-light-pathway.svg"
CIRCADIAN_PNG = BASE / "assets" / "circadian-light-pathway.png"


def inches(value):
    return Inches(value)


def box(shape, x, y, w, h):
    shape.left, shape.top = inches(x), inches(y)
    shape.width, shape.height = inches(w), inches(h)


def font(shape, size):
    if not shape.has_text_frame:
        return
    for p in shape.text_frame.paragraphs:
        p.font.size = Pt(size)
        p.space_after = Pt(1)
        p.line_spacing = 1.02
        for run in p.runs:
            run.font.size = Pt(size)


def shapes_by_id(slide):
    return {s.shape_id: s for s in slide.shapes}


def all_text(prs):
    return [
        Counter(s.text for s in slide.shapes if s.has_text_frame and s.text)
        for slide in prs.slides
    ]


def style_cover_slide(slide, image_path=COVER_IMAGE):
    """Use the supplied sunset photo on exactly the right half of the cover."""
    presentation = slide.part.package.presentation_part.presentation
    width, height = presentation.slide_width, presentation.slide_height
    half = width // 2
    for shape in list(slide.shapes):
        if shape.shape_type == 13 or (
            shape.left >= inches(9) and not (shape.has_text_frame and shape.text)
        ):
            shape._element.getparent().remove(shape._element)
        elif shape.has_text_frame and shape.text:
            shape.width = min(shape.width, half - shape.left - inches(0.40))
    picture = slide.shapes.add_picture(
        str(image_path), half, 0, width=width-half, height=height
    )
    picture.name = "Ảnh bìa — hoàng hôn, 50% chiều rộng"
    aspect = picture.image.size[0] / picture.image.size[1]
    frame_aspect = (width-half) / height
    if aspect > frame_aspect:
        picture.crop_left = picture.crop_right = (1-frame_aspect/aspect)/2
    else:
        picture.crop_top = picture.crop_bottom = (1-aspect/frame_aspect)/2
    picture._element.nvPicPr.cNvPr.set(
        "descr", "Ảnh hoàng hôn tại vườn nho do người dùng cung cấp; phủ kín nửa phải slide, giữ tỷ lệ."
    )
    return picture


def style_team_slide(slide):
    """Match the leadership card with a warm sunset card and a numbered list."""
    shapes = shapes_by_id(slide)
    for sid in (15, 17, 19, 21, 23, 25, 27):
        bullet = shapes.get(sid)
        if bullet is not None and bullet.name.startswith("Oval"):
            bullet._element.getparent().remove(bullet._element)

    panel = next((s for s in slide.shapes if s.name == "Khung thành viên — hoàng hôn"), None)
    if panel is None:
        panel = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE, inches(5.40), inches(2.16),
            inches(7.25), inches(4.48)
        )
        panel.name = "Khung thành viên — hoàng hôn"
        tree = slide.shapes._spTree
        tree.remove(panel._element)
        tree.insert(list(tree).index(shapes[14]._element), panel._element)
    panel.fill.solid()
    panel.fill.fore_color.rgb = RGBColor.from_string("EBB481")
    panel.line.fill.background()
    panel.adjustments[0] = shapes[8].adjustments[0]

    heading = shapes[14]
    box(heading, 5.82, 2.55, 6.35, 0.35)
    for p in heading.text_frame.paragraphs:
        p.font.color.rgb = RGBColor.from_string("70452C")
        for run in p.runs:
            run.font.color.rgb = RGBColor.from_string("70452C")

    for number, sid in enumerate((16, 18, 20, 22, 24, 26, 28), 1):
        y = 3.08 + (number - 1) * 0.45
        name = shapes[sid]
        box(name, 6.35, y, 5.90, 0.41)
        font(name, 22)
        for p in name.text_frame.paragraphs:
            p.font.color.rgb = RGBColor.from_string("40372F")
            for run in p.runs:
                run.font.color.rgb = RGBColor.from_string("40372F")
        label = next((s for s in slide.shapes if s.name == f"Số thứ tự thành viên {number}"), None)
        if label is None:
            label = slide.shapes.add_textbox(inches(5.82), inches(y), inches(0.42), inches(0.41))
            label.name = f"Số thứ tự thành viên {number}"
        label.text = f"{number}."
        label.text_frame.margin_left = label.text_frame.margin_right = inches(0.015)
        label.text_frame.margin_top = label.text_frame.margin_bottom = inches(0.015)
        label.text_frame.word_wrap = False
        p = label.text_frame.paragraphs[0]
        p.font.name = "Arial"
        p.font.size = Pt(22)
        p.font.bold = True
        p.font.color.rgb = RGBColor.from_string("855333")


def add_svg_diagram(slide, svg_path, png_path, x, y, width, height, name, description):
    pic = slide.shapes.add_picture(
        str(png_path), inches(x), inches(y), width=inches(width), height=inches(height)
    )
    pic.name = name
    package = slide.part.package
    vector = Part(
        package.next_partname("/ppt/media/image%d.svg"),
        "image/svg+xml", package, svg_path.read_bytes()
    )
    rid = slide.part.relate_to(vector, RT.IMAGE)
    blip = pic._element.blipFill.blip
    extensions = etree.SubElement(blip, qn("a:extLst"))
    extension = etree.SubElement(
        extensions, qn("a:ext"), uri="{96DAC541-7B7A-43D3-8B79-37D633B846F1}"
    )
    svg = etree.SubElement(
        extension, "{http://schemas.microsoft.com/office/drawing/2016/SVG/main}svgBlip",
        nsmap={"asvg": "http://schemas.microsoft.com/office/drawing/2016/SVG/main"}
    )
    svg.set(qn("r:embed"), rid)
    pic._element.nvPicPr.cNvPr.set("descr", description)
    return pic


def clear_visuals(slide):
    for shape in list(slide.shapes):
        if shape.shape_type == 13 or (
            shape.name.startswith("Khung ảnh") and any(
                word in shape.name for word in ("Phổ bức xạ", "UVB tác động", "vitamin D")
            )
        ):
            shape._element.getparent().remove(shape._element)


def style_spectrum_slide(slide):
    """40/60 content split, with a native SVG and a high-resolution PNG fallback."""
    shapes = shapes_by_id(slide)
    left_width, gap = 4.696, 0.24
    for row, ids in enumerate([(9, 10, 11), (12, 13, 14), (15, 16, 17),
                               (18, 19, 20), (21, 22, 23)]):
        y = 2.75 + row * 0.64
        box(shapes[ids[0]], 0.67, y, left_width, 0.59)
        box(shapes[ids[1]], 0.80, y + 0.01, 1.40, 0.57)
        font(shapes[ids[1]], 16 if row == 3 else 18)
        box(shapes[ids[2]], 2.30, y + 0.035, 2.93, 0.53)
        font(shapes[ids[2]], 15.5)
    clear_visuals(slide)
    right_x, right_width = 0.67 + left_width + gap, left_width * 1.5
    pic = add_svg_diagram(
        slide, SPECTRUM_SVG, SPECTRUM_PNG, right_x, 2.75, right_width,
        right_width * 500 / 1120, "Phổ bức xạ mặt trời — SVG, cột hình 60%",
        "Sơ đồ SVG tự vẽ: UVC, UVB, UVA, ánh sáng nhìn thấy, hồng ngoại; nhãn lớn và mốc bước sóng nm. Các dải không theo tỷ lệ."
    )
    return pic


def style_pathway_slide(slide, eye=False):
    """Compact the readable explanation to 40%; devote remaining width to new SVG."""
    shapes = shapes_by_id(slide)
    if eye:
        groups = [(9, 10, 11), (13, 14, 15), (17, 18, 19)]
        top, step, height = 2.80, 0.94, 0.82
        arrow_ids = (12, 16)
    else:
        groups = [(9, 10, 11, 12), (14, 15, 16, 17), (19, 20, 21, 22)]
        top, step, height = 2.77, 1.06, 0.97
        arrow_ids = (13, 18)
    left_width, gap = 4.696, 0.24
    for row, ids in enumerate(groups):
        y = top + row * step
        box(shapes[ids[0]], 0.67, y, left_width, height)
        box(shapes[ids[1]], 0.83, y + (0.10 if eye else 0.08), 1.58, 0.25)
        font(shapes[ids[1]], 15 if eye else 10.5)
        if eye:
            box(shapes[ids[2]], 2.52, y + 0.08, 2.63, 0.67)
            font(shapes[ids[2]], 15)
        else:
            box(shapes[ids[2]], 0.83, y + 0.37, 1.58, 0.52)
            font(shapes[ids[2]], 14)
            box(shapes[ids[3]], 2.52, y + 0.12, 2.63, 0.72)
            font(shapes[ids[3]], 14)
    for row, sid in enumerate(arrow_ids):
        arrow = shapes[sid]
        arrow._element.getparent().remove(arrow._element)
    if eye:
        caption = shapes[20]
        box(caption, 0.84, 5.69, 4.45, 0.31)
        font(caption, 13)
    clear_visuals(slide)
    right_x, right_width = 0.67 + left_width + gap, left_width * 1.5
    asset_svg, asset_png, name, description = (
        (CIRCADIAN_SVG, CIRCADIAN_PNG, "Ánh sáng đến mắt và đồng hồ sinh học — SVG",
         "Sơ đồ SVG: ánh sáng nhìn thấy đến võng mạc, SCN và tuyến tùng; hai ô ngày–đêm thể hiện melatonin giảm/tăng. Đồng hồ minh họa chức năng SCN, không phải giải phẫu.")
        if eye else
        (VITAMIN_SVG, VITAMIN_PNG, "UVB, da và chuyển hóa vitamin D — SVG",
         "Sơ đồ SVG ba bước: tại da, UVB chuyển 7-dehydrocholesterol thành tiền vitamin D3, rồi nhiệt chuyển thành D3; gan tạo 25(OH)D; chủ yếu thận tạo 1,25(OH)2D có hoạt tính.")
    )
    return add_svg_diagram(slide, asset_svg, asset_png, right_x, 2.77, right_width, 3.12, name, description)


def side_cards(slide, factor=0.59):
    """Reserve the right-hand area for a photo; keep the existing three cards."""
    for shape in slide.shapes:
        x, y = shape.left / 914400, shape.top / 914400
        if 2.7 <= y < 5.6:
            shape.left = inches(0.67 + (x - 0.67) * factor)
            shape.width = int(shape.width * factor)
            if shape.has_text_frame:
                current = next(
                    (r.font.size.pt for p in shape.text_frame.paragraphs
                     for r in p.runs if r.font.size), 18
                )
                font(shape, 11 if current <= 13 else 20 if current >= 24 else 17)


def stacked_process(slide, with_tags=False):
    """Reflow editable process cards as three readable rows, not narrow columns."""
    shapes = shapes_by_id(slide)
    if with_tags:
        groups = [(9, 10, 11, 12), (14, 15, 16, 17), (19, 20, 21, 22)]
        arrow_ids = (13, 18)
        top, step, height = 2.77, 1.06, 0.97
    else:
        groups = [(9, 10, 11), (13, 14, 15), (17, 18, 19)]
        arrow_ids = (12, 16)
        top, step, height = 2.80, 0.94, 0.82
    for row, ids in enumerate(groups):
        y = top + row * step
        box(shapes[ids[0]], 0.67, y, 6.85, height)
        if with_tags:
            box(shapes[ids[1]], 0.87, y + 0.08, 2.45, 0.23)
            font(shapes[ids[1]], 10.5)
            box(shapes[ids[2]], 0.87, y + 0.36, 2.45, 0.53)
            font(shapes[ids[2]], 17)
            box(shapes[ids[3]], 3.54, y + 0.08, 3.77, 0.82)
            font(shapes[ids[3]], 16.5)
        else:
            box(shapes[ids[1]], 0.87, y + 0.16, 2.35, 0.51)
            font(shapes[ids[1]], 19)
            box(shapes[ids[2]], 3.44, y + 0.10, 3.87, 0.64)
            font(shapes[ids[2]], 17)
    for row, sid in enumerate(arrow_ids):
        arrow = shapes[sid]
        box(arrow, 3.87, top + row * step + height - 0.015, 0.25, 0.20)
        arrow.rotation = 90
        font(arrow, 10)
        arrow.text_frame.word_wrap = False
        arrow.text_frame.margin_left = arrow.text_frame.margin_right = 0
        arrow.text_frame.margin_top = arrow.text_frame.margin_bottom = 0


def main():
    original_hashes = {p: hashlib.sha256(p.read_bytes()).hexdigest() for p in (SOURCE, TARGET)}
    src, dst = Presentation(SOURCE), Presentation(TARGET)
    text_before = all_text(dst)
    style_team_slide(dst.slides[1])
    text_before[1].update(f"{number}." for number in range(1, 8))
    placements = []

    def picture(target_slide, source_slide, source_id, area, label,
                cover=False, crop=None, panel=True):
        source_shape = shapes_by_id(src.slides[source_slide - 1])[source_id]
        image = source_shape.image
        slide = dst.slides[target_slide - 1]
        x, y, w, h = area
        if panel:
            border = slide.shapes.add_shape(
                MSO_SHAPE.ROUNDED_RECTANGLE, inches(x), inches(y), inches(w), inches(h)
            )
            border.name = f"Khung ảnh — {label}"
            border.fill.solid()
            border.fill.fore_color.rgb = RGBColor.from_string("FFFEFA")
            border.line.fill.background()
            border.adjustments[0] = 0.08
            x, y, w, h = x + 0.10, y + 0.10, w - 0.20, h - 0.20
        pw, ph = image.size
        if crop:
            left, top, right, bottom = crop
            aspect = pw * (1 - left - right) / (ph * (1 - top - bottom))
        else:
            aspect = pw / ph
        if cover:
            pic = slide.shapes.add_picture(
                BytesIO(image.blob), inches(x), inches(y), width=inches(w), height=inches(h)
            )
            if aspect > w / h:
                pic.crop_left = pic.crop_right = (1 - (w/h)/aspect) / 2
            else:
                pic.crop_top = pic.crop_bottom = (1 - aspect/(w/h)) / 2
        else:
            fw, fh = (w, w / aspect) if aspect >= w / h else (h * aspect, h)
            pic = slide.shapes.add_picture(
                BytesIO(image.blob), inches(x + (w-fw)/2), inches(y + (h-fh)/2),
                width=inches(fw), height=inches(fh)
            )
            if crop:
                pic.crop_left, pic.crop_top, pic.crop_right, pic.crop_bottom = crop
        pic.name = f"{label} — nguồn slide {source_slide}, hình {source_id}"
        pic._element.nvPicPr.cNvPr.set(
            "descr", f"{label}. Trích từ {SOURCE.name}, slide {source_slide}, shape {source_id}."
        )
        placements.append((target_slide, source_slide, source_id, label, image.sha1))

    cover = style_cover_slide(dst.slides[0])
    placements.append((1, None, None, "Ảnh hoàng hôn do người dùng cung cấp", cover.image.sha1))

    side_cards(dst.slides[3])
    picture(4, 13, 44, (7.87, 2.78, 4.78, 3.11), "Sinh hoạt ngoài trời", cover=True)

    spectrum = style_spectrum_slide(dst.slides[4])
    placements.append((5, None, None, "Sơ đồ phổ bức xạ tự vẽ (SVG)", spectrum.image.sha1))

    pathway = style_pathway_slide(dst.slides[5])
    placements.append((6, None, None, "Sơ đồ UVB và chuyển hóa vitamin D tự vẽ (SVG)", pathway.image.sha1))

    circadian = style_pathway_slide(dst.slides[6], eye=True)
    placements.append((7, None, None, "Sơ đồ ánh sáng, SCN và nhịp sinh học tự vẽ (SVG)", circadian.image.sha1))
    text_before[5].subtract({"→": 1, "+": 1})
    text_before[6].subtract({"→": 2})

    # Three illustrative thumbnails in the benefit overview; no text is rasterized.
    s = dst.slides[8]
    shapes = shapes_by_id(s)
    for tag, title, body in [(10, 11, 12), (14, 15, 16), (18, 19, 20)]:
        shapes[tag].top = inches(2.95)
        shapes[title].top, shapes[title].height = inches(4.48), inches(0.69)
        font(shapes[title], 22)
        shapes[body].top, shapes[body].height = inches(5.25), inches(0.57)
        font(shapes[body], 16)
    picture(9, 13, 47, (0.91, 3.32, 3.35, 1.04), "Vitamin D và hệ xương",
            crop=(0.28, 0, 0.25, 0.48), panel=False)
    picture(9, 6, 46, (4.99, 3.32, 3.35, 1.04), "Ánh sáng và nhịp sinh học", panel=False)
    picture(9, 13, 44, (9.07, 3.32, 3.35, 1.04), "Thư giãn ngoài trời",
            crop=(0, 0, 0, 0.25), panel=False)

    stacked_process(dst.slides[9], with_tags=True)
    picture(10, 13, 47, (7.87, 2.85, 4.78, 3.03), "Vitamin D và sức khỏe xương",
            crop=(0.28, 0, 0.25, 0))

    stacked_process(dst.slides[10])
    picture(11, 6, 38, (7.87, 2.85, 4.78, 2.60), "Ánh sáng, vùng dưới đồi và tuyến tùng")

    stacked_process(dst.slides[11])
    picture(12, 13, 44, (7.87, 2.85, 4.78, 2.60), "Tinh thần và hoạt động ngoài trời", cover=True)

    side_cards(dst.slides[12])
    picture(13, 13, 46, (7.87, 2.85, 4.78, 2.85), "Các nguồn vitamin D")

    # Risks: four existing cards left, two matching scientific illustrations right.
    side_cards(dst.slides[15])
    shapes = shapes_by_id(dst.slides[15])
    for sid in (10, 13, 16, 19):
        font(shapes[sid], 11)
    for sid in (11, 14, 17, 20):
        font(shapes[sid], 14.5 if sid == 20 else 15.5)
        shapes[sid].top -= inches(0.07)
        shapes[sid].height += inches(0.08)
    picture(16, 18, 20, (7.87, 2.75, 4.78, 1.48), "UVA, UVB và các lớp da")
    picture(16, 19, 15, (7.87, 4.35, 4.78, 1.48), "Tổn thương mắt và vùng da quanh mắt",
            crop=(0.35, 0.58, 0.10, 0.05))

    # Closing photo in the space occupied by the sun illustration.
    s = dst.slides[20]
    for shape in list(s.shapes):
        if shape.left >= inches(9) and not (shape.has_text_frame and shape.text):
            shape._element.getparent().remove(shape._element)
    shapes = shapes_by_id(s)
    shapes[8].width, shapes[9].width = inches(7.2), inches(7.2)
    picture(21, 23, 14, (8.50, 2.65, 4.15, 3.10), "Không gian ngoài trời", cover=True)

    # Record traceability in notes without altering original speaker notes.
    for number in sorted({r[0] for r in placements}):
        slide = dst.slides[number - 1]
        frame = slide.notes_slide.notes_text_frame
        attribution = "\n".join(
            (f"- {label}: {SOURCE.name}, slide {source_slide}, shape {source_id}."
             if source_slide is not None else
             f"- {label}: " + (
                 f"assets/{ {5: 'solar-spectrum.svg', 6: 'vitamin-d-pathway.svg', 7: 'circadian-light-pathway.svg'}[number] }; chia nội dung 40% chữ / 60% hình."
                 if number in (5, 6, 7) else
                 "assets/cover-sunset.jpg; chiếm 50% chiều rộng slide."
             ))
            for dest, source_slide, source_id, label, _ in placements if dest == number
        )
        frame.text = frame.text + "\n\nHÌNH GHÉP TỪ BỘ SLIDE NGUỒN:\n" + attribution

    assert all_text(dst) == text_before, "Original slide wording changed"
    dst.save(OUTPUT)
    reloaded = Presentation(OUTPUT)
    assert len(reloaded.slides) == len(Presentation(TARGET).slides)
    assert all_text(reloaded) == text_before
    for slide in reloaded.slides:
        for shape in slide.shapes:
            if shape.shape_type == 13:
                assert 0 <= shape.left < reloaded.slide_width
                assert 0 <= shape.top < reloaded.slide_height
                assert shape.left + shape.width <= reloaded.slide_width + 2
                assert shape.top + shape.height <= reloaded.slide_height + 2
    with zipfile.ZipFile(OUTPUT) as archive:
        assert archive.testzip() is None
    assert all(hashlib.sha256(p.read_bytes()).hexdigest() == value
               for p, value in original_hashes.items()), "An original file changed"
    lines = [
        "# Ghép hình minh họa vào bộ “Vai trò của tắm nắng”",
        "",
        f"- Bản mới: `{OUTPUT.name}`.",
        f"- Nguồn hình: `{SOURCE.name}`; giữ nguyên hai PPTX đầu vào.",
        "- Giữ nguyên 22 slide và phần chữ của bộ đích; bố trí lại khung nội dung để thêm hình.",
        "- Slide 2: ô thành viên có khung bo góc nền nâu cam sáng, danh sách đánh số 1–7 thay bullet.",
        "- Slide 1: ảnh mới do người dùng cung cấp, chiếm đúng 50% chiều rộng bên phải; phần chữ nằm trong nửa trái.",
        "- Slide 5: sơ đồ SVG tự vẽ với nhãn lớn, chia vùng nội dung 40% chữ / 60% hình; kèm PNG dự phòng cho trình đọc không hỗ trợ SVG.",
        "- Slide 6: sơ đồ SVG tự vẽ về UVB và chuyển hóa vitamin D; chia vùng nội dung 40% chữ / 60% hình.",
        "- Slide 7: sơ đồ SVG tự vẽ về võng mạc → SCN → tuyến tùng, ánh sáng ban ngày và melatonin; chia vùng nội dung 40% chữ / 60% hình.",
        f"- Đã ghép {len(placements)} lượt hình vào {len({r[0] for r in placements})} slide.",
        "- Ảnh giữ tỷ lệ; sơ đồ được đặt vừa khung. Có cắt khung ảnh phong cảnh, phần xương ở slide 9/10 và phần hậu quả lên mắt ở slide 16.",
        "- Các slide còn lại giữ bố cục gốc vì không có hình phù hợp hoặc cần ưu tiên khả năng đọc.",
        "- Nguồn slide/shape được ghi trong Notes và bảng dưới; đây là truy vết file nguồn, không xác nhận bản quyền ảnh.",
        "",
        "| Slide đích | Hình minh họa | Slide nguồn | Shape nguồn |",
        "|---|---|---|---|",
    ]
    lines += [f"| {dest} | {label} | {source_slide if source_slide is not None else 'SVG tự vẽ' if dest in (5, 6, 7) else 'Ảnh người dùng'} | {source_id if source_id is not None else '—'} |"
              for dest, source_slide, source_id, label, _ in placements]
    lines += [
        "",
        "## Chạy lại",
        "",
        "`python merge_sun_images.py` (cần `python-pptx`). Chạy lại sẽ ghi đè bản `-co-hinh`, không ghi đè file gốc.",
        "",
        "## Phạm vi",
        "",
        "Đây là thao tác ghép hình, không phải rà soát khoa học hay rút gọn nội dung. Các nhận định và khuyến nghị trong bộ đích được giữ nguyên.",
    ]
    MANIFEST.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Created: {OUTPUT.name}")
    print(f"Images: {len(placements)}, illustrated slides: {len({r[0] for r in placements})}")
    print("Verified: slide count, original wording, image bounds, ZIP integrity, unchanged input files.")


if __name__ == "__main__":
    main()
