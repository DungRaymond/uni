from render import make_pdf

B = []
def add(kind, text): B.append((kind, text))

add("title", "CHƯƠNG 8 — DUNG DỊCH")
add("subtitle", "Giáo trình Hóa Đại cương – Vô cơ, Tập 2 (Lê Thành Phước)")
add("subtitle", "Các bài tập vận dụng (kèm lời giải)")
add("gap", "")

def bt(label, de, giai):
    add("label", label)
    add("body", de)
    add("label", "Giải:")
    for g in giai: add("sol", g)
    add("gap", "")

bt("Bài tập vận dụng (tr. 89) — Điểm đông đặc của nước đá",
   "Nếu tăng áp suất lên 1 atm thì điểm đông đặc của nước lỏng (điểm nóng chảy của nước đá) thay đổi thế nào? "
   "Biết: ở 0°C (T = 273,16 K), ΔH = 1440 cal/mol; thể tích mol của nước = 18,018 và của nước đá = 19,651 cm³/mol.",
   ["ΔV = 18,018 − 19,651 = −1,633 cm³/mol;  ΔH = 1440 × 4,184 = 6025 J/mol.",
    "Theo Clapeyron: ΔT/ΔP = T·ΔV/ΔH.",
    "ΔT/ΔP = 273,16 × (−1,633) / 6025 × (1,013×10⁶) ≈ −0,0075 °C/atm.",
    "Vậy tăng 1 atm thì điểm đông đặc GIẢM khoảng 0,0075°C."])

bt("Bài tập vận dụng (tr. 97) — Dung môi / chất tan nào tan nhiều hơn?",
   "a. NaCl tan trong methanol (CH₃OH) hay propanol (CH₃CH₂CH₂OH)?  "
   "b. Ethylenglycol (HOCH₂CH₂OH) tan trong nước hay hexan?  "
   "c. Diethyl ether (CH₃CH₂OCH₂CH₃) tan trong ethanol hay nước?  "
   "d. 1,4-butandiol hay butanol tan nhiều hơn trong nước?  "
   "e. CHCl₃ hay CCl₄ tan nhiều hơn trong nước?",
   ["a. Methanol — lực ion–lưỡng cực mạnh hơn (phân cực lớn hơn propanol).",
    "b. Nước — tạo được nhiều liên kết hydro với hai nhóm –OH.",
    "c. Ethanol — cùng độ phân cực, thay thế tốt lực khuếch tán.",
    "d. 1,4-butandiol — hai nhóm –OH tạo nhiều liên kết hydro hơn butanol.",
    "e. CCl₄ không phân cực nên bị nước đẩy mạnh hơn; CHCl₃ phân cực nên tan khá hơn."])

bt("Bài tập vận dụng (tr. 106) — Độ tan CO₂ (định luật Henry)",
   "Trong nhà máy sản xuất đồ uống có gas, người ta nạp CO₂ vào chai nước ngọt dưới áp suất riêng phần CO₂ = 4 atm. "
   "Tính độ tan của CO₂, biết hằng số Henry của CO₂ trong nước ở 25°C là kH = 3·10⁻² mol/L.atm.",
   ["S = kH · P = (3×10⁻² mol/L.atm) × 4 atm = 0,1 mol/L."])

bt("Bài tập vận dụng 1 (tr. 108) — Độ hạ áp suất hơi (Raoult 1)",
   "Tính độ hạ áp suất hơi ΔP của dung dịch 10 mL glycerol (C₃H₈O₃) hòa tan trong 500 mL nước ở 50°C. "
   "Ở nhiệt độ này áp suất hơi bão hòa của nước nguyên chất là 92,5 mmHg; khối lượng riêng nước 0,988 g/mL, glycerol 1,26 g/mL.",
   ["n(glycerol) = 10 × 1,26 / 92,09 = 0,137 mol.",
    "n(H₂O) = 500 × 0,988 / 18,02 = 27,4 mol.",
    "Xct = 0,137 / (0,137 + 27,4) = 0,00498.",
    "ΔP = Xct · P°dm = 0,00498 × 92,5 = 0,461 mmHg."])

bt("Bài tập vận dụng 2 (tr. 108) — Độ hạ áp suất hơi",
   "Tính độ hạ áp suất hơi khi hòa tan 2,00 g aspirin (M = 180,16 g/mol) trong 50 g methanol (M = 32) ở 21,2°C. "
   "Methanol nguyên chất ở nhiệt độ này có áp suất hơi bão hòa 101 mmHg.",
   ["ΔP = Xct · P°dm = [ (2,00/180,16) / (2,00/180,16 + 50,0/32,0) ] × 101 = 0,713 mmHg."])

bt("Bài tập vận dụng 1 (tr. 112) — Sôi/đông đặc dung dịch glycol etylen",
   "Trong 4450 g nước có chứa 1 kg chất chống đông glucol etylen (C₂H₆O₂). Cho biết nhiệt độ sôi và nhiệt độ đông đặc của dung dịch này?",
   ["n(C₂H₆O₂) = 1000 / 62,07 = 16,1 mol.",
    "Nồng độ molan m = 16,1 / 4,450 = 3,62 m.",
    "Δts = Ks·m = 0,512 × 3,62 = 1,85°C → ts(dd) = 100 + 1,85 = 101,85°C.",
    "Δtd = Kd·m = 1,86 × 3,62 = 6,73°C → td(dd) = 0 − 6,73 = −6,73°C."])

bt("Bài tập vận dụng 2 (tr. 112) — Khối lượng phân tử sacarose",
   "Dung dịch chứa 10 g sacarose trong 100 g nước có nhiệt độ sôi là 100,149°C. Tính khối lượng phân tử của sacarose.",
   ["Δts = Ks · (1000·W₂)/(M₂·W₁) ⇒ M₂ = Ks · (1000·W₂)/(W₁·Δts).",
    "M₂ = 0,51 × (1000 × 10) / (100 × (100,149 − 100)) = 342 g/mol."])

bt("Bài tập vận dụng 1 (tr. 118) — Áp suất thẩm thấu dung dịch glucose",
   "Vì sao dung dịch glucose C₆H₁₂O₆ (M = 180) dùng truyền tĩnh mạch lượng lớn phải có nồng độ 5% trong nước?",
   ["π = (n/V)RT. Với 5 g/100 mL, d ≈ 1,0 g/mL, T = 37°C = 310 K.",
    "π = (5/180) × (1000/100) × 0,082 × 310 = 7,06 atm.",
    "π ≈ 7 atm ⇒ đẳng trương với máu (7,0–7,5 atm), nên truyền an toàn."])

bt("Bài tập vận dụng 2 (tr. 118) — Phân tử lượng pepsin",
   "Pepsin là enzym phân giải protein trong ống tiêu hóa. 0,500 g pepsin tinh chế trong 30,0 mL dung dịch nước có áp suất thẩm thấu 8,92 mmHg ở 27,0°C. Tính phân tử lượng của pepsin.",
   ["n = πV/RT = (8,92/760 × 0,0300) / (0,082 × 300) = 1,43×10⁻⁵ mol.",
    "M = 0,500 g / 1,43×10⁻⁵ mol = 3,5×10⁴ g/mol (≈ 35000 đvC)."])

bt("Bài tập vận dụng (tr. 121) — Acid lactic trong sữa chua",
   "Acid lactic C₂H₄(OH)COOH là acid yếu đơn chức, cũng là chất điện ly yếu. Nhiệt độ đông đặc của dung dịch acid lactic 0,0100 m trong nước là −0,0206°C. "
   "a. Tính hệ số i của dung dịch.  b. Tính % số phân tử acid đã ion hóa.",
   ["a. m(hiệu dụng) = Δtd/Kd = 0,0206 / 1,86 = 0,0111 m ⇒ i = 0,0111 / 0,0100 = 1,11.",
    "b. % ion hóa = (i − 1) × 100% = 11%."])

make_pdf(B, "F:/repo/uni/bai-tap-chuong/Chuong-8.pdf", "Chương 8 — Dung dịch")
print("done Chuong-8.pdf")
