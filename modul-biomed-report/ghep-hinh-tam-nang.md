# Ghép hình minh họa vào bộ “Vai trò của tắm nắng”

**Quy trình hiện tại:** sửa các PPTX trong `pptx-parts/`, chạy `python pptx_parts.py merge`.
Không chạy lại script dựng bộ cũ sau khi đã sửa các phần.

- Bản mới: `Vai-tro-cua-tam-nang-co-hinh.pptx`.
- Nguồn hình: `Thuyết trình thứ 4.pptx`; giữ nguyên hai PPTX đầu vào.
- Giữ nguyên 22 slide và phần chữ của bộ đích; bố trí lại khung nội dung để thêm hình.
- Slide 2: ô thành viên có khung bo góc nền nâu cam sáng, danh sách đánh số 1–7 thay bullet.
- Slide 1: ảnh mới do người dùng cung cấp, chiếm đúng 50% chiều rộng bên phải; phần chữ nằm trong nửa trái.
- Slide 5: sơ đồ SVG tự vẽ với nhãn lớn, chia vùng nội dung 40% chữ / 60% hình; kèm PNG dự phòng cho trình đọc không hỗ trợ SVG.
- Slide 6: sơ đồ SVG tự vẽ về UVB và chuyển hóa vitamin D; chia vùng nội dung 40% chữ / 60% hình.
- Slide 7: sơ đồ SVG tự vẽ về võng mạc → SCN → tuyến tùng, ánh sáng ban ngày và melatonin; chia vùng nội dung 40% chữ / 60% hình.
- Hình slide 6–7 đã vẽ lại: nhãn lớn, mũi tên mảnh; slide 6 chia ba bước da–gan–thận với đầy đủ tiền vitamin D3, slide 7 tách rõ trạng thái ngày–đêm.
- Slide 9 đã dựng lại trong `pptx-parts/03-loi-ich.pptx`: dùng ảnh xương mới, minh họa giấc ngủ không chữ nhỏ; hình, nhãn, tiêu đề và mô tả căn cùng hàng.
- Đã ghép 15 lượt hình vào 12 slide.
- Ảnh giữ tỷ lệ; sơ đồ được đặt vừa khung. Có cắt khung ảnh phong cảnh, phần xương ở slide 9/10 và phần hậu quả lên mắt ở slide 16.
- Các slide còn lại giữ bố cục gốc vì không có hình phù hợp hoặc cần ưu tiên khả năng đọc.
- Nguồn slide/shape được ghi trong Notes và bảng dưới; đây là truy vết file nguồn, không xác nhận bản quyền ảnh.

| Slide đích | Hình minh họa | Slide nguồn | Shape nguồn |
|---|---|---|---|
| 1 | Ảnh hoàng hôn do người dùng cung cấp | Ảnh người dùng | — |
| 4 | Sinh hoạt ngoài trời | 13 | 44 |
| 5 | Sơ đồ phổ bức xạ tự vẽ (SVG) | SVG tự vẽ | — |
| 6 | Sơ đồ UVB và chuyển hóa vitamin D tự vẽ (SVG) | SVG tự vẽ | — |
| 7 | Sơ đồ ánh sáng, SCN và nhịp sinh học tự vẽ (SVG) | SVG tự vẽ | — |
| 9 | Xương chắc khỏe — ảnh mới | Ảnh người dùng | — |
| 9 | Giấc ngủ đều đặn — minh họa SVG | SVG tự vẽ | — |
| 9 | Thư giãn ngoài trời | 13 | 44 |
| 10 | Vitamin D và sức khỏe xương | 13 | 47 |
| 11 | Ánh sáng, vùng dưới đồi và tuyến tùng | 6 | 38 |
| 12 | Tinh thần và hoạt động ngoài trời | 13 | 44 |
| 13 | Các nguồn vitamin D | 13 | 46 |
| 16 | UVA, UVB và các lớp da | 18 | 20 |
| 16 | Tổn thương mắt và vùng da quanh mắt | 19 | 15 |
| 21 | Không gian ngoài trời | 23 | 14 |

## Chạy lại

Ghép bản tổng hiện tại: `python pptx_parts.py merge`.

`python merge_sun_images.py` là script dựng bộ hình cũ (cần `python-pptx`).
Không dùng script này sau khi đã sửa các file phần, vì nó không đọc các chỉnh sửa đó.

## Phạm vi

Đây là thao tác ghép hình, không phải rà soát khoa học hay rút gọn nội dung. Các nhận định và khuyến nghị trong bộ đích được giữ nguyên.
