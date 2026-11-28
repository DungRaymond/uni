# Các phần PowerPoint để chỉnh sửa

**Từ giờ, sửa các file trong thư mục này.** Bản tổng `../Vai-tro-cua-tam-nang-co-hinh.pptx`
được ghép lại từ các file nhỏ; không sửa bản tổng rồi ghép lại vì thay đổi đó sẽ bị ghi đè.

| File | Phần | Slide gốc |
|---|---|---|
| `00-mo-dau.pptx` | Bìa, thành viên, mục lục | 1–3 |
| `01-tong-quat.pptx` | I. Tổng quát | 4 |
| `02-co-che.pptx` | II. Cơ chế | 5–8 |
| `03-loi-ich.pptx` | III. Lợi ích | 9–15 |
| `04-tac-hai.pptx` | IV. Tác hại | 16 |
| `05-ranh-gioi-an-toan.pptx` | V. Ranh giới an toàn | 17–20 |
| `06-hoi-dap.pptx` | VI. Hỏi đáp | 21 |
| `07-tai-lieu-tham-khao.pptx` | Nguồn tham khảo | 22 |

## Cách làm hằng ngày

1. Mở file của phần cần sửa bằng PowerPoint/Impress, chỉnh sửa rồi lưu.
2. Từ thư mục cha, chạy:

   ```powershell
   python pptx_parts.py merge
   ```

   Hoặc:

   ```powershell
   .\ghep-pptx.ps1
   ```

3. Mở `Vai-tro-cua-tam-nang-co-hinh.pptx` ở thư mục cha.

Thứ tự ghép lấy từ `manifest.json`; thứ tự slide trong mỗi phần lấy trực tiếp từ file.
Có thể thêm/xóa slide trong từng phần. Nếu làm vậy, số ở chân trang cần tự chỉnh;
script không tự đổi phần chữ hoặc số chân trang.

Ảnh SVG, ảnh thường, ghi chú, các đối tượng chỉnh sửa và bố cục được giữ trong PPTX,
không chuyển slide thành ảnh.

## Lưu ý

- Không chạy lại `split --force`: lệnh này ghi đè các file nhỏ bằng bản tổng.
- Không chạy `merge_sun_images.py` để ghép các phần; đó là script dựng bộ hình cũ.
- `edit_benefits_slide9.py` ở thư mục cha là script dựng bố cục slide 9 trong phần Lợi ích;
  chạy lại chỉ khi muốn áp dụng lại bố cục đó.
- Hai PPTX đầu vào ban đầu nằm ngoài thư mục này và không bị sửa.
