"""Rebuild the original slide 9 inside pptx-parts/03-loi-ich.pptx.

Run this before pptx_parts.py merge. Keeps other benefit slides unchanged.
"""

from collections import Counter, deque
from pathlib import Path
import zipfile

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

from merge_sun_images import add_svg_diagram, box, font, inches, shapes_by_id
from pptx_parts import presentation, read_zip


BASE = Path(__file__).resolve().parent
PART = BASE / "pptx-parts" / "03-loi-ich.pptx"
ASSETS = BASE / "assets"


def prepare_bone():
    """Remove the light background outside the closed illustration outlines."""
    from PIL import Image, ImageFilter
    image = Image.open(ASSETS / "bone-health-user.png").convert("RGB").crop((112, 210, 386, 506))
    width, height = image.size
    pixels = list(image.get_flattened_data() if hasattr(image, "get_flattened_data") else image.getdata())
    background = bytearray(width * height)
    pending = deque()
    edges = list(range(width)) + list(range((height - 1) * width, height * width))
    edges += [row * width for row in range(height)]
    edges += [row * width + width - 1 for row in range(height)]
    for index in edges:
        if not background[index] and min(pixels[index]) > 145:
            background[index] = 1
            pending.append(index)
    def neighbors(index):
        x, y = index % width, index // width
        if x:
            yield index - 1
        if x < width - 1:
            yield index + 1
        if y:
            yield index - width
        if y < height - 1:
            yield index + width
    while pending:
        for neighbor in neighbors(pending.popleft()):
            if not background[neighbor] and min(pixels[neighbor]) > 145:
                background[neighbor] = 1
                pending.append(neighbor)
    visited, alpha = bytearray(width * height), bytearray(width * height)
    for index in range(width * height):
        if background[index] or visited[index]:
            continue
        pending.append(index)
        visited[index] = 1
        component = []
        while pending:
            current = pending.popleft()
            component.append(current)
            for neighbor in neighbors(current):
                if not background[neighbor] and not visited[neighbor]:
                    visited[neighbor] = 1
                    pending.append(neighbor)
        if len(component) > 500:
            for pixel in component:
                alpha[pixel] = 255
    image = image.convert("RGBA")
    image.putalpha(Image.frombytes("L", image.size, bytes(alpha)).filter(ImageFilter.GaussianBlur(0.3)))
    image.save(ASSETS / "bone-health-focus.png")


def words(slide):
    return Counter(" ".join(s.text.split()) for s in slide.shapes if s.has_text_frame and s.text)


def main():
    prepare_bone()
    prs = Presentation(PART)
    slide = prs.slides[0]
    if not any(s.has_text_frame and s.text == "Mỗi con đường mang lại lợi ích riêng"
               for s in slide.shapes):
        raise ValueError("Expected the original slide 9 as the first slide in the benefits part.")
    expected = [words(s) for s in prs.slides]
    original_package = read_zip(PART)
    original_xml = [original_package[name] for name in presentation(original_package)[4]]
    shapes = shapes_by_id(slide)
    for s in list(slide.shapes):
        if s.shape_type == 13:
            rids = s._element.xpath(".//@r:embed")
            s._element.getparent().remove(s._element)
            for rid in rids:
                slide.part.drop_rel(rid)
        elif s.name.startswith("Khung minh họa lợi ích"):
            s._element.getparent().remove(s._element)
    for x, ids in zip((0.67, 4.75, 8.83),
                      ((9, 10, 11, 12), (13, 14, 15, 16), (17, 18, 19, 20))):
        background, tag, title, body = (shapes[i] for i in ids)
        box(background, x, 2.65, 3.83, 3.25)
        background.adjustments[0] = 0.08
        box(tag, x + 0.24, 4.73, 3.35, 0.24)
        font(tag, 11)
        box(title, x + 0.24, 5.08, 3.35, 0.43)
        title.text = " ".join(title.text.split())
        font(title, 21)
        title.text_frame.word_wrap = False
        box(body, x + 0.24, 5.59, 3.35, 0.29)
        body.text = " ".join(body.text.split())
        font(body, 13.5)
        body.text_frame.word_wrap = False
        for obj, color, bold in ((title, "253E34", True), (body, "59675D", False)):
            for paragraph in obj.text_frame.paragraphs:
                paragraph.font.name = "Arial"
                paragraph.font.bold = bold
                paragraph.font.color.rgb = RGBColor.from_string(color)
                for run in paragraph.runs:
                    run.font.name = "Arial"
                    run.font.bold = bold
                    run.font.color.rgb = RGBColor.from_string(color)
        panel = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE, inches(x + 0.16), inches(2.86),
            inches(3.51), inches(1.67)
        )
        panel.name = f"Khung minh họa lợi ích {ids[0]}"
        panel.adjustments[0] = 0.08
        panel.fill.solid()
        panel.fill.fore_color.rgb = RGBColor.from_string("FFFEFA")
        panel.line.fill.background()

    # Use the new user-supplied picture, focused on the bone rather than tiny labels.
    source = ASSETS / "bone-health-focus.png"
    from PIL import Image
    with Image.open(source) as image:
        aspect = image.width / image.height
    height = 1.61
    width = height * aspect
    pic = slide.shapes.add_picture(
        str(source), inches(0.67 + (3.83 - width) / 2), inches(2.89),
        width=inches(width), height=inches(height)
    )
    pic.name = "Xương chắc khỏe — ảnh mới do người dùng cung cấp"
    pic._element.nvPicPr.cNvPr.set(
        "descr", "Minh họa xương và cánh tay khỏe; lấy phần hình từ ảnh Bone Healthy Diet do người dùng cung cấp. Ảnh gốc giữ tại assets/bone-health-user.png."
    )
    add_svg_diagram(
        slide, ASSETS / "sleep-benefit.svg", ASSETS / "sleep-benefit.png",
        4.91, 2.86, 3.51, 1.67, "Giấc ngủ đều đặn — minh họa SVG",
        "Minh họa người ngủ trong không gian ban đêm, không có chữ nhỏ."
    )
    pic = slide.shapes.add_picture(
        str(ASSETS / "outdoor-wellbeing.jpg"), inches(8.99), inches(2.86),
        width=inches(3.51), height=inches(1.67)
    )
    original_aspect = pic.image.size[0] / pic.image.size[1]
    pic.crop_bottom = 1 - original_aspect / (3.51 / 1.67)
    pic.name = "Tinh thần nhẹ nhõm — ảnh thư giãn ngoài trời"
    pic._element.nvPicPr.cNvPr.set(
        "descr", "Ảnh thư giãn ngoài trời từ Thuyết trình thứ 4.pptx, slide 13, shape 44. Cắt phần dưới, giữ trọn khuôn mặt."
    )
    notes = slide.notes_slide.notes_text_frame
    old_text = notes.text.split("\n\nHÌNH GHÉP TỪ BỘ SLIDE NGUỒN:")[0]
    old_text = old_text.split("\n\nHÌNH MINH HỌA SLIDE 9:")[0]
    notes.text = old_text + (
        "\n\nHÌNH MINH HỌA SLIDE 9:\n"
        "- Xương: ảnh mới do người dùng cung cấp, assets/bone-health-user.png; "
        "lấy phần minh họa trung tâm, giữ nguyên bản gốc.\n"
        "- Giấc ngủ: SVG tự vẽ, assets/sleep-benefit.svg.\n"
        "- Tinh thần: Thuyết trình thứ 4.pptx, slide 13, shape 44.\n"
        "Ba khung hình cùng kích thước; nhãn, tiêu đề một dòng và mô tả căn thẳng hàng."
    )
    assert [words(s) for s in prs.slides] == expected
    temporary = PART.with_name(PART.stem + "-editing.pptx")
    prs.save(temporary)
    with zipfile.ZipFile(temporary) as archive:
        assert archive.testzip() is None
    updated_package = read_zip(temporary)
    updated_xml = [updated_package[name] for name in presentation(updated_package)[4]]
    assert updated_xml[1:] == original_xml[1:]
    assert [words(s) for s in Presentation(temporary).slides] == expected
    temporary.replace(PART)
    print("Rebuilt slide 9 in pptx-parts/03-loi-ich.pptx; other benefit slides unchanged.")


if __name__ == "__main__":
    main()
