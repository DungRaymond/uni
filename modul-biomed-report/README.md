# Tài liệu thuyết trình “Tắm nắng”

## Quy trình PowerPoint hiện tại: sửa từng phần, ghép bản tổng

- **Nguồn chỉnh sửa:** các file trong `pptx-parts/` (8 phần).
- **Bản tổng:** `Vai-tro-cua-tam-nang-co-hinh.pptx`.
- Sửa phần nào, mở đúng PPTX của phần đó rồi lưu; sau đó chạy `python pptx_parts.py merge`
  hoặc `.\ghep-pptx.ps1` để xuất lại bản tổng.
- Xem `pptx-parts/README.md` để biết file nào ứng với slide nào.
- `manifest.json` trong thư mục phần quyết định thứ tự ghép; script dùng số slide hiện có
  trong mỗi file, giữ ảnh/SVG, ghi chú và các đối tượng chỉnh sửa.
- Không sửa riêng bản tổng rồi chạy ghép: lần ghép sau sẽ thay thế bản tổng bằng nội dung các phần.
- Không chạy lại `merge_sun_images.py` sau khi sửa các phần: đây là script dựng bộ ảnh trước
  khi chuyển sang quy trình chia phần.

Slide 9 đã dựng lại trong `pptx-parts/03-loi-ich.pptx`: ba thẻ có khung hình bằng nhau,
tiêu đề/mô tả căn hàng; dùng ảnh xương mới của người dùng và minh họa giấc ngủ không có chữ nhỏ.

## Các tài liệu và script

- `tam-nang-audit.html`: bản audit tổng hợp, nguồn gốc để xuất DOCX.
- `tam-nang-audit.docx`: bản Word của audit.
- `lo-trinh-sua-khung.md`: nguồn nội dung lộ trình; sửa file này rồi chạy xuất lại.
- `lo-trinh-sua-khung.html`: lộ trình để đọc/gửi qua Messenger.
- `lo-trinh-sua-khung.docx`: lộ trình để chỉnh sửa trong Word hoặc LibreOffice.
- `khung-thuyet-trinh-tam-nang.md`: khung tinh gọn về tầm quan trọng của tắm nắng; đề xuất 8 phút trình bày + 2 phút hỏi đáp, khoảng 6 slide nội dung.
- `khung-thuyet-trinh-tam-nang.html` và `.docx`: bản khung để đọc, chia sẻ và chỉnh sửa.
- `export.py`, `export.ps1`: script xuất, giữ lại để tái sử dụng.
- `loi-ich-cua-viec-tam-nang.pptx`: slide thuyết trình 16:9, có ghi chú thuyết trình và nguồn.
- `build_pptx.py`: nguồn tạo PowerPoint, giữ lại để chỉnh nội dung/thiết kế và xuất lại.
- `Vai-tro-cua-tam-nang-co-hinh.pptx`: bản tổng ghép từ các phần, gồm 9 lượt hình từ bộ nguồn, 2 ảnh người dùng và 4 hình SVG tự vẽ trên 12 slide; giữ nguyên hai file gốc. Ảnh bìa chiếm 50% chiều rộng; ô thành viên có khung nâu cam, danh sách đánh số; các slide 5–7 chia cột chữ 40% / hình 60%.
- `assets/cover-sunset.jpg`: ảnh hoàng hôn mới dùng cho nửa phải slide bìa.
- `assets/solar-spectrum.svg` và `.png`: sơ đồ phổ bức xạ tự vẽ, nhãn lớn; slide 5 chia vùng nội dung 40% chữ / 60% hình. SVG được nhúng trong PPTX, PNG là bản dự phòng tương thích.
- `assets/vitamin-d-pathway.svg` và `.png`: sơ đồ UVB, da, chuyển hóa vitamin D; slide 6 chia vùng nội dung 40% chữ / 60% hình.
- `assets/circadian-light-pathway.svg` và `.png`: sơ đồ tín hiệu võng mạc–SCN–tuyến tùng; slide 7 chia vùng nội dung 40% chữ / 60% hình.
- `assets/bone-health-user.png`: ảnh xương mới do người dùng cung cấp; `bone-health-focus.png` là phần minh họa được tách nền để đặt trên thẻ.
- `assets/sleep-benefit.svg` và `.png`: minh họa giấc ngủ ở slide 9; `outdoor-wellbeing.jpg` là ảnh ngoài trời đã dùng trong bộ nguồn.
- `pptx_parts.py`: tách/ghép PPTX theo phần, dùng thư viện chuẩn Python.
- `ghep-pptx.ps1`: lệnh PowerShell để ghép lại từ bất kỳ thư mục nào.
- `edit_benefits_slide9.py`: dựng lại riêng slide 9 trong file phần Lợi ích (cần `python-pptx` và Pillow).
- `merge_sun_images.py`: script tạo lại bản ghép hình; `ghep-hinh-tam-nang.md` ghi bảng đối chiếu slide/hình nguồn.

## Yêu cầu

Python 3 và LibreOffice. Không cần Microsoft Word, pandoc hay thư viện Python ngoài.

Riêng script PowerPoint cần `python-pptx`:

```powershell
python -m pip install python-pptx
python build_pptx.py
```

PPTX gồm 16 slide trình bày/hỏi đáp và 2 slide nguồn; thành phần đồ họa và văn bản
được tạo bằng các đối tượng có thể chỉnh sửa. Sửa trực tiếp bằng PowerPoint/Impress
hoặc sửa `build_pptx.py` và chạy lại (chạy lại sẽ ghi đè bản PPTX cùng tên).

PPTX và lộ trình sửa khung hiện vẫn là bản dài trước đó, chưa đồng bộ với khung tinh gọn.

## Xuất toàn bộ HTML và DOCX

Chạy từ thư mục này:

```powershell
python export.py
```

Hoặc dùng script PowerShell từ bất kỳ thư mục nào:

```powershell
& "F:\repo\uni\modul-biomed-report\export.ps1"
```

## Chỉ xuất lộ trình

```powershell
python export.py --only lo-trinh-sua-khung
```

## Chỉ xuất HTML, không cần LibreOffice

```powershell
python export.py --only lo-trinh-sua-khung --html-only
```

## Xuất lại DOCX của audit từ HTML hiện có

```powershell
python export.py --only tam-nang-audit
```

Nếu không tự tìm thấy LibreOffice:

```powershell
python export.py --libreoffice "C:\Program Files\LibreOffice\program\soffice.exe"
```

Các đường dẫn được xác định theo vị trí script. Đầu ra cùng tên sẽ được cập nhật.
Script không xóa nguồn hoặc script xuất. ODT và profile LibreOffice trung gian
được tạo trong thư mục tạm riêng và dọn sau khi chuyển đổi.

Markdown hỗ trợ: tiêu đề cấp 1–3, đoạn văn, in đậm, bảng, trích dẫn, liên kết HTTP(S),
danh sách một cấp và checklist. HTML xuất ra độc lập, không cần mạng để đọc.
