from render import make_pdf

B = []
def add(kind, text): B.append((kind, text))

add("title", "CHƯƠNG 9 — DUNG DỊCH CHẤT ĐIỆN LY")
add("subtitle", "Giáo trình Hóa Đại cương – Vô cơ, Tập 2 (Lê Thành Phước)")
add("subtitle", "Các ví dụ và bài tập vận dụng (kèm lời giải)")
add("gap", "")

def bt(label, de, giai):
    add("label", label)
    add("body", de)
    add("label", "Giải:")
    for g in giai: add("sol", g)
    add("gap", "")

bt("Ví dụ 9.1 (tr. 126) — Nước khi phân ly hấp thu nhiệt đáng kể",
   "Nước khi phân ly hấp thu nhiệt đáng kể:",
   ["H₂O + H₂O ⇌ H₃O⁺ + OH⁻ ; ΔH = 55,9 kJ.",
    "Vì vậy, khi đun nóng, độ điện ly của nước tăng lên mạnh. Điều đó có ý nghĩa lớn đối với nhiều phản ứng trong dung dịch nước."])

bt("Ví dụ 9.2 (tr. 126) — Muối CoCl₂ và ion hydrat của Co²⁺",
   "CoCl₂ khan nước có màu xanh, là chất điện ly mạnh. Khi điện ly trong nước, ion hydrat của Co²⁺ có màu hồng và trong dung dịch thiết lập cân bằng:",
   ["CoCl₂ + aq ⇌ Co²⁺(aq) + 2Cl⁻(aq)  (xanh → hồng)."])

bt("Ví dụ 9.3 (tr. 128) — Độ dẫn điện đương lượng λ",
   "Độ dẫn điện riêng χ của một dung dịch thuốc nồng độ 0,1N ở 25°C đo được là 0,0293 Ω⁻¹·cm⁻¹. Tính độ dẫn điện đương lượng λ của dung dịch ở nồng độ đó.",
   ["Áp dụng phương trình (9-6): λ = (1000/C)·χ = (1000/0,1) × 0,0293 = 293 cm²·Ω⁻¹/E.",
    "Vậy, độ dẫn điện đương lượng gấp 10.000 lần độ dẫn điện riêng."])

bt("Ví dụ 9.4 (tr. 129) — λ∞ của acid phenolbarbituric (Kohlrausch)",
   "Độ dẫn điện đương lượng của acid phenolbarbituric (HP = C₁₂H₁₂N₂O₃, một thuốc an thần, gây ngủ và giãn cơ vân) ở dung dịch loãng vô tận là bao nhiêu? Biết rằng λ∞(HCl) = 426,2; λ∞(NaP - muối của HP) = 73,5 và λ∞(NaCl) = 126,5 cm²·Ω⁻¹/E.",
   ["Theo định luật Kohlrausch (phương trình 9-8): λ∞(HP) = I°(H⁺) + I°(P⁻).",
    "Mà λ∞(HCl) + λ∞(NaP) − λ∞(NaCl) = I°(H⁺) + I°(Cl⁻) + I°(Na⁺) + I°(P⁻) − I°(Na⁺) − I°(Cl⁻) = I°(H⁺) + I°(P⁻) = λ∞(HP).",
    "Thay số: λ∞(HP) = 426,2 + 73,5 − 126,5 = 373,2 cm²·Ω⁻¹/E."])

bt("Ví dụ 9.5 (tr. 130) — Độ điện ly α của acid acetic",
   "Độ dẫn điện của dung dịch acid acetic loãng vô cùng ở 25°C là λ∞ = 390,2 cm²·Ω⁻¹/E; còn độ dẫn điện của dung dịch acid acetic 6,0·10⁻³M là λ = 21,1 cm²·Ω⁻¹/E. Tính độ điện ly α của acid acetic ở nồng độ đó.",
   ["Thay các dữ liệu vào phương trình (9-7): α = λ/λ∞ = 21,1/390,2 = 0,054 hay 5,4%."])

bt("Ví dụ 9.6 (tr. 131) — Hằng số điện ly K của acid acetic (Ostwald)",
   "Ở ví dụ 9.5 đã tìm được α = 0,054 của acid acetic ở nồng độ 6,0·10⁻³ M. Đưa các trị số này vào biểu thức (9-13) để tính gần đúng hằng số điện ly K cho acid acetic ở 25°C.",
   ["K = α²/(1 − α) × C = 0,054²/(1 − 0,054) × 6·10⁻³ = 1,85·10⁻⁵."])

bt("Ví dụ 9.7 (tr. 135) — Tính lực ion của các dung dịch",
   "Tính lực ion của các dung dịch: a) KCl 0,010M. b) Na₂SO₄ 0,010M. c) MgSO₄ 0,010M. d) Dung dịch chứa cả 3 loại muối trên và acid salicylic 0,010M trong nước.",
   ["Áp dụng phương trình (9-19) I = ½ Σ CᵢZᵢ² cho mỗi trường hợp:",
    "a) I(KCl) = ½[(0,01×1²) + (0,01×1²)] = 0,010.",
    "b) I(Na₂SO₄) = ½[(0,02×1²) + (0,01×2²)] = 0,030.",
    "c) I(MgSO₄) = ½[(0,01×2²) + (0,01×2²)] = 0,040.",
    "d) I(salicylic) = 0,003 (là lực ion của dung dịch acid salicylic 0,010M).",
    "Lực ion của hỗn hợp các chất điện ly là tổng các lực ion thành phần:",
    "I(tổng) = 0,010 + 0,030 + 0,040 + 0,003 = 0,083."])

bt("Ví dụ 9.8 (tr. 137) — Hệ số hoạt độ và hoạt độ của atropin sulfat",
   "Tính hệ số hoạt độ và hoạt độ ion trung bình trong dung dịch nước của thuốc atropin sulfat 0,005M (At = C₁₇H₂₃O₃N·H₂SO₄·H₂O = 694,8, thuốc làm giãn cơ trơn, giãn đồng tử, chống co thắt, cắt cơn hen) và có mặt đồng thời NaCl 0,01M ở 25°C.",
   ["Thuốc At là chất điện ly 1:2 nên Z₍₊₎·Z₍₋₎ = 1 × 2 = 2.",
    "I(At) = ½[(0,005×2×1²) + (0,005×2²)] = 0,015 ; I(NaCl) = ½[(0,01×1²) + (0,01×1²)] = 0,01.",
    "I(tổng) = 0,025.",
    "Áp dụng công thức (9-24): lg f± = −0,51 × 2 × √0,025 ⇒ f± = 0,690.",
    "a(At) = 0,690 × 0,005 = 0,0035. Đây chính là nồng độ hoạt động có hiệu lực của thuốc."])

bt("Ví dụ 9.9 (tr. 138) — Hệ số hoạt độ của Na phenolbarbital",
   "Tính hệ số hoạt độ và hoạt độ trung bình trong dung dịch nước của Na phenolbarbital 0,004M (NaC₁₂H₁₁N₂O₃ = 254,24, thuốc an thần, gây ngủ, giãn cơ) ở 25°C. Dung dịch thuốc đã được pha thêm NaCl để có lực ion 0,09.",
   ["Vì I = 0,09 nên áp dụng công thức (9-28) và thuốc điện ly 1:1 nên Z₍₊₎·Z₍₋₎ = 1 × 1 = 1.",
    "lg f± = −0,51×1×1×√0,09 / (1 + √0,09) ⇒ f± = 0,76.",
    "a(thuốc) = 0,76 × 0,004 = 0,003."])

bt("Ví dụ 9.10 (tr. 139) — Hoạt độ ion trong dung dịch Al₂(SO₄)₃",
   "Tính hệ số hoạt độ và hoạt độ của các ion Al³⁺ và SO₄²⁻ trong dung dịch nước Al₂(SO₄)₃ 0,007M.",
   ["Nhôm sulfat là chất điện ly mạnh điện ly hoàn toàn (α = 1), nên: C(Al³⁺) = 0,007 × 2 = 0,0140 mol/L ; C(SO₄²⁻) = 0,007 × 3 = 0,0210 mol/L.",
    "Theo phương trình (9-19): I = ½[(0,014×3²) + (0,021×2²)] ≈ 0,1.",
    "Tra bảng 9.3 ở lực ion 0,1, được f(Al³⁺) = 0,08 và f(SO₄²⁻) = 0,33, vậy hoạt độ:",
    "a(Al³⁺) = 0,08 × 0,0140 = 0,0011 ; a(SO₄²⁻) = 0,33 × 0,0210 = 0,0069."])

bt("Ví dụ 9.11 (tr. 145) — Các phản ứng minh họa thuyết Lewis",
   "Các phản ứng dưới đây là minh họa cho thuyết Lewis.",
   ["Phản ứng trung hoà: H⁺ + :Ö:H₂ ⇌ H₂O. Vậy, proton (H⁺) là một acid.",
    "Phản ứng giữa các phân tử: BF₃ + NH₃ ⇌ F₃B−NH₃ ; AlCl₃ + :O(CH₃)₂ ⇌ Cl₃Al−O(CH₃)₂.",
    "AlCl₃ + CH₃Cl ⇌ CH₃⁺[AlCl₃]⁻ ; CH₃⁺C₆H₆ (benzen) + [AlCl₃]⁻ ⇌ C₆H₅CH₃ (toluen) + AlCl₃ + HCl.",
    "SO₃ + H₂O ⇌ H₂SO₄ (O=S(OH)₂=O) ; CO₂ + Ca²⁺ ⇌ Ca²⁺[CO₃]²⁻.",
    "Phản ứng kết hợp: BCl₃ + :Cl:⁻ ⇌ BCl₄⁻ ; H⁺ + :NH₃ ⇌ NH₄⁺.",
    "Phản ứng tạo phức trong dung dịch nước: Cu²⁺(aq) + (:NH₃)₄ ⇌ [Cu(NH₃)₄]²⁺ + aq.",
    "Phản ứng thủy phân: Al³⁺ + H₂O ⇌ AlOH²⁺ + H⁺."])

bt("Ví dụ 9.12 (tr. 147) — Tính [OH⁻] từ [H₃O⁺]",
   "Biết nồng độ [H₃O⁺] của một dung dịch bằng 3,0·10⁻⁴M. Tính [OH⁻] và cho biết dung dịch là acid, trung tính hay base?",
   ["[OH⁻] = Kn/[H₃O⁺] = 10⁻¹⁴ / (3,0×10⁻⁴) = 3,3 × 10⁻¹¹ M.",
    "Đây là dung dịch acid vì [H₃O⁺] > [OH⁻]."])

bt("Ví dụ 9.13 (tr. 148) — pH của dung dịch HCl 0,05M",
   "a) Dung dịch HCl 0,05M có nồng độ ion hydro bằng 0,05M. Tính pH của dung dịch. b) Biết hệ số hoạt độ ion trung bình của dung dịch a) là 0,83 ở 25°C. Tính pH của dung dịch. c) Thêm NaCl vào dung dịch a) để dung dịch có lực ion tổng cộng là 0,5. Tính pH của dung dịch, biết rằng hệ số hoạt độ ion trung bình của HCl ở lực ion 0,5 bằng 0,77.",
   ["a) pH = −lg(5·10⁻²) = 1,30.",
    "b) pH = −lg(0,83 × 0,05) = 1,38.",
    "c) pH = −lg(0,77 × 0,05) = 1,41."])

bt("Ví dụ 9.14 (tr. 157) — [H₃O⁺] và pH các dung dịch acid mạnh",
   "Tính [H₃O⁺] và pH các dung dịch: a) HNO₃ 0,015 M ; b) HCl 10⁻⁷M ; c) gồm HNO₃ 0,0100M và HCl 0,0015M.",
   ["a) [HNO₃] >> 1,12·10⁻⁷M nên [H₃O⁺] = Ca = 0,015M và pH = −lg(0,015) = 1,82.",
    "b) [HCl] < 1,12·10⁻⁷M nên phải áp dụng (9-54), tìm được [H₃O⁺] = 1,6·10⁻⁷M và pH = −lg(1,6·10⁻⁷) = 6,80.",
    "c) Vì Ca = 0,0100 + 0,0015 = 0,0115M >> 1,12·10⁻⁷M nên [H₃O⁺] = Ca = 0,0115M và pH = −lg(0,0115) = 1,94."])

bt("Ví dụ 9.15 (tr. 158) — pH các dung dịch base mạnh",
   "Tính pH các dung dịch: a) NaOH 0,5M; b) CsOH 10⁻⁷M và c) gồm NaOH 0,5M và CsOH 0,3M.",
   ["a) Vì Cb >> 1,12·10⁻⁷M nên pH = 14 + lg0,5 = 13,70.",
    "b) Vì Cb < 1,12·10⁻⁷M nên phải áp dụng (9-56), tìm được [OH⁻] = 1,6·10⁻⁷M ⇒ pOH = 6,80 nên pH = 14 − 6,80 = 7,20.",
    "c) Vì Cb = 0,5 + 0,3 = 0,80 >> 1,12·10⁻⁷M, nên pH = 14 + lg0,80 = 13,90."])

bt("Ví dụ 9.16 (tr. 160) — pH của các dung dịch acid yếu",
   "Tính pH của các dung dịch: a) CH₃COOH 0,05M, Ka = 1,8·10⁻⁵; b) acid orthohydroxybenzoic (HOC₆H₄COOH) 0,01M, Ka = 1,06·10⁻³ và c) HCN 1,0·10⁻⁴M, Ka = 6,2·10⁻¹⁰.",
   ["a) Áp dụng công thức (9-61): [H₃O⁺] = √(1,8·10⁻⁵·0,05) = 9,49·10⁻⁴M. Kiểm tra giả thiết 5%: (9,49·10⁻⁴/0,05)×100 = 1,9% << 5%, hoặc Ca/Ka = 2777 >> 400, vậy giả thiết đúng, nên pH = −lg(9,49·10⁻⁴) = 3,02.",
    "b) Áp dụng (9-61): [H₃O⁺] = √(1,06·10⁻³·0,01) = 3,26·10⁻³M. Kiểm tra giả thiết 5%: (3,26·10⁻³/0,01)×100 >> 5% hoặc Ca/Ka << 400. Vậy giả thiết sai. Phải áp dụng (9-60) bằng cách giải phương trình bậc hai, tìm thấy: [H₃O⁺] = 2,77·10⁻³M. Vì giá trị này >> 4,47·10⁻⁷M nên có thể sử dụng và tìm được: pH = −lg(2,77·10⁻³) = 2,56.",
    "c) Áp dụng (9-61) và (9-60) đều cho [H₃O⁺] = 2,49·10⁻⁷M, giá trị này < 4,47·10⁻⁷M. Vậy, không thể bỏ qua [H₃O⁺] do nước điện ly ra. Phải áp dụng phương trình (9-59) là phương trình bậc 3 và giải theo phương pháp lặp Newton để tìm [H₃O⁺].",
    "Với giả thiết 5% theo (9-62): Ca ≥ ((4,47·10⁻⁷)² − 10⁻¹⁴)/(4,47·10⁻⁷·0,05) = 8,49·10⁻⁶M. Trở lại ví dụ đang xét, vì Ca = 1,0·10⁻⁴M > 8,49·10⁻⁶M nên áp dụng được (9-62):",
    "[H₃O⁺] = √(6,2·10⁻¹⁰·10⁻⁴ + 10⁻¹⁴) = 2,68·10⁻⁷M và pH = −lg(2,68·10⁻⁷) = 6,57."])

bt("Ví dụ 9.17 (tr. 162) — pH của dung dịch cocain base",
   "Tính pH của dung dịch cocain base 0,0025M. Biết cocain base (dùng gây tê niêm mạc mắt, miệng, niệu đạo) có công thức C₁₇H₂₁NO₄ và Kb = 2,6·10⁻⁶.",
   ["Áp dụng công thức (9-66) vì Cb = 0,0025M > 8,49·10⁻⁶M, tìm được:",
    "[OH⁻] = √(2,6·10⁻⁶·0,0025 + 10⁻¹⁴) = 8,06·10⁻⁵M.",
    "pH = 14 + lg(8,06·10⁻⁵) = 9,91."])

bt("Ví dụ 9.18 (tr. 162) — pH dung dịch cặp acid - base liên hợp",
   "Tính pH của dung dịch: a) CH₃COOH 0,12M và NaCH₃COO 0,16M ; b) NH₃ 0,3M và NH₄Cl 0,2M.",
   ["a) Từ (9-67): [H₃O⁺] = (1,8·10⁻⁵)·0,12/0,16 = 1,35·10⁻⁵M và pH = −lg(1,35·10⁻⁵) = 4,87.",
    "b) Ka(NH₄⁺) = Kn/Kb(NH₃) = 10⁻¹⁴/(1,76·10⁻⁵), tính ngay pH theo (9-67):",
    "pH = −lg( 10⁻¹⁴/(1,76·10⁻⁵) × 0,2/0,3 ) = 9,42."])

bt("Ví dụ 9.19 (tr. 162) — pH của dung dịch H₃PO₄ (acid đa chức)",
   "Tính pH của dung dịch H₃PO₄ 5,0M.",
   ["Vì Ka₁/Ka₂ = (7,5·10⁻³)/(6,2·10⁻⁸) = 1,2·10⁵ nên áp dụng theo công thức (9-61) để tìm:",
    "pH = −lg√(7,5·10⁻³·5) = 0,71."])

bt("Ví dụ 9.20 (tr. 163) — pH của dung dịch Na₃PO₄ (base đa chức)",
   "Tính pH của dung dịch Na₃PO₄ 0,55M.",
   ["Vì Kb₁(PO₄³⁻)/Kb₂(H₂PO₄⁻) = (2,8·10⁻²)/(1,6·10⁻⁷) = 1,75·10⁵ nên áp dụng (9-65) và tính:",
    "pH = 14 + lg√(2,8·10⁻²·0,55) = 13,09."])

bt("Ví dụ 9.21 (tr. 163) — pH của dung dịch AlCl₃ (muối acid)",
   "Tính pH của dung dịch AlCl₃ 0,010M, biết Ka của Al(H₂O)₆³⁺ = 1,2·10⁻⁵.",
   ["Cation Al³⁺ trong dung dịch là một acid yếu phản ứng với nước: Al(H₂O)₆³⁺ + H₂O ⇌ Al(OH)(H₂O)₅²⁺ + H₃O⁺.",
    "pH của dung dịch được tính như đối với một acid yếu. Áp dụng công thức (9-61): [H₃O⁺] = √(1,2·10⁻⁵·0,01) = 3,46·10⁻⁴M thỏa mãn giả thiết 5% nên pH = −lg(3,46·10⁻⁴) = 3,46."])

bt("Ví dụ 9.22 (tr. 164) — pH của dung dịch NaCH₃COO (muối base)",
   "Tính pH của dung dịch NaCH₃COO 0,13M.",
   ["NaCH₃COO (r) —H₂O, α=100%→ Na⁺ + CH₃COO⁻.",
    "Anion CH₃COO⁻ trong dung dịch là một base yếu phản ứng với nước: CH₃COO⁻ + H₂O ⇌ CH₃COOH + OH⁻.",
    "Áp dụng (9-65): [OH⁻] = √( (Kn/Ka(CH₃COOH))·Cb ) = √( (10⁻¹⁴/1,8·10⁻⁵)·0,13 ) = 8,50·10⁻⁶M thỏa mãn giả thiết 5% nên pH = 14 + lg(8,50·10⁻⁶) = 8,93."])

bt("Ví dụ 9.23 (tr. 164) — pH của dung dịch NH₄CN (muối acid yếu - base yếu)",
   "Tính pH của dung dịch NH₄CN 0,100M.",
   ["NH₄CN —H₂O, α=100%→ NH₄⁺ + CN⁻. Các phản ứng: (1) NH₄⁺ + H₂O ⇌ NH₃ + H₃O⁺, Ka₍₁₎ = 5,7·10⁻¹⁰; (2) CN⁻ + H₂O ⇌ HCN + OH⁻, Kb₍₂₎ = 1,6·10⁻⁵ do Ka₍₂₎ = 6,2·10⁻¹⁰; (3) 2H₂O ⇌ H₃O⁺ + OH⁻, Kn = 1,0·10⁻¹⁴; và phản ứng trung hoà (4) NH₄⁺ + CN⁻ ⇌ HCN + NH₃.",
    "Lập bảng phản ứng (Cm là nồng độ ban đầu của muối) cho thấy [NH₄⁺] = [CN⁻] và [HCN] = [NH₃], đưa vào tích số thu được: [H₃O⁺] = √(Ka₍₁₎·Ka₍₂₎) ⇒ pH = −lg√(Ka₍₁₎·Ka₍₂₎) (9-69).",
    "Vậy pH của dung dịch loại muối này không phụ thuộc vào nồng độ muối, chỉ phụ thuộc vào giá trị của hai hằng số cân bằng.",
    "Thay số: pH = −lg√( (5,7·10⁻¹⁰)·(6,2·10⁻¹⁰) ) = 9,23."])

bt("Ví dụ 9.24 (tr. 168) — pH của dung dịch đệm (Henderson)",
   "Tính pH của dung dịch đệm: a) Chứa CH₃COOH 0,50M và NaCH₃COO 0,50M. b) Sau khi thêm 0,02 mol NaOH vào 1 lít dung dịch đệm a). c) Sau khi thêm 0,02 mol HCl vào 1 lít dung dịch đệm a). Ka đã cho ở phương trình (9-71a).",
   ["a) Vì Ka = 1,8 × 10⁻⁵ nên pKa = −lgKa = 4,74. Dùng phương trình (9-78): pH = 4,74 + lg(0,50/0,50) = 4,74.",
    "b) Thêm 0,02 mol NaOH vào 1 lít dung dịch đệm, do phản ứng trung hoà: NaOH + CH₃COOH → Na⁺ + CH₃COO⁻ + H₂O; nồng độ acid giảm còn (0,50 − 0,02)M và nồng độ base (CH₃COO⁻) tăng thành (0,50 + 0,02)M. Vậy: pH = 4,74 + lg(0,52/0,48) = 4,77.",
    "c) Thêm 0,02 mol HCl: HCl + CH₃COO⁻ → CH₃COOH + Cl⁻; base giảm còn (0,50 − 0,02)M, acid tăng thành (0,50 + 0,02)M: pH = 4,74 + lg(0,48/0,52) = 4,71.",
    "Nhận xét: dù thêm base mạnh hay acid mạnh vào hệ đệm thì pH cũng chỉ thay đổi ± 0,03 đơn vị pH, tương ứng với sự thay đổi ~ 0,6% pH của toàn hệ."])

bt("Ví dụ 9.25 (tr. 169) — Dung dịch đệm HCOOH/NaHCOO",
   "Một dung dịch đệm chứa HCOOH 0,05M và NaHCOO 0,10M. Dung dịch có lực ion I = 0,10. Biết pKa của acid formic bằng 3,74, tính pH của dung dịch khi: a) Không xét đến sự điều chỉnh của hệ số hoạt độ. b) Có xét đến sự điều chỉnh của hệ số hoạt độ.",
   ["a) pH = 3,74 + lg(0,10/0,05) = 4,04.",
    "b) Vì I = 0,10, hệ số hoạt độ tính theo (9-27), (9-28) của Debye - Hückel; phương trình đệm Henderson viết theo hoạt độ: pH = pKa + lg( [HCOO⁻]·f(HCOO⁻) / [HCOOH]·f(HCOOH) ).",
    "Vì HCOOH là acid yếu, nồng độ nhỏ nên f(HCOOH) ≈ 1, vậy: pH = 3,74 + lg(0,10/0,05) − 0,51√0,10/(1,0 + √0,10) = 3,92."])

bt("Ví dụ 9.26 (tr. 172) — Dung lượng đệm β",
   "Tính dung lượng đệm của dung dịch gồm CH₃COOH + NaCH₃COO có nồng độ đồng mol 0,50M.",
   ["Dùng phương trình (9-81) với Ca = Cb = 0,50M được: β = 2,303 × (0,50×0,50)/(0,50 + 0,50) = 0,576.",
    "Đây cũng là giá trị βmax đối với các dung dịch có C = Ca + Cb = 1M (tại pH = pKa)."])

bt("Ví dụ 9.27 (tr. 172) — Điều chế dung dịch đệm pH = 5,00, β = 0,20",
   "Hãy điều chế một dung dịch đệm pH = 5,00 và có dung lượng đệm β = 0,20.",
   ["1) Chọn 1 acid yếu có pKa gần pH mong muốn. Chọn acid acetic có pKa = 4,74 là phù hợp trong trường hợp này.",
    "2) Tỷ lệ [Base]/[Acid] = [Muối]/[Acid] = [CH₃COO⁻]/[CH₃COOH] tìm được từ phương trình Henderson (9-78): 5 = 4,74 + lg[Muối]/[Acid], nên [Muối]/[Acid] = 1,82/1.",
    "3) Sử dụng phương trình (9-81) để tính C = [Muối] + [Acid], với Ka, nồng độ [H₃O⁺] và β đã biết: 0,20 = 2,303 C × (10⁻⁴·⁷⁴ × 10⁻⁵·⁰⁰)/(10⁻⁴·⁷⁴ + 10⁻⁵·⁰⁰)² ⇒ C = 0,379 mol/L.",
    "4) Từ 2) có [Muối] = 1,82 [Acid]; từ 3) có C = [Muối] + [Acid] = 0,379; do đó [Acid] = 0,134 mol/L và [Muối] = 1,82 × [Acid] = 0,244 mol/L.",
    "Chú ý: cách giải trên đây có thể coi là các bước tiến hành chung để pha chế các dung dịch đệm khác theo yêu cầu đặt trước."])

bt("Ví dụ 9.28 (tr. 173) — Hệ đệm bicarbonat trong máu",
   "a) Tính tỷ số [NaHCO₃]/[H₂CO₃] tồn tại trong huyết tương của máu người bình thường. Lực ion của máu ~ 0,20. b) Tính dung lượng đệm β của hệ đệm H₂CO₃/NaHCO₃. c) Biết dung lượng đệm của máu toàn phần ~ 0,039 và của các thành phần khác trong huyết tương ~ 0,004, tính dung lượng đệm của các tế bào hồng cầu.",
   ["a) Áp dụng phương trình Henderson (9-78) với pKa₁(H₂CO₃) = 6,3, máu người bình thường có pH = 7,4 và lực ion I ≈ 0,20, thì: 7,4 = 6,3 + lg([NaHCO₃]/[H₂CO₃]) − 0,51√0,20/(1,0 + √0,20). Tìm thấy: lg([NaHCO₃]/[H₂CO₃]) ≈ 1,3 và [NaHCO₃]/[H₂CO₃] ≈ 20/1.",
    "Rất đúng thực tế, vì người ta xác định được natri bicarbonat (NaHCO₃) trong máu là khoảng 0,025M và acid carbonic (H₂CO₃) trong máu (do CO₂ hòa tan) là khoảng 0,00125M.",
    "b) C = [NaHCO₃] + [H₂CO₃] = 0,025 + 0,00125 = 0,02625M và Ka₁(H₂CO₃) = 4,5 × 10⁻⁷, pH sinh lý là 7,4 tương ứng [H₃O⁺] = 4,0 × 10⁻⁸M thì phương trình (9-81) cho kết quả: β = 2,303 × 0,02625 × (4,5×10⁻⁷)(4,0×10⁻⁸)/(4,5×10⁻⁷ + 4,0×10⁻⁸)² = 0,005.",
    "c) Vì dung lượng đệm toàn phần bằng tổng dung lượng đệm của các thành phần: β(toàn phần) = β(huyết tương) + β(hồng cầu); 0,039 = 0,005 + 0,004 + β(hồng cầu); kết quả β(hồng cầu) = 0,03.",
    "Vậy, hệ đệm hemoglobin/oxyhemoglobin của hồng cầu giữ vai trò quyết định tính đệm của máu toàn phần."])

bt("Ví dụ 9.29 (tr. 174) — Pilocarpin trong nước mắt",
   "Pilocarpin C₁₁H₁₆N₂O₂ (thuốc co đồng tử dùng cho mắt; điều trị tăng nhãn áp, glôcôm góc mở) là một alcaloid, có pKb = 7,15 ở 25°C. Tính % mol của pilocarpin base tự do có trong nước mắt ở 25°C và pH = 7,4.",
   ["Khi tra thuốc, trong nước mắt có cân bằng: C₁₁H₁₆N₂O₂ (pilocarpin dạng base) + H₂O ⇌ C₁₁H₁₆N₂O₂H⁺ (dạng acid, dạng muối) + OH⁻.",
    "Theo phương trình Henderson (9-78): pH = pKa + lg[Base]/[Acid] = (14 − pKb) + lg[Base]/[Muối].",
    "7,4 = (14 − 7,15) + lg[Base]/[Muối] ⇒ lg[Base]/[Muối] = 0,55 ⇒ [Base]/[Muối] = 3,55.",
    "% mol base = [Base]/([Muối] + [Base]) × 100 = 3,55/(1 + 3,55) × 100 = 78%."])

bt("Ví dụ 9.30 (tr. 177) — Chất chỉ thị màu phenolphtalein",
   "Để thử sơ bộ pH của một dung dịch, người ta nhỏ vài giọt chỉ thị màu, chẳng hạn phenolphtalein vào dung dịch cần thử.",
   ["Nếu dung dịch thử có pH < 8,2 thì sẽ không màu; nếu pH > 10,0 sẽ có màu đỏ; còn nếu dung dịch thử có pH trong khoảng 8,2 - 10,0 thì màu hồng cánh sen xuất hiện do sự trộn lẫn dạng không màu và dạng màu đỏ của chất chỉ thị. Màu của phenolphtalein phụ thuộc pH môi trường thể hiện qua sự chuyển dịch của cân bằng chỉ thị."])

bt("Ví dụ 9.31 (tr. 179) — Tính tích số tan T",
   "Tính: a) T(PbSO₄), biết độ tan của PbSO₄ trong nước ở 25°C là 4,25 × 10⁻³ g/100g nước. b) T(PbF₂), biết độ tan của PbF₂ trong nước ở 25°C là 0,64 g/L.",
   ["a) Cân bằng dị thể: PbSO₄ (r) ⇌ Pb²⁺ (aq) + SO₄²⁻ (aq) ; T(PbSO₄) = [Pb²⁺][SO₄²⁻].",
    "Xem 100g nước ≈ 100mL dung dịch, độ tan S (mol/L) của PbSO₄ là: S = (0,00425g/100 mL) × (1000 mL/1 L) × (1 mol/303,3 g) = 1,40 × 10⁻⁴ M.",
    "Với m = n = 1: T(PbSO₄) = [Pb²⁺][SO₄²⁻] = S² = (1,40 × 10⁻⁴)² = 1,96 × 10⁻⁸.",
    "b) Đối với PbF₂: PbF₂ (r) ⇌ Pb²⁺ (aq) + 2F⁻ (aq) ; T(PbF₂) = [Pb²⁺][F⁻]².",
    "S = (0,64g PbF₂/1 L) × (1 mol/245,2 g) = 2,6 × 10⁻³ M PbF₂.",
    "Theo (9-90) với m = 1 và n = 2: T(PbF₂) = 1¹ × 2² × S³ = 2² × (2,6 × 10⁻³)³ = 7,0 × 10⁻⁸."])

bt("Ví dụ 9.32 (tr. 180) — Độ tan của Ca(OH)₂ từ T",
   "Tính độ tan của Ca(OH)₂ trong nước, biết T(Ca(OH)₂) = 6,5 × 10⁻⁶.",
   ["Cân bằng dị thể: Ca(OH)₂ (r) ⇌ Ca²⁺ + 2OH⁻ ; T(Ca(OH)₂) = [Ca²⁺][OH⁻]².",
    "Áp dụng phương trình (9-91) với m = 1, n = 2: S = ³√( T/(1¹×2²) ) = ³√(6,5×10⁻⁶/4) = 1,2 × 10⁻² M."])

bt("Ví dụ 9.33 (tr. 181) — Kết tủa có hình thành hay không?",
   "Cho biết kết tủa có hình thành hay không trong các trường hợp sau: a) Trộn lẫn 0,100L Ca(NO₃)₂ 0,30M với 0,200L NaF 0,060M. b) Trong nước một dòng sông tìm thấy [Ca²⁺] = [PO₄³⁻] = 1,0 × 10⁻⁹M. Cho biết T(CaF₂) = 3,2 × 10⁻¹¹ ; T(Ca₃(PO₄)₂) = 1,2 × 10⁻²⁹.",
   ["a) Các ion có mặt trong hỗn hợp là Ca²⁺, Na⁺, NO₃⁻ và F⁻. Chỉ có CaF₂ là có thể kết tủa theo cân bằng: CaF₂ (r) ⇌ Ca²⁺ (aq) + 2F⁻ (aq).",
    "Số mol Ca²⁺ đưa vào = 0,30M × 0,100L = 0,030 mol ⇒ [Ca²⁺] = 0,030/(0,100 + 0,200) = 0,10 M. Số mol F⁻ = 0,060M × 0,200L = 0,012 mol ⇒ [F⁻] = 0,012/0,300 = 0,040M.",
    "Tích số nồng độ các ion: Q = [Ca²⁺][F⁻]² = 0,10 × 0,040² = 1,6 × 10⁻⁴ > T(CaF₂) = 3,2 × 10⁻¹¹. Vậy, kết tủa CaF₂ phải được tạo thành.",
    "b) Q của Ca₃(PO₄)₂ theo cân bằng Ca₃(PO₄)₂ (r) ⇌ 3Ca²⁺ (aq) + 2PO₄³⁻ (aq): Q = [Ca²⁺]³[PO₄³⁻]² = (1,0 × 10⁻⁹)³(1,0 × 10⁻⁹)² = 1,0 × 10⁻⁴⁵ < T = 1,2 × 10⁻²⁹.",
    "Vậy, chưa thể hình thành kết tủa Ca₃(PO₄)₂ ở dòng sông đang xét."])

bt("Ví dụ 9.34 (tr. 182) — Ảnh hưởng ion đồng loại: BaSO₄ cản quang",
   "Để làm rõ nét ảnh chụp bằng tia X đối với các viêm loét đường tiêu hoá, trước khi chụp, bệnh nhân được uống BaSO₄ (dạng huyền phù trong nước) làm thuốc cản quang. Vì ion Ba²⁺ tự do rất độc nên người ta đã cho thêm Na₂SO₄ dễ tan vào thuốc cản quang. a) Vận dụng cân bằng dị thể và T của BaSO₄ đã biết ở trên, tính độ tan S₁ của BaSO₄ trong nước nguyên chất. b) Tính độ tan S₂ của BaSO₄ trong nước đã có sẵn Na₂SO₄ 0,10M. c) So sánh S₁ và S₂ và cho biết [Ba²⁺] tự do đã giảm bao nhiêu lần khi có mặt Na₂SO₄ 0,10M.",
   ["BaSO₄ (r) ⇌ Ba²⁺ (aq) + SO₄²⁻ (aq) ; T(BaSO₄) = 1,1 × 10⁻¹⁰.",
    "a) Trong nước nguyên chất độ tan của BaSO₄ tính theo phương trình (9-91) với m = n = 1 là: S₁ = √(1,1×10⁻¹⁰) = 1,0 × 10⁻⁵ M.",
    "b) Đặt S₂ là độ tan của BaSO₄ trong dung dịch Na₂SO₄ 0,10M: [Ba²⁺] = S₂; [SO₄²⁻] = S₂ + 0,10; T(BaSO₄) = [Ba²⁺][SO₄²⁻] = S₂(S₂ + 0,10) = 1,1 × 10⁻¹⁰.",
    "Giả thiết S₂ nhỏ có thể bỏ qua, nên [SO₄²⁻] ≈ 0,10. Vậy: S₂ × 0,10 = 1,1 × 10⁻¹⁰ ⇒ S₂ = 1,1 × 10⁻⁹. Giả thiết đúng vì thỏa mãn: (1,1×10⁻⁹/0,10)×100 << 5%.",
    "c) So sánh: S₁/S₂ = (1,0×10⁻⁵ M)/(1,1×10⁻⁹ M) ≈ 9091 lần.",
    "Nghĩa là độ tan của BaSO₄, theo đó là [Ba²⁺] tự do trong dung dịch Na₂SO₄ 0,10M đã giảm đi chừng ấy lần, độ an toàn sử dụng thuốc vì thế cũng tăng lên cùng số lần tương ứng."])

bt("Ví dụ 9.35 (tr. 183) — Ảnh hưởng của pH đến độ tan",
   "Thêm H₃O⁺ từ acid mạnh làm các cân bằng dị thể sau chuyển mạnh sang phải, do đó làm tăng độ tan của các chất điện ly ít tan.",
   ["1/ CaCO₃ (r) ⇌ Ca²⁺ (aq) + CO₃²⁻ (aq); CO₃²⁻ + H₃O⁺ → HCO₃⁻; HCO₃⁻ + H₃O⁺ → [H₂CO₃] → CO₂ (k) + H₂O. Vì CO₃²⁻ là anion của acid yếu H₂CO₃, nên có các phản ứng trên.",
    "2/ Cu(OH)₂ (r) ⇌ Cu²⁺ (aq) + 2OH⁻ (aq). Vì OH⁻ là anion của acid rất yếu H₂O, nên có phản ứng: OH⁻ + H₃O⁺ → 2 H₂O.",
    "3/ FeS (r) ⇌ Fe²⁺ (aq) + HS⁻ (aq) + OH⁻ (aq) (biểu thức tích số tan ở đây phải viết: T(FeS) = [Fe²⁺][SH⁻][OH⁻]). Vì SH⁻, OH⁻ là những anion của acid rất yếu H₂S, H₂O nên có phản ứng: HS⁻ + H₃O⁺ → H₂S; OH⁻ + H₃O⁺ → 2 H₂O.",
    "Ngược lại, H₃O⁺ không ảnh hưởng đến các cân bằng: AgCl (r) ⇌ Ag⁺ (aq) + Cl⁻ (aq) và PbBr₂ (r) ⇌ Pb²⁺ (aq) + 2Br⁻ (aq), vì Cl⁻, Br⁻ là anion của các acid mạnh nên H₃O⁺ không phản ứng với chúng."])

bt("Ví dụ 9.36 (tr. 184) — Ảnh hưởng của sự tạo phức: rửa phim AgBr",
   "Để hiện hình trên phim đen - trắng, người ta loại bỏ AgBr dư trên phim sau khi chụp bằng dung dịch natri thiosulfat (Na₂S₂O₃) nhờ sự tạo thành ion phức tan [Ag(S₂O₃)₂]³⁻. Tính độ tan của AgBr a) Trong nước và b) Trong dung dịch Na₂S₂O₃ 1,0M. Cho biết: T(AgBr) = 5,0 × 10⁻¹³ và hằng số bền (còn gọi là hằng số tạo phức) Kb = 4,7 × 10¹³.",
   ["a) Cân bằng dị thể: AgBr (r) ⇌ Ag⁺ (aq) + Br⁻ (aq) ; T(AgBr) = [Ag⁺][Br⁻] = 5,0 × 10⁻¹³.",
    "Đặt độ tan của AgBr trong nước là S₁. Theo (9-91) với m = n = 1: S₁ = √(5,0×10⁻¹³) = 7,1 × 10⁻⁷ M.",
    "b) Phương trình tạo phức: Ag⁺ (aq) + 2S₂O₃²⁻ (aq) ⇌ Ag(S₂O₃)₂³⁻, Kb = 4,7 × 10¹³. Cộng 2 phương trình (1) và (2) ta được phương trình tổng: AgBr (r) + 2S₂O₃²⁻ (aq) ⇌ Ag(S₂O₃)₂³⁻ (aq) + Br⁻ (aq).",
    "K(tổng) = [Ag(S₂O₃)₂³⁻][Br⁻]/[S₂O₃²⁻]² = T(AgBr) × Kb = (5,0 × 10⁻¹³)(4,7 × 10¹³) = 24.",
    "Đặt độ tan của AgBr trong dung dịch Na₂S₂O₃ 1,0M là S₂. Theo (3) ở cân bằng: S₂ = [AgBr]hoà tan = [Ag(S₂O₃)₂³⁻] = [Br⁻]; [S₂O₃²⁻] = (1,0 − 2S₂).",
    "Thay vào K(tổng): S₂×S₂/(1,0 − 2S₂)² = 24 ⇒ S₂/(1,0 − 2S₂) = √24 = 4,9 ⇒ S₂ = 0,45 M.",
    "Do Ag⁺ tạo phức với S₂O₃²⁻ nên độ tan của AgBr đã tăng từ 7,1 × 10⁻⁷ M (trong nước) lên 0,45 M (trong dung dịch Na₂S₂O₃ 1,0 M)."])

bt("Ví dụ 9.37 (tr. 185) — Ảnh hưởng của lực ion: độ tan chì iodat",
   "Tính độ tan của chì iodat (Pb(IO₃)₂). a) Trong nước nguyên chất. b) Trong dung dịch Mg(NO₃)₂ 0,033 M. Biết T(Pb(IO₃)₂) = 1,2 × 10⁻¹³.",
   ["Phương trình cân bằng dị thể: Pb(IO₃)₂ (r) ⇌ Pb²⁺ (aq) + 2IO₃⁻ (aq).",
    "a) Giả thiết trong nước nguyên chất lực ion của dung dịch Pb(IO₃)₂ bão hòa < 10⁻⁴ nên hệ số hoạt độ các ion fi = 1, độ tan tính theo (9-91) là: S = ³√( T/(1¹×2²) ) = ³√(1,2×10⁻¹³/4) = 3,1 × 10⁻⁵ M.",
    "Giả thiết đúng, vì lực ion của dung dịch tính theo (9-19): I = ½([Pb²⁺]×2² + [IO₃⁻]×1²) = ½(3,1×10⁻⁵×2² + 2×3,1×10⁻⁵×1²) = 9,3 × 10⁻⁵ < 10⁻⁴.",
    "b) Dung dịch Mg(NO₃)₂ 0,033M có lực ion: I = ½([Mg²⁺]×2² + [NO₃⁻]×1²) = ½(0,033×2² + 2×0,033×1²) = 0,099 ≈ 0,1 > 10⁻⁴ nên cần phải tính fi của các ion theo phương trình (9-27) ứng với I = 0,1:",
    "lg f₁± = −0,51×1²×√0,1/(1 + √0,1) = −0,12 ⇒ f₁± = 0,76 ; lg f₂± = −0,51×2²×√0,1/(1 + √0,1) = −0,49 ⇒ f₂± = 0,32 (cũng có thể tra bảng 9.3).",
    "Do đó biểu thức T phải viết theo hoạt độ các ion: T = a(Pb²⁺)·a²(IO₃⁻) = [Pb²⁺][IO₃⁻]²·f(Pb²⁺)·f²(IO₃⁻).",
    "[Pb²⁺][IO₃⁻]² = T/(f(Pb²⁺)·f²(IO₃⁻)) = 1,2×10⁻¹³/(0,32×0,76²) = 6,5 × 10⁻¹³ = T'.",
    "Xem T' là tích số tan của chì iodat trong dung dịch Mg(NO₃)₂ 0,033M, vận dụng (9-91): S' = ³√( T'/(1¹×2²) ) = ³√(6,5×10⁻¹³/4) = 5,5 × 10⁻⁵ M.",
    "Vậy so với trong nước nguyên chất, độ tan của Pb(IO₃)₂ trong dung dịch Mg(NO₃)₂ có lực ion bằng 0,1 đã tăng."])

make_pdf(B, "F:/repo/uni/bai-tap-chuong/Chuong-9.pdf", "Chương 9 — Dung dịch chất điện ly")
print("OK", len(B), "blocks")
