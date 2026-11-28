from render import make_pdf

B = []
def add(kind, text): B.append((kind, text))

add("title", "CHƯƠNG 10 — PHẢN ỨNG OXY HOÁ KHỬ VÀ ĐIỆN HOÁ")
add("subtitle", "Giáo trình Hóa Đại cương – Vô cơ, Tập 2 (Lê Thành Phước)")
add("subtitle", "Các ví dụ và bài tập vận dụng (kèm lời giải)")
add("gap", "")

def bt(label, de, giai):
    add("label", label)
    add("body", de)
    add("label", "Giải:")
    for g in giai: add("sol", g)
    add("gap", "")

# ---------- 1. Số oxy hoá ----------
bt("Ví dụ (tr. 193–194) — Số oxy hoá “giả” của lưu huỳnh",
   "Đặt số oxy hoá của lưu huỳnh là x, tìm được S.O của nó trong ion S₂O₈²⁻ qua phương trình đại số. "
   "Tại sao giá trị tìm được là số oxy hoá giả? Ngoài ra xét S trong Na₂S₄O₆.",
   ["(x·2) + (−2·8) = −2 ⇒ x = +7. Đây là số oxy hoá GIẢ, vì lưu huỳnh ở nhóm VIA chỉ có S.O cao nhất là +6.",
    "Công thức cấu tạo S₂O₈²⁻ có chứa liên kết peroxyd −O−O− (O có S.O = −1), nên S.O thật của S là +6.",
    "Tương tự, S trong Na₂S₄O₆ có S.O “giả và trung bình” = +2,5.",
    "Tuy nhiên S.O thật hay giả đều có giá trị như nhau trong cân bằng phương trình phản ứng oxy hoá khử."])

# ---------- 2. Phương pháp số oxy hoá ----------
bt("Ví dụ (tr. 194–195) — Cân bằng theo phương pháp số oxy hoá",
   "Cân bằng phương trình phản ứng: HClO₃ + P → HCl + H₃PO₄.",
   ["Xác định S.O: HCl⁺⁵O₃ + P⁰ → HCl⁻¹ + H₃P⁺⁵O₄.",
    "Lập phương trình trao đổi electron: 6|P⁰ − 5e → P⁺⁵ ; 5|Cl⁺⁵ + 6e → Cl⁻¹.",
    "Đặt hệ số chính: 5HClO₃ + 6P = 5HCl + 6H₃PO₄.",
    "Kiểm tra số nguyên tử H, O: cần 9 phân tử H₂O tham gia ở vế trái.",
    "Kết quả: 5HClO₃ + 6P + 9H₂O = 5HCl + 6H₃PO₄."])

# ---------- 3. Nửa phản ứng - môi trường acid ----------
bt("Ví dụ (tr. 196–197) — Cân bằng pp nửa phản ứng, môi trường acid",
   "Cân bằng phản ứng có bộ khung ion: Cr₂O₇²⁻(aq) + I⁻(aq) → Cr³⁺(aq) + I₂(r).",
   ["Tách thành 2 nửa phản ứng: Cr₂O₇²⁻ → Cr³⁺ và I⁻ → I₂.",
    "Cân bằng nửa Kh (Cr₂O₇²⁻/Cr³⁺): cân bằng Cr, thêm 7H₂O về phải, thêm 14H⁺ về trái, thêm 6e về trái: "
    "Cr₂O₇²⁻ + 14H⁺ + 6e → 2Cr³⁺ + 7H₂O.",
    "Cân bằng nửa Ox (I⁻/I₂): 2I⁻ → I₂ + 2e; nhân 3: 6I⁻ → 3I₂ + 6e.",
    "Cộng 2 nửa phản ứng (xoá 6e): Cr₂O₇²⁻(aq) + 6I⁻(aq) + 14H⁺(aq) → 2Cr³⁺(aq) + 3I₂(r) + 7H₂O(l).",
    "Phản ứng tổng có H⁺ ⇒ phải tiến hành trong môi trường acid."])

# ---------- 4. Nửa phản ứng - môi trường base ----------
bt("Ví dụ (tr. 197–198) — Cân bằng pp nửa phản ứng, môi trường base",
   "Natri permanganat NaMnO₄ phản ứng với natri oxalat Na₂C₂O₄ trong môi trường NaOH tạo chất rắn MnO₂ và carbonat CO₃²⁻. "
   "Cân bằng bộ khung ion: MnO₄⁻(aq) + C₂O₄²⁻(aq) → MnO₂(r) + CO₃²⁻(aq).",
   ["Cân bằng như môi trường acid: MnO₄⁻ + 4H⁺ + 3e → MnO₂ + 2H₂O (nửa Kh); "
    "C₂O₄²⁻ + 2H₂O → 2CO₃²⁻ + 4H⁺ + 2e (nửa Ox).",
    "Nhân 2 và 3 cho số e bằng nhau rồi cộng: 2MnO₄⁻ + 3C₂O₄²⁻ + 2H₂O → 2MnO₂ + 6CO₃²⁻ + 4H⁺.",
    "Phản ứng sinh H⁺ ⇒ phải tiến hành trong môi trường kiềm: thêm 4OH⁻ vào 2 vế để trung hoà 4H⁺ (4H⁺ + 4OH⁻ = 4H₂O), rút gọn nước.",
    "Phương trình ion cuối cùng: 2MnO₄⁻(aq) + 3C₂O₄²⁻(aq) + 4OH⁻(aq) → 2MnO₂(r) + 6CO₃²⁻(aq) + 2H₂O(l).",
    "Phương trình phân tử (các muối natri trong môi trường NaOH): "
    "2NaMnO₄(aq) + 3Na₂C₂O₄(aq) + 4NaOH(aq) → 2MnO₂(r) + 6Na₂CO₃(aq) + 2H₂O(l)."])

# ---------- 5. Sơ đồ pin ----------
bt("Ví dụ (tr. 202) — Viết nửa phản ứng và sơ đồ pin Galvanic",
   "Trong một ngăn của pin Galvanic, một thanh graphit được nhúng chìm trong dung dịch acid của K₂Cr₂O₇ và Cr(NO₃)₃; "
   "còn trong ngăn kia là thanh thiếc (Sn) trong dung dịch Sn(NO₃)₂. Một cầu muối KNO₃ nối liền 2 ngăn. "
   "Sự đo đạc cho biết cực Sn âm hơn cực graphit. Hãy viết: a) các nửa phản ứng (sau khi đã cân bằng); b) sơ đồ pin.",
   ["a) Anod (xảy ra sự oxy hoá): Sn(r) → Sn²⁺ + 2e.",
    "Cathod (xảy ra sự khử): Cr₂O₇²⁻(aq) + 14H⁺(aq) + 6e → 2Cr³⁺(aq) + 7H₂O(l).",
    "Nhân 3 cho nửa phản ứng oxy hoá để tổng electron cho và nhận bằng nhau, rồi cộng: "
    "3Sn(r) + Cr₂O₇²⁻(aq) + 14H⁺(aq) → 3Sn²⁺(aq) + 2Cr³⁺(aq) + 7H₂O(l).",
    "b) Sơ đồ pin (dạng viết): Sn(r) | Sn²⁺(aq) || H⁺(aq), Cr₂O₇²⁻(aq), Cr³⁺(aq) | Graphit."])

# ---------- 6. Tính E0 chưa biết ----------
bt("Ví dụ (tr. 205–206) — Xác định thế điện cực chuẩn E⁰ chưa biết",
   "Một pin Galvanic có phản ứng tổng: Br₂(aq) + Zn(r) → Zn²⁺(aq) + 2Br⁻(aq), E⁰pin = 1,83 V. "
   "Biết E⁰Zn = −0,76 V, xác định E⁰Br₂?",
   ["E⁰pin > 0, phản ứng đã viết là tự phát (được viết theo chiều tự phát). Chia phản ứng tổng thành 2 nửa phản ứng:",
    "Br₂(aq) + 2e → 2Br⁻(aq) (cathod), E⁰ chưa biết = E⁰Br₂ = ? V.",
    "Zn(r) → Zn²⁺(aq) + 2e (anod), −E⁰Zn = +0,76 V.",
    "E⁰pin = E⁰catod − E⁰anod = E⁰Br₂ − E⁰Zn ⇒ E⁰Br₂ = E⁰pin + E⁰Zn = 1,83 V + (−0,76 V) = 1,07 V.",
    "Nhắc lại: E⁰ quy ước tính theo nửa phản ứng khử; nếu đổi chiều thì đổi dấu E⁰. "
    "Vậy cho sự oxy hoá 2Br⁻(aq) → Br₂(aq) + 2e là −E⁰Br₂ = −1,07 V."])

# ---------- 7. Ag/Sn ----------
bt("Ví dụ (tr. 209) — Chọn 2 nửa phản ứng, viết phản ứng tự phát",
   "Chọn 2 nửa phản ứng bất kỳ (nửa ở phía trên và nửa ở phía dưới bảng 10.1): "
   "(1) Ag⁺(aq) + e → Ag(r), E⁰₁ = 0,80 V; (2) Sn²⁺(aq) + 2e → Sn(r), E⁰₂ = −0,14 V. "
   "Hãy viết phản ứng tự phát ở điều kiện chuẩn và tìm E⁰pin khi nối 2 nửa phản ứng.",
   ["Chất Ox mạnh hơn là Ag⁺(aq) (so với Sn²⁺) và chất Kh mạnh hơn là Sn(r) (so với Ag(r)), "
    "vì vậy phải đổi chiều phản ứng (2), và nhân nửa phản ứng (1) với 2 để số electron cho bằng số nhận.",
    "2Ag⁺(aq) + 2e → 2Ag(r), E⁰₁ = 0,80 V; Sn(r) → Sn²⁺(aq) + 2e, −E⁰₂ = 0,14 V.",
    "Phản ứng tổng: 2Ag⁺(aq) + Sn(r) → 2Ag(r) + Sn²⁺(aq), E⁰pin = 0,94 V > 0 (tự phát theo chiều viết).",
    "Chú ý quan trọng: nửa phản ứng (1) được nhân lên 2 lần nhưng E⁰₁ vẫn là 0,80 V — "
    "thay đổi hệ số của phản ứng KHÔNG làm thay đổi giá trị E⁰, vì điện thế là tỉ lệ giữa năng lượng và điện tích "
    "(E⁰ là đại lượng cường độ, không phụ thuộc lượng chất)."])

# ---------- 8. NO3-/N2H5+ ----------
bt("Ví dụ (tr. 210) — Ghép 2 nửa phản ứng phức tạp hơn",
   "Viết phản ứng Ox-Kh theo chiều tự phát và xác định E⁰pin khi nối ghép 2 nửa phản ứng sau: "
   "(1) NO₃⁻(aq) + 4H⁺(aq) + 3e → NO(k) + 2H₂O(l), E⁰₁ = 0,96 V; "
   "(2) N₂(k) + 5H⁺(aq) + 4e → N₂H₅⁺(aq), E⁰₂ = −0,23 V.",
   ["Phải đổi chiều nửa phản ứng (2); nhân nửa phản ứng (1) với 4 và nửa phản ứng (2) với 3 "
    "để số electron cho và nhận bằng nhau (12e); xoá bỏ các cấu tử giống nhau (H⁺, e) ở cả 2 vế.",
    "4NO₃⁻(aq) + 16H⁺(aq) + 12e → 4NO(k) + 8H₂O(l), E⁰₁ = 0,96 V.",
    "3N₂H₅⁺(aq) → 3N₂(k) + 15H⁺(aq) + 12e, −E⁰₂ = 0,23 V.",
    "Phản ứng tổng: 4NO₃⁻(aq) + 3N₂H₅⁺(aq) + H⁺(aq) → 3N₂(k) + 4NO(k) + 8H₂O(l), E⁰pin = 1,19 V.",
    "E⁰pin > 0 nên phản ứng viết đúng theo chiều tự phát; khả năng oxy hoá NO₃⁻ > N₂ và khả năng khử N₂H₅⁺ > NO."])

# ---------- 9. Day kim loai ----------
bt("Ví dụ (tr. 210) — Dãy hoạt động kim loại: kim loại quý và acid",
   "Vì sao nhóm kim loại quý Cu, Ag, Au… không khử được H⁺ từ acid, còn Fe lại “đẩy” được H₂ từ acid?",
   ["Lấy phản ứng hydro chuẩn (1): 2H⁺(aq) + 2e → H₂(k), E⁰₁ = 0,00 V.",
    "Với Ag: (2) 2Ag(r) → 2Ag⁺(aq) + 2e, −E⁰₂ = −0,80 V. Cộng (1) + (2): "
    "2Ag(r) + 2H⁺(aq) → 2Ag⁺(aq) + H₂(k) có E⁰pin = −0,80 V < 0 ⇒ phản ứng không xảy ra.",
    "Với Fe: (3) Fe(r) → Fe²⁺(aq) + 2e, −E⁰₃ = 0,44 V. Cộng (1) + (3): "
    "Fe(r) + 2H⁺(aq) → H₂(k) + Fe²⁺(aq) có E⁰pin = 0,44 V > 0 ⇒ phản ứng tự phát.",
    "Kim loại càng nằm thấp hơn nửa phản ứng hydro chuẩn thì E⁰pin càng dương và được gọi là kim loại hoạt động hơn."])

# ---------- 10. Na/nuoc, Zn day Fe ----------
bt("Ví dụ (tr. 211) — Đẩy H₂ từ nước và đẩy kim loại khỏi dung dịch",
   "a) Kim loại hoạt động đủ để đẩy H₂ từ H₂O phải nằm dưới nửa phản ứng của nước — xét với kim loại Na. "
   "b) Kim loại nằm thấp hơn (phía dưới bảng) sẽ khử được ion của kim loại nằm cao hơn (khả năng đẩy kim loại khỏi dung dịch) — xét Zn với Fe²⁺.",
   ["a) (4) 2H₂O(l) + 2e → H₂(k) + 2OH⁻(aq), E⁰₄ = −0,83 V; (5) 2Na(r) → 2Na⁺(aq) + 2e, −E⁰₅ = 2,71 V.",
    "Phản ứng tổng (4) + (5): 2Na(r) + 2H₂O(l) → 2Na⁺(aq) + 2OH⁻(aq) + H₂(k), E⁰pin = 1,88 V — tự phát mạnh.",
    "b) Fe²⁺(aq) + 2e → Fe(r), E⁰ = −0,44 V; Zn(r) → Zn²⁺(aq) + 2e, −E⁰ = 0,76 V.",
    "Phản ứng tổng: Fe²⁺(aq) + Zn(r) → Fe(r) + Zn²⁺(aq), E⁰pin = 0,32 V > 0 ⇒ Zn đẩy Fe khỏi dung dịch."])

# ---------- 11. Bai tap van dung: tinh K va dG ----------
bt("Bài tập vận dụng (tr. 213–214) — Tính K và ΔG⁰ của phản ứng đẩy bạc",
   "Chì hoạt động hơn bạc nên nó có thể “đẩy” được bạc khỏi dung dịch. Theo đó, Ag được xem là sản phẩm phụ nhưng rất có giá trị "
   "trong quá trình tách Pb khỏi quặng của nó. Hãy tính K và ΔG⁰ ở 25°C cho phản ứng vừa mô tả.",
   ["Tra bảng 10.1: (1) Ag⁺(aq) + e → Ag(r), E⁰₁ = 0,80 V; (2) Pb²⁺(aq) + 2e → Pb(r), E⁰₂ = −0,13 V.",
    "Đổi chiều (2) để phản ứng tổng tự phát, nhân (1) với 2 để cân bằng electron: "
    "2Ag⁺(aq) + 2e → 2Ag(r), E⁰₁ = 0,80 V; Pb(r) → Pb²⁺(aq) + 2e, −E⁰₂ = 0,13 V.",
    "Phản ứng tổng: Pb(r) + 2Ag⁺(aq) → 2Ag(r) + Pb²⁺(aq), E⁰pin = 0,93 V; số electron trao đổi n = 2.",
    "Áp dụng lg K = nE⁰pin/0,0592: lg K = (0,93 × 2)/0,0592 = 31,42 ⇒ K = 2,6·10³¹ = [Pb²⁺]/[Ag⁺]².",
    "ΔG⁰ = −nF·E⁰pin = −2 mol e × 96,5 kJ/V.mol e × 0,93 V = −1,8·10² kJ."])

# ---------- 12. Vi du 1: phuong trinh Nernst ----------
bt("Ví dụ 1 (tr. 215–216) — Viết phương trình Nernst cho thế điện cực",
   "Viết phương trình Nernst cho thế điện cực của các nửa phản ứng sau (ở 25°C).",
   ["(1) Zn²⁺(aq) + 2e ⇌ Zn(r), E⁰ = −0,76 V: E = −0,76 − (0,0592/2)·lg(1/[Zn²⁺]). "
    "Không có số hạng kèm nguyên tố Zn vì nó là chất rắn tinh khiết.",
    "(2) Fe³⁺(aq) + e ⇌ Fe²⁺(aq), E⁰ = +0,77 V: E = +0,77 − (0,0592/1)·lg([Fe²⁺]/[Fe³⁺]). "
    "Nếu viết 5Fe³⁺ + 5e ⇌ 5Fe²⁺ thì E = +0,77 − (0,0592/5)·lg([Fe²⁺]⁵/[Fe³⁺]⁵), rút gọn về cùng biểu thức như trên.",
    "(3) 2H⁺(aq) + 2e ⇌ H₂(k), E⁰ = 0,00 V: E = 0,00 − (0,0592/2)·lg(P(H₂)/[H⁺]²), với P(H₂) là áp suất riêng phần hydro (atm).",
    "(4) MnO₄⁻(aq) + 8H⁺(aq) + 5e ⇌ Mn²⁺(aq) + 4H₂O(l), E⁰ = +1,51 V: "
    "E = +1,51 − (0,0592/5)·lg([Mn²⁺]/([MnO₄⁻]·[H⁺]⁸)). Thế điện cực phụ thuộc cả ion mangan lẫn pH; H₂O là dung môi nên không xuất hiện.",
    "(5) AgCl(r) + e ⇌ Ag(r) + Cl⁻(aq), E⁰ = +0,22 V: E = +0,22 − (0,0592/1)·lg[Cl⁻]. "
    "Thế điện cực không phụ thuộc khối lượng AgCl, miễn là luôn còn một ít AgCl rắn để giữ dung dịch bão hoà."])

# ---------- 13. Vi du 2: E0 ket tua / phuc ----------
bt("Ví dụ 2 (tr. 216–217) — Tìm E⁰ của hệ kết tủa hay tạo phức",
   "a) Ag⁺(aq) + e ⇌ Ag(r), E⁰Ag = +0,80 V;  b) AgCl(r) + e ⇌ Ag(r) + Cl⁻(aq), E⁰AgCl = ?;  "
   "c) Ag(S₂O₃)₂³⁻ + e ⇌ Ag(r) + 2S₂O₃²⁻, E⁰ = ?  "
   "Cho biết T⁰AgCl = 1,82·10⁻¹⁰ và hằng số tạo phức tổng của Ag(S₂O₃)₂³⁻ là β₂ = k₁·k₂ = (3,8·10⁸)·(1,2·10²) = 4,6·10¹⁰.",
   ["Đối với a): E = E⁰Ag − (0,0592/1)·lg(1/[Ag⁺]). Nếu trong hệ chứa AgCl thì [Ag⁺] = T⁰AgCl/[Cl⁻], nên "
    "E = E⁰Ag + 0,0592·lg T⁰AgCl − 0,0592·lg[Cl⁻].",
    "Theo định nghĩa, thế điện cực chuẩn của hệ b) là thế khi [Cl⁻] = 1,00 M: "
    "E⁰AgCl = 0,80 + 0,0592·lg(1,82·10⁻¹⁰) − 0,0592·lg 1,00 = 0,80 + (−0,58) − 0,00 = +0,22 V.",
    "Vậy nếu trong hệ a) có thêm Cl⁻ để tạo kết tủa AgCl thì ta tính được E⁰ của hệ b) khi biết T⁰AgCl.",
    "Thay vì Cl⁻, nếu trong a) lại có mặt S₂O₃²⁻ để tạo phức, bằng cách tương tự: "
    "E⁰Ag(S₂O₃)₂³⁻ = E⁰Ag − 0,0592·lg β₂ = 0,80 − 0,0592·lg(4,6·10¹⁰) = +0,17 V."])

# ---------- 14. Vi du 3: E0 gia dinh ----------
bt("Ví dụ 3 (tr. 217) — E⁰ giả định của Br₂",
   "Cho Br₂(aq) + 2e ⇌ 2Br⁻(aq), E⁰₁ = +1,09 V và Br₂(l) + 2e ⇌ 2Br⁻(aq), E⁰₂ = +1,07 V. Vì sao Br₂ lại có 2 thế điện cực chuẩn?",
   ["Thế điện cực chuẩn E⁰₂ áp dụng cho dung dịch bão hoà Br₂ trong nước (có Br₂ lỏng); giá trị 1,07 V không áp dụng được "
    "cho dung dịch chưa bão hoà. Dư brom nguyên tố lỏng thì điện thế của dung dịch KBr 0,0100M bão hoà Br₂ là: "
    "E = 1,07 − (0,0592/2)·lg[Br⁻]² = 1,07 − (0,0592/2)·lg(0,0100)² = 1,19 V.",
    "E⁰₁ đối với Br₂ tan trong nước là thế điện cực chuẩn GIẢ ĐỊNH, vì độ tan của Br₂ ở 25°C chỉ là 0,18 M "
    "(điều kiện chuẩn đòi [Br₂] = 1M không đạt được bằng thực nghiệm); nồng độ bão hoà 0,18M được “giả định” là nồng độ chuẩn.",
    "Dù vậy E⁰₁ vẫn cho phép tính thế của dung dịch Br₂ chưa bão hoà. Với dung dịch gồm KBr 0,0100M và Br₂ 0,0010M: "
    "E = 1,09 − (0,0592/2)·lg([Br⁻]²/[Br₂]) = 1,09 − (0,0592/2)·lg((0,0100)²/0,0010) = 1,12 V."])

# ---------- 15. Vi du 4: tinh Epin ----------
bt("Ví dụ 4 (tr. 217–218) — Xác định E_pin và viết sơ đồ pin (AgCl/Ag và hydro)",
   "Xác định E_pin và viết sơ đồ của pin gồm điện cực bạc nhúng trong dung dịch HCl 0,0200M có kết tủa AgCl, "
   "và điện cực hydro với áp suất khí riêng phần 0,800 atm nhúng trong dung dịch HCl 0,0200M.",
   ["Các nửa phản ứng ở điều kiện chuẩn (bảng 10.1): AgCl(r) + e ⇌ Ag(r) + Cl⁻(aq), E⁰AgCl = 0,22 V; "
    "2H⁺(aq) + 2e ⇌ H₂(k), E⁰H₂ = 0,00 V.",
    "Ở điều kiện thực tế (không chuẩn): E(AgCl) = 0,22 − (0,0592/1)·lg(0,0200) = 0,32 V; "
    "E(H₂) = 0,00 − (0,0592/2)·lg(0,800/(0,0200)²) = −0,10 V.",
    "Viết phản ứng theo chiều tự phát sau khi cân bằng electron: 2AgCl(r) + 2e ⇌ 2Ag(r) + 2Cl⁻(aq), E = +0,32 V (cathod); "
    "H₂(k) ⇌ 2H⁺(aq) + 2e, −E = +0,10 V (anod).",
    "Phản ứng tổng: 2AgCl(r) + H₂(k) ⇌ 2Ag(r) + 2Cl⁻(aq) + 2H⁺(aq), E_pin = +0,42 V.",
    "Sơ đồ pin: Pt | H₂(k, 0.800 atm) | HCl (0.0200M) || HCl (0.0200M) | AgCl (ddbh) | Ag(r) — anod bên trái, cathod bên phải.",
    "Lưu ý: trong thực tế người ta bố trí pin này không cần 2 ngăn (không cần cầu muối), vì H₂ phân tử hầu như không phản ứng "
    "trực tiếp với Ag⁺ ở nồng độ rất nhỏ trong dung dịch, và nồng độ HCl đều bằng 0,0200 M."])

# ---------- 16. Vi du 5: tinh Epin pin U-Fe ----------
bt("Ví dụ 5 (tr. 218–219) — Tính E_pin và viết các nửa phản ứng của pin",
   "Tính E_pin và viết các nửa phản ứng Ox-Kh của pin sau: "
   "Pt | UO₂²⁺(0.0150M), U⁴⁺(0.200M), H⁺(0.0300M) || Fe²⁺(0.0100M), Fe³⁺(0.0250M) | Pt.",
   ["Các nửa phản ứng: Fe³⁺(aq) + 1e ⇌ Fe²⁺(aq), E⁰ = +0,77 V; "
    "UO₂²⁺(aq) + 4H⁺(aq) + 2e ⇌ U⁴⁺(aq) + 2H₂O(l), E⁰ = +0,33 V.",
    "E(cathod) = 0,77 − (0,0592/1)·lg([Fe²⁺]/[Fe³⁺]) = 0,77 − 0,0592·lg(0,0100/0,0250) = 0,79 V.",
    "E(anod) = 0,33 − (0,0592/2)·lg([U⁴⁺]/([UO₂²⁺]·[H⁺]⁴)) = 0,33 − (0,0592/2)·lg(0,200/(0,0150·(0,0300)⁴)) = 0,12 V.",
    "E_pin = 0,79 − 0,12 = 0,67 V.",
    "Phản ứng Ox-Kh theo chiều tự phát: 2Fe³⁺(aq) + U⁴⁺(aq) + 2H₂O(l) → 2Fe²⁺(aq) + UO₂²⁺(aq) + 4H⁺(aq)."])

# ---------- 17. Nernst cho pin kem-dong ----------
bt("Ví dụ (tr. 219–220) — Quan hệ giữa E_pin và Q ở pin Kẽm-Đồng",
   "Cho pin kẽm-đồng: Zn(r) + Cu²⁺(aq) → Zn²⁺(aq) + Cu(r), Q = [Zn²⁺]/[Cu²⁺]. "
   "Giả sử ta bắt đầu cho pin hoạt động ở [Zn²⁺] = 1,0·10⁻⁴ M và [Cu²⁺] = 1 M. Biện luận chiều biến thiên của E_pin.",
   ["Q = 1,0·10⁻⁴ < 1 ⇒ E_pin = E⁰pin − (0,0592/2)·lg([Zn²⁺]/[Cu²⁺]) = 1,10 − (0,0592/2)·lg(1,0·10⁻⁴/1,0) = 1,22 V > 0, khi đó Q/K < 1.",
    "Khi pin hoạt động, [Zn²⁺] tăng (điện cực Zn tan ra) và [Cu²⁺] giảm (Cu lắng đọng) ⇒ Q lớn dần, E_pin nhỏ dần.",
    "Vào thời điểm [Zn²⁺] = [Cu²⁺] thì Q = 1, dẫn đến E_pin = E⁰pin = 1,10 V (điều kiện chuẩn).",
    "Cuối cùng khi Q = K thì E_pin = 0: pin đạt trạng thái cân bằng, không còn năng lượng tự do — pin “chết”."])

# ---------- 18. Pin nong do Cu ----------
bt("Ví dụ (tr. 220–221) — Pin nồng độ Cu²⁺/Cu",
   "Xét pin có sơ đồ: Cu(r) | Cu²⁺(aq; 0,10M) || Cu²⁺(aq; 1,00M) | Cu(r). "
   "Viết các nửa phản ứng, phản ứng tổng và tính E_pin.",
   ["Anod (dung dịch loãng): Cu(r) → Cu²⁺(aq; 0,10M) + 2e, −E⁰Cu = −0,34 V. "
    "Cathod (dung dịch đặc): Cu²⁺(aq; 1,00M) + 2e → Cu(r), E⁰Cu = +0,34 V. E⁰pin = 0.",
    "Phản ứng tổng: Cu²⁺(aq; 1,00M) → Cu²⁺(aq; 0,10M).",
    "E_pin = 0 − (0,0592/2)·lg([Cu²⁺]loãng/[Cu²⁺]đặc) = −(0,0592/2)·lg(0,10/1,00) = +0,0296 V.",
    "E_pin của pin nồng độ phụ thuộc hoàn toàn vào tỉ số nồng độ, vì E⁰pin = 0.",
    "Luôn nhớ: dung dịch nồng độ loãng xảy ra sự oxy hoá và là anod (bên trái); dung dịch đặc xảy ra sự khử và là cathod (bên phải)."])

# ---------- 19. Do pH ----------
bt("Ví dụ (tr. 222) — Pin nồng độ để đo pH",
   "Giả sử tạo ra 1 pin nồng độ dựa trên nửa phản ứng H₂/H⁺, trong đó cathod là điện cực hydro chuẩn và anod là "
   "nửa pin tương tự trừ [H⁺] chưa biết trong dung dịch. Chứng minh rằng đo E_pin sẽ tìm được pH.",
   ["Anod: H₂(k; 1 atm) → 2H⁺(aq, chưa biết) + 2e. Cathod: 2H⁺(aq, 1M) + 2e → H₂(k, 1 atm).",
    "Phản ứng tổng: 2H⁺(aq, 1M) → 2H⁺(aq, chưa biết), E⁰pin = 0.",
    "Nernst: E_pin = 0 − (0,0592/2)·lg([H⁺]chưa biết²/[H⁺]chuẩn²(=1M)) = −0,0592·lg[H⁺]chưa biết.",
    "Vì pH = −lg[H⁺], nên E_pin = 0,0592·pH ⇒ đo E_pin tìm được pH.",
    "Trong phép đo pH thông thường dùng máy đo pH: điện cực chỉ thị là điện cực màng thuỷ tinh "
    "(chứa nửa phản ứng Ag/AgCl ngâm trong dung dịch HCl ổn định, thường 1,000M) và điện cực đối chiếu calomel "
    "(dây Pt nhúng trong Hg₂Cl₂ (calomel), Hg(l) và dung dịch KCl bão hoà)."]
   )

# ---------- 20. Dien phân muoi nong chay ----------
bt("Ví dụ (tr. 229–230) — Điện phân muối nóng chảy",
   "a) Dự đoán sản phẩm điện phân CaCl₂ nóng chảy (điểm nóng chảy 782°C). "
   "b) Nếu dung dịch điện phân là hỗn hợp muối nóng chảy NaBr và MgCl₂ thì sản phẩm là gì?",
   ["a) Anod (oxy hoá): 2Cl⁻(l) → Cl₂(k) + 2e; cathod (khử): Ca²⁺(l) + 2e → Ca(r).",
    "Phản ứng tổng trong pin điện phân: Ca²⁺(l) + 2Cl⁻(l) → Ca(r) + Cl₂(k). "
    "Theo cách tương tự, người ta chế tạo các kim loại hoạt động như Na, Mg, Al và các halogen Cl₂, Br₂.",
    "b) Các tác nhân oxy hoá: Na⁺, Mg²⁺; các tác nhân khử: Br⁻, Cl⁻.",
    "Mg nằm bên phải Na ở chu kỳ 3 nên có năng lượng ion hoá I cao hơn Na ⇒ Mg²⁺ hấp dẫn electron mạnh hơn và dễ bị khử hơn: "
    "Mg²⁺(l) + 2e → Mg(r) (cathod, khử).",
    "Br nằm dưới Cl ở nhóm VIIA nên ái lực electron E nhỏ hơn ⇒ Br⁻ dễ bị oxy hoá: 2Br⁻(l) → Br₂(k) + 2e (anod, oxy hoá).",
    "Phản ứng tổng: Mg²⁺(l) + 2Br⁻(l) → Mg(r) + Br₂(k)."])

# ---------- 21. Dien phan dung dich nuoc / qua the ----------
bt("Ví dụ (tr. 231) — Điện phân dung dịch nước và hiện tượng quá thế",
   "a) Khi điện phân dung dịch KI thì điều gì sẽ xảy ra ngay tức thời ở mỗi điện cực? "
   "b) Vì sao có thể sản xuất Cl₂ từ dung dịch NaCl đậm đặc nhờ hiện tượng quá thế ~0,6V?",
   ["a) Cathod — so sánh tác nhân oxy hoá: K⁺(aq) + e → K(r), E⁰ = −2,93 V; 2H₂O(l) + 2e → H₂(k) + 2OH⁻(aq), E = −0,42 V. "
    "Thế của H₂O ít âm hơn nên nó bị khử (chứ không phải K⁺) tạo ra H₂ ở cathod.",
    "Anod — so sánh tác nhân khử: 2I⁻(aq) → I₂(r) + 2e, −E⁰ = −0,53 V; 2H₂O(l) → O₂(k) + 4H⁺(aq) + 4e, −E = −0,82 V. "
    "Thế của I⁻ ít âm hơn nên I⁻ bị oxy hoá (chứ không phải H₂O) tạo ra I₂ ở anod.",
    "b) Cathod: Na⁺(aq) + e → Na(r), E⁰ = −2,71 V; H₂O(l) + 2e → H₂(k) + 2OH⁻(aq), E = −0,42 V (≈ −1 V nếu tính cả quá thế). "
    "Kể cả quá thế thì H₂O vẫn bị khử và tạo ra H₂ ở cathod.",
    "Anod: 2H₂O(l) → O₂(k) + 4H⁺(aq) + 4e, −E = −0,82 V (≈ −1,42 V nếu tính cả quá thế 0,6 V); "
    "2Cl⁻(aq) → Cl₂(k) + 2e, −E⁰ = −1,36 V.",
    "Do quá thế 0,6 V nên thế cần thiết để tạo ra O₂ âm hơn một chút so với Cl₂, vì vậy Cl₂ được giải phóng (chứ không phải O₂)."])

# ---------- 22. Faraday ----------
bt("Ví dụ (tr. 233) — Định luật Faraday: điện tích và thời gian",
   "Cần bao nhiêu điện tích để tạo ra 4,0 g Cl₂(k) từ phản ứng điện phân dung dịch NaCl? "
   "Xa hơn, mất bao nhiêu lâu để tạo ra lượng Cl₂ này nếu nguồn ngoài cung cấp dòng điện 12 A?",
   ["Viết nửa phản ứng: 2Cl⁻(aq) → Cl₂(k) + 2e. Mất 2 mol e để tạo 1 mol Cl₂(k).",
    "Điện tích (C) = 4,0 g Cl₂ × (1 mol Cl₂/70,79 g Cl₂) × (2 mol e/1 mol Cl₂) × (9,65·10⁴ C/1 mol e) = 1,1·10⁴ C.",
    "Thời gian (s) = điện tích/cường độ dòng = 1,1·10⁴ C × (1 s/12 C) = 9,2·10² s ≈ 15 phút."])

# ---------- 23. Nang luong hoa sinh ----------
bt("Ví dụ (tr. 234) — Năng lượng liên kết thành thế điện hoá (chuỗi hô hấp)",
   "Tại màng trong ty thể, NADH chuyển 2e tới chuỗi vận chuyển electron và cuối cùng khử O₂ tới H₂O. "
   "Cho: NADH(aq) + H⁺(aq) → NAD⁺(aq) + 2H⁺(aq) + 2e, −E⁰′ = 0,32 V; "
   "1/2O₂(aq) + 2e + 2H⁺(aq) → H₂O(l), E⁰′ = 0,82 V. Tính năng lượng tự do Gibbs tương ứng.",
   ["Phản ứng tổng: NADH(aq) + H⁺(aq) + 1/2O₂(aq) → NAD⁺(aq) + H₂O(l), E⁰′toàn bộ = 1,14 V.",
    "Ký hiệu E⁰′ dùng cho các hệ thống sinh học vì trạng thái chuẩn có tính đến pH = 7, [H⁺] = 1,0·10⁻⁷.",
    "Khi 1 mol NADH đi vào chuỗi vận chuyển electron: ΔG⁰′ = −n·F·E⁰′ = −2 mol e × 96,5 kJ/V.mol e × 1,14 V = −220 kJ/mol NADH."])

make_pdf(B, "F:/repo/uni/bai-tap-chuong/Chuong-10.pdf", "Chương 10 — Phản ứng oxy hoá khử và điện hóa")
print("done Chuong-10.pdf")
