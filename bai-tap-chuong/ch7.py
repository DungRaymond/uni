from render import make_pdf

B = []
def add(kind, text): B.append((kind, text))

add("title", "CHƯƠNG 7 — TỐC ĐỘ PHẢN ỨNG VÀ CÂN BẰNG HÓA HỌC")
add("subtitle", "Giáo trình Hóa Đại cương – Vô cơ, Tập 2 (Lê Thành Phước)")
add("subtitle", "Các ví dụ và bài tập vận dụng (kèm lời giải)")
add("gap", "")

def bt(label, de, giai):
    add("label", label)
    add("body", de)
    if giai:
        add("label", "Giải:")
        for g in giai: add("sol", g)
    add("gap", "")

# ============ 1. TỐC ĐỘ PHẢN ỨNG ============

bt("Ví dụ (tr. 12–13) — Tốc độ trung bình phản ứng C₂H₄ + O₃",
   "Xét phản ứng thuận nghịch ở pha khí giữa ethylen và ozon (tạo khói quang hóa, gây ô nhiễm từ giao thông ở thành phố): "
   "C₂H₄(k) + O₃(k) ⇌ C₂H₄O(k) + O₂(k). "
   "Giả sử đã biết nồng độ O₃ trong một bình kín ở 30°C (303K) tại các thời điểm khác nhau trong phút đầu tiên sau khi C₂H₄ được đưa vào bình (bảng 7.1): "
   "t (s): 0,0 → [O₃] = 3,20·10⁻⁵ mol/L; 10,0 → 2,42·10⁻⁵; 20,0 → 1,95·10⁻⁵; 30,0 → 1,63·10⁻⁵; 40,0 → 1,40·10⁻⁵; 50,0 → 1,23·10⁻⁵; 60,0 → 1,10·10⁻⁵. "
   "Vì hệ số tỉ lượng bằng nhau, tốc độ phản ứng V = −Δ[C₂H₄]/Δt = −Δ[O₃]/Δt. Tính tốc độ trung bình trong 60s, trong 10s đầu và trong 10s cuối của phút đầu tiên.",
   ["Tốc độ trung bình trong 60s: V̄₆₀ = −(1,10·10⁻⁵ − 3,20·10⁻⁵ mol/L)/(60,0 s − 0,0 s) = 3,50·10⁻⁷ mol/L.s.",
    "Tốc độ trung bình trong 10s đầu tiên: V̄₁₀(đầu) = −(2,42·10⁻⁵ − 3,20·10⁻⁵)/(10,0 − 0,0) = 7,8·10⁻⁷ mol/L.s.",
    "Tốc độ trung bình trong 10s cuối của phút đầu tiên: V̄₁₀(cuối) = −(1,10·10⁻⁵ − 1,23·10⁻⁵)/(60,0 − 50,0) = 1,3·10⁻⁷ mol/L.s.",
    "Nhận xét: bản thân tốc độ phản ứng luôn biến đổi theo thời gian; tốc độ chậm dần trong quá trình phản ứng (tốc độ 10s đầu nhanh gấp 6 lần 10s cuối). Nếu chọn khoảng thời gian càng ngắn, giá trị tốc độ thu được càng gần tốc độ tức thời."])

bt("Ví dụ (tr. 16–17) — Các bậc phản ứng đo được bằng thực nghiệm",
   "a) Phản ứng NO(k) + O₃(k) → NO₂(k) + O₂(k): phương trình tốc độ (đã được xác định qua thực nghiệm) là V = k.[NO].[O₃]. "
   "b) Phản ứng 2NO₂(k) + F₂(k) → 2NO₂F(k): V = k.[NO₂].[F₂]. "
   "c) Phản ứng giữa 2 chất lỏng (CH₃)₃CBr(l) + H₂O(l) → (CH₃)₃COH(l) + HBr(aq): V = k.[(CH₃)₃CBr]. "
   "d) Phản ứng phân hủy 1 chất khí CH₃CHO(k) → CH₄(k) + CO(k): V = k.[CH₃CHO]³ᐟ². "
   "e) Phản ứng phân hủy khí ozon 2O₃(k) ⇌ 3O₂(k): V = k.[O₃]².[O₂]⁻¹ = k.[O₃]²/[O₂].",
   ["a) Bậc 1 đối với NO, bậc 1 đối với O₃ → tổng bậc của toàn bộ phản ứng là bậc 2.",
    "b) Bậc 1 đối với NO₂, bậc 1 đối với F₂ → toàn bộ phản ứng là bậc 2.",
    "c) Bậc 1 đối với 2-bromo-2-methylpropan; nồng độ nước không xuất hiện trong phương trình tốc độ (bậc 0 đối với H₂O, vì dung môi nồng độ lớn có thể xem như không đổi) → bậc toàn bộ phản ứng là 1.",
    "d) Bậc 3/2 đối với CH₃CHO, bậc phản ứng chung cũng là bậc 3/2.",
    "e) Nếu nồng độ O₂ tăng lên gấp đôi thì tốc độ phản ứng giảm xuống một nửa. Bậc của phản ứng chung là bậc 1."])

bt("Ví dụ (tr. 17–18) — Xác định bậc phản ứng NO₂ + CO",
   "Để xác định bậc của phản ứng: NO₂(k) + CO(k) → NO(k) + CO₂(k) (màu nâu – không màu – không màu – không màu), người ta tiến hành các thí nghiệm đo màu trong bình mẫu của máy quang phổ. "
   "Vì chỉ NO₂ có màu nên tốc độ giảm nồng độ của nó được đo màu theo thời gian. Các số liệu thực nghiệm (bảng 7.2, ở 25°C): "
   "Thí nghiệm 1: V = 0,0050 mol/L.s, [NO₂] = 0,10 mol/L, [CO] = 0,10 mol/L. "
   "Thí nghiệm 2: V = 0,0800 mol/L.s, [NO₂] = 0,40 mol/L, [CO] = 0,10 mol/L. "
   "Thí nghiệm 3: V = 0,0050 mol/L.s, [NO₂] = 0,10 mol/L, [CO] = 0,20 mol/L.",
   ["Phương trình tốc độ dạng tổng quát: V = k.[NO₂]ᵐ.[CO]ⁿ.",
    "Lập tỉ số giữa thí nghiệm 2 và 1 (giản ước k và [CO]): V₂/V₁ = ([NO₂]₂/[NO₂]₁)ᵐ ⇒ 0,0800/0,0050 = (0,40/0,10)ᵐ ⇒ 16 = 4ᵐ ⇒ m = 2: phản ứng bậc 2 đối với NO₂.",
    "Lập tỉ số giữa thí nghiệm 3 và 1: V₃/V₁ = ([CO]₃/[CO]₁)ⁿ ⇒ 0,0050/0,0050 = (0,20/0,10)ⁿ ⇒ 1 = 2ⁿ ⇒ n = 0: phản ứng bậc 0 đối với CO.",
    "Phương trình tốc độ xác định qua thực nghiệm: V = k.[NO₂]².[CO]⁰ = k.[NO₂]². Phản ứng chung đang xét là phản ứng bậc 2.",
    "Tính hằng số tốc độ từ thí nghiệm 3: k = V₃/[NO₂]₃² = 0,0050 mol/L.s / (0,10 mol/L)² = 0,50 L.mol⁻¹.s⁻¹ (cả 3 lần thí nghiệm tại 25°C đều cho cùng giá trị k)."])

bt("Ví dụ (tr. 20) — Phản ứng bậc 0: phai màu chế phẩm phosphate",
   "Tốc độ phai màu của một chế phẩm giàu nhóm phosphate (được đo qua sự giảm độ hấp thụ quang A tại λ = 500nm) tuân theo tốc độ bậc không với k₀ = 0,00082 độ hấp thụ/giờ ở 60°C. "
   "Vậy, sau bao lâu màu của chế phẩm phai đi một nửa, nếu màu hiện tại của nó đo được là A₀ = 0,470 độ hấp thụ.",
   ["Xem A₀ = [A]₀ và vận dụng phương trình chu kỳ bán hủy bậc 0: t₁/₂ = A₀/(2k₀) = 0,470 độ hấp thụ / (2 × 8,2·10⁻⁴ độ hấp thụ/giờ) = 2,9·10² giờ (≈ 12 ngày)."])

bt("Ví dụ 1 (tr. 21–22) — Phân hủy N₂O₅ (bậc 1)",
   "Phản ứng phân hủy: 2N₂O₅(k) → 2N₂O₄(k) + O₂(k) có phương trình tốc độ được xác định: V = k.[N₂O₅], với k = 0,0168 s⁻¹ ở 40°C. "
   "Tính số mol N₂O₅ còn lại sau 1 phút phản ứng, nếu ban đầu có 2,5 mol N₂O₅ chứa trong bình thể tích 5L và nhiệt độ được duy trì ở 40°C.",
   ["Phương trình tốc độ và đơn vị của k cho thấy đây là phản ứng bậc 1. Nồng độ ban đầu: [N₂O₅]₀ = 2,5 mol / 5 L = 0,500 M.",
    "Vận dụng phương trình tích phân bậc 1: ln[N₂O₅] = ln[N₂O₅]₀ − kt = ln 0,500 − 0,0168 s⁻¹ × 60 s = −1,701 ⇒ [N₂O₅] = 0,182 M.",
    "Số mol N₂O₅ còn lại trong bình 5L sau 1 phút: 5 L × 0,182 mol/L = 0,910 mol."])

bt("Ví dụ 2 (tr. 22) — Phân hủy H₂O₂ (bậc 1)",
   "Sự phân hủy hydrogen peroxyd: 2H₂O₂(l) → 2H₂O(l) + O₂(k) được xác định là phản ứng bậc 1. "
   "Trong 1 thí nghiệm có xúc tác ở nhiệt độ phòng, người ta theo dõi sự phân hủy H₂O₂ bằng cách đo thể tích O₂ giải phóng nhờ một buret khí và nhận thấy sau 65 phút nồng độ H₂O₂ (biểu thị bằng số thể tích O₂ khí cho một thể tích H₂O₂ lỏng; buret đọc đơn vị thể tích theo mL) là 9,6, còn khi mới bắt đầu đo là 57,90. "
   "a) Tính hằng số tốc độ k.  b) Tìm thời gian bán hủy t₁/₂.  c) Sau 15 phút, nồng độ H₂O₂ là bao nhiêu.",
   ["a) Vận dụng phương trình (7-10): k = (2,303/t)·lg((H₂O₂)₀/(H₂O₂)) = (2,303/65)·lg(57,90/9,60) = 0,0277 phút⁻¹.",
    "b) t₁/₂ = 0,693/k = 0,693/(0,0277 phút⁻¹) = 25 phút.",
    "c) Nồng độ H₂O₂ còn lại sau 15 phút: 0,0277 = (2,303/15)·lg(57,90/(H₂O₂)) ⇒ (H₂O₂) = 38,22.",
    "(ở đây cần hiểu, tại thời điểm này, 1 thể tích H₂O₂ lỏng còn có thể giải phóng 38,22 thể tích O₂ khí)."])

bt("Ví dụ 3 (tr. 23) — Định tuổi bằng Carbon-14",
   "Carbon 14 phân rã phóng xạ β (beta) theo phản ứng: ¹⁴₆C → ¹⁴₇N + ⁰₋₁e (β⁻), có chu kỳ bán rã là 5730 năm. "
   "Tính tuổi của một mẫu gỗ khảo cổ có độ phóng xạ bằng 71% độ phóng xạ của mẫu gỗ hiện tại?",
   ["Đưa các dữ liệu vào phương trình t₁/₂ = 0,693/k và phương trình tích phân bậc 1, thu được: 5730 năm = 0,693/k ⇒ k = 1,21·10⁻⁴ năm⁻¹.",
    "t = (2,303/(1,21·10⁻⁴ năm⁻¹))·lg(100/71) = 2831 năm."])

bt("Ví dụ 4 (tr. 23–24) — Hỗn dịch aspirin (bậc 1 biểu kiến bậc 0)",
   "Một đơn thuốc chứa aspirin (= Asp) dạng lỏng cần được pha chế cho điều trị giảm đau, hạ sốt và chống kết tập tiểu cầu. Nó chứa 325mg (Asp)/5 mL hay 6,5g (Asp)/100 mL. "
   "Độ tan của Asp ở 25°C là 0,33g/100 mL. Như vậy dạng thuốc là hỗn dịch (tiểu phân chất tan dưới dạng các hạt treo lơ lửng và giải phóng dần Asp vào dung dịch). "
   "Biết hằng số tốc độ phân hủy Asp trong dung dịch là bậc 1 và bằng 4,5·10⁻⁶ s⁻¹. "
   "a) Tính k₀ của tốc độ phân hủy hoạt chất (Asp) trong hỗn dịch. "
   "b) Tính thời hạn sử dụng của hỗn dịch pha chế, nghĩa là khi vẫn còn 90% Asp chưa bị phân hủy.",
   ["a) Phân hủy Asp trong dung dịch là phản ứng bậc 1: −d[Asp]/dt = k.[Asp]. Vì [Asp] là không đổi và bằng độ tan của Asp chừng nào hỗn dịch còn tồn tại, tốc độ phân hủy Asp là bậc không biểu kiến (khi hỗn dịch tan hết nó sẽ trở về bậc 1): −d[Asp]/dt = k.[Asp] = k₀.",
    "k₀ = (4,5·10⁻⁶ s⁻¹) × (0,33g/100 mL) = 1,5·10⁻⁶ g/100mL.s⁻¹.",
    "b) Thời gian thuốc vẫn còn 90% chưa bị phân hủy tính theo phương trình bậc 0: t = 0,10[Asp]₀/k₀ = (0,10 × 6,5g/100 mL)/(1,5·10⁻⁶ g/100 mL.s⁻¹) = 4,3·10⁵ s = 5 ngày."])

bt("Ví dụ (tr. 25) — Xà phòng hóa ethyl acetat (bậc 2)",
   "Phản ứng xà phòng hóa ethyl acetat ở 25°C là: CH₃COOC₂H₅ + NaOH → CH₃COONa + C₂H₅OH. "
   "Nồng độ ban đầu của CH₃COOC₂H₅ và NaOH đều bằng 0,01500 M. Sau 20 phút nồng độ kiềm giảm mất 0,00993 M. "
   "Cho biết phương trình tốc độ V = k.[CH₃COOC₂H₅].[NaOH]. Tính: a) Hằng số tốc độ. b) Thời gian bán hủy của phản ứng.",
   ["Phương trình tốc độ chỉ ra đó là phản ứng bậc 2.",
    "a) Nồng độ ban đầu của 2 chất phản ứng bằng nhau nên vận dụng phương trình (7-19): k = (1/(0,015 × 20)) × 0,00993/(0,01500 − 0,00993) = 6,53 L.mol⁻¹.phút⁻¹.",
    "b) Vận dụng phương trình (7-20): t₁/₂ = 1/(a·k) = 1/(0,015 × 6,53) = 10,21 phút.",
    "Lưu ý: nếu ban đầu cho [NaOH] >> [CH₃COOC₂H₅] thì phương trình tốc độ viết thành V = k'.[CH₃COOC₂H₅] với k' = k.[NaOH] — phản ứng được coi là bậc 1 giả."])

bt("Ví dụ (tr. 27) — Hệ số nhiệt độ γ (quy tắc Van't Hoff)",
   "Một phản ứng có γ = 2 được hoàn thành sau 2 ngày ở 0°C. Vậy cũng phản ứng đó, nếu tiến hành ở 100°C thì: "
   "a) Tốc độ phản ứng sẽ tăng bao nhiêu lần.  b) Nó được hoàn thành trong bao nhiêu lâu.",
   ["a) Vận dụng biểu thức V₂ = γ^((T₂−T₁)/10)·V₁: V₁₀₀/V₀ = 2^((100−0)/10) = 2¹⁰. Tốc độ phản ứng tăng 2¹⁰ lần.",
    "b) Vì tốc độ phản ứng tỷ lệ nghịch với thời gian hoàn thành t: V₁₀₀/V₀ = t₀/t₁₀₀ = 2¹⁰ ⇒ t₁₀₀ = (2 × 24 × 60) phút / 2¹⁰ ≈ 3 phút.",
    "Ở 100°C phản ứng hoàn thành chỉ sau khoảng 3 phút."])

bt("Ví dụ (tr. 29) — Tính năng lượng hoạt hóa Ea (Arrhenius)",
   "Tính Ea của phản ứng phân hủy: 2HI(k) → H₂(k) + I₂(k). Biết k ở 500K là 9,51·10⁻⁹ L/mol.s và ở 600K là 1,10·10⁻⁵ L/mol.s.",
   ["Áp dụng phương trình Ea = −R·(ln(k₂/k₁))/((1/T₂) − (1/T₁)):",
    "Ea = −(8,314 J/mol.K) × ln(1,10·10⁻⁵ / 9,51·10⁻⁹) × (1/600 − 1/500)⁻¹ = 1,76·10⁵ J/mol = 1,76·10² kJ/mol."])

bt("Ví dụ (tr. 34) — Ea của phản ứng nghịch (O₃ + O)",
   "Phản ứng: O₃(k) + O(k) ⇌ 2O₂(k) có Ea = 19 kJ và ΔHₚᵤ = −392 kJ. Tính Ea' của phản ứng nghịch.",
   ["Phản ứng tỏa nhiều nhiệt nên mức năng lượng của sản phẩm rất thấp. Để sản phẩm đạt đến trạng thái chuyển tiếp, cần cung cấp cho sản phẩm một năng lượng bằng ΔHₚᵤ + Ea', nên Ea' = −ΔHₚᵤ + Ea = −(−392) + 19 = 411 kJ."])

# ============ 2. CƠ CHẾ PHẢN ỨNG ============

bt("Ví dụ (tr. 35) — Cơ chế 2 bước của phân hủy NO₂Cl",
   "Người ta đề nghị cơ chế 2 bước là 2 phản ứng sơ cấp dưới đây cho 1 phản ứng chung: "
   "(1) NO₂Cl(k) → NO₂(k) + Cl(k);  (2) NO₂Cl(k) + Cl(k) → NO₂(k) + Cl₂(k). "
   "Cho biết: a) Phương trình phản ứng chung (đã cân bằng). b) Phân tử số của mỗi bước. c) Phương trình tốc độ và bậc của mỗi phản ứng sơ cấp.",
   ["a) Lấy tổng các phản ứng sơ cấp đã cân bằng (1) + (2), được: 2NO₂Cl(k) → 2NO₂(k) + Cl₂(k).",
    "b) Bước (1) có 1 phân tử phản ứng, vậy đó là phản ứng 1 phân tử. Bước (2) có 2 phân tử phản ứng, vậy đó là phản ứng 2 phân tử.",
    "c) Phương trình tốc độ cho các phản ứng sơ cấp: (1) V₁ = k₁.[NO₂Cl], phản ứng bậc 1; (2) V₂ = k₂.[NO₂Cl].[Cl], phản ứng bậc 2. Bước chậm nhất là bước giới hạn tốc độ, đại diện cho tốc độ của phản ứng chung."])

bt("Ví dụ (tr. 37) — Kiểm tra cơ chế: 2NO₂ + F₂ → 2NO₂F",
   "Phản ứng chung: 2NO₂(k) + F₂(k) → 2NO₂F(k). Phương trình tốc độ thực nghiệm: V = k.[NO₂].[F₂]. Cơ chế được chấp nhận gồm 2 bước: "
   "(1) NO₂(k) + F₂(k) → NO₂F(k) + F(k)  [chậm, quyết định tốc độ];  (2) NO₂(k) + F(k) → NO₂F(k)  [nhanh]. Kiểm tra cơ chế này.",
   ["+ Tổng (1) + (2) cho phương trình phản ứng chung; F là chất trung gian không xuất hiện trong phản ứng chung.",
    "+ Cả 2 bước của cơ chế đều là các phản ứng 2 phân tử nên thỏa mãn tiêu chuẩn về khả thi.",
    "+ Phương trình tốc độ của phản ứng chậm ở bước (1): V₁ = k₁.[NO₂].[F₂] phù hợp với phương trình tốc độ thực nghiệm. Theo đó, bước (1) là bước quyết định tốc độ của phản ứng chung. Cơ chế phù hợp."])

bt("Ví dụ (tr. 38) — Cơ chế có bước đầu nhanh thuận nghịch: 2NO + O₂",
   "Phương trình tốc độ thực nghiệm: V = k.[NO]².[O₂], và cơ chế được đề xuất là: "
   "(1) NO(k) + O₂(k) ⇌ NO₃(k)  [nhanh, thuận nghịch];  (2) NO₃(k) + NO(k) → 2NO₂(k)  [chậm, quyết định tốc độ]. Kiểm tra cơ chế theo 3 tiêu chuẩn.",
   ["+ Tổng (1) + (2) đúng là cho phương trình phản ứng chung đã cân bằng; chất trung gian (NO₃) không xuất hiện trong phương trình chung.",
    "+ Ở cả 2 bước là các phản ứng 2 phân tử, nên khả thi.",
    "+ Phương trình tốc độ của phản ứng chậm V₂ = k₂.[NO₃].[NO] tưởng như không phù hợp với phương trình tốc độ thực nghiệm đã cho. Tuy nhiên, vì bước (1) là thuận nghịch, ở trạng thái cân bằng V₁ = V₋₁ hay k₁.[NO].[O₂] = k₋₁.[NO₃], nên [NO₃] = (k₁/k₋₁)[NO][O₂].",
    "Thế [NO₃] vào phương trình tốc độ của bước (2), thu được: V₂ = (k₂·k₁/k₋₁)[NO]²[O₂] = k.[NO]²[O₂]. Phương trình tốc độ ở bước (2) chậm đã thể hiện phương trình tốc độ thực nghiệm của phản ứng chung. Vậy, cơ chế được đề xuất là đúng."])

bt("Ví dụ (tr. 41) — Hiệu quả xúc tác enzym (thuỷ phân ure)",
   "Chỉ cần lấy 1 ví dụ về thuỷ phân ure: (NH₂)₂C=O(aq) + 2H₂O(l) + H⁺(aq) → 2NH₄⁺(aq) + HCO₃⁻(aq). "
   "Trong môi trường nước, ở nhiệt độ phòng, khi không có xúc tác, hằng số tốc độ của phản ứng là 3·10⁻¹⁰ s⁻¹ (phản ứng bậc 1). "
   "Cũng trong điều kiện ấy, khi có mặt enzym urease, hằng số tốc độ là 3·10⁴ s⁻¹.",
   ["Tốc độ tăng 3·10⁴ / 3·10⁻¹⁰ = 10¹⁴ lần. Nói chung, các enzym làm tăng tốc độ phản ứng khoảng 10⁸ – 10²⁰ lần, giá trị mà các xúc tác không sinh học không thể nào đạt tới."])

# ============ 3. CÂN BẰNG HÓA HỌC ============

bt("Ví dụ (tr. 48) — So sánh Q và K: chiều phản ứng N₂O₄ ⇌ 2NO₂",
   "Cho phản ứng: N₂O₄(k) ⇌ 2NO₂(k), có Kc = 0,21 ở 60°C. Tại một thời điểm trong quá trình phản ứng, kết quả phân tích cho biết: [N₂O₄] = 0,12M và [NO₂] = 0,55M. "
   "Vậy phản ứng sẽ tiến triển theo hướng nào về trạng thái cân bằng?",
   ["Viết biểu thức tác dụng khối lượng Qc và tính: Qc = [NO₂]²/[N₂O₄] = 0,55²/0,12 = 2,5.",
    "Vì Qc > Kc, phản ứng chưa đạt trạng thái cân bằng và sẽ tiến triển về phía trái (chiều nghịch) cho đến khi Qc = Kc."])

bt("Bài tập vận dụng (tr. 50–51) — Oxy hoá SO₂: tính Kp, Qp và ΔG",
   "Xét sự oxy hoá SO₂ trong sản xuất acid sulfuric: 2SO₂(k) + O₂(k) ⇌ 2SO₃(k). Ở 298K, tốc độ phản ứng quá chậm, vì thế người ta tiến hành ở nhiệt độ cao hơn. Hãy: "
   "a) Tính Kp ở 298K và ở 973K? Cho biết ΔG⁰₂₉₈ = −141,6 kJ/mol và ΔG⁰₉₇₃ = −12,12 kJ/mol. "
   "b) Trong bình kín: P(SO₂) = 0,50 atm; P(O₂) = 0,010 atm; P(SO₃) = 0,10 atm giữ ở 25°C và 700°C. Ở cả hai nhiệt độ này, nếu phản ứng xảy ra thì tiến đến trạng thái cân bằng theo chiều nào? "
   "c) Tính ΔG của hệ ở câu b tại mỗi nhiệt độ.",
   ["a) Tính Kp ở 2 nhiệt độ: áp dụng ΔG⁰ = −RT·lnK, tức lnKp = −ΔG⁰/RT. Ở 298K, số mũ là −ΔG⁰/RT = −(−141,6 kJ/mol × 1000 J/1 kJ)/(8,31 J/mol.K × 298 K) = 57,2 ⇒ Kp = e⁵⁷·² = 7·10²⁴.",
    "Ở 973K, số mũ là −(−12,12 kJ/mol × 1000)/(8,31 × 973) = 1,5 ⇒ Kp = e¹·⁵ = 4,5.",
    "b) Tính giá trị của Qp: Qp = P(SO₃)²/(P(SO₂)² × P(O₂)) = 0,10²/(0,50² × 0,010) = 4,0.",
    "Vì Qp < Kp ở cả hai nhiệt độ nên có nhiều SO₃ tạo thành hơn, cho đến khi Qp tương đương với Kp. Tuy nhiên, ở 298K, phản ứng hầu như chuyển về bên phải (chiều thuận) trước khi đạt trạng thái cân bằng; trong khi ở 973K, phản ứng chỉ dịch chuyển một chút sang chiều thuận.",
    "c) Tính ΔG ở trạng thái không chuẩn: ΔG₂₉₈ = ΔG⁰₂₉₈ + RT·lnQp = −141,6 kJ/mol + (8,31 J/mol.K × 1kJ/1000J × 298K × ln4,0) = −138,2 kJ/mol.",
    "ΔG₉₇₃ = ΔG⁰₉₇₃ + RT·lnQp = −12,12 kJ/mol + (8,31 × 1/1000 × 973 × ln4,0) = −0,91 kJ/mol.",
    "Thảo luận kết quả: đối với các áp suất khí ban đầu ở 973K, quá trình chỉ vừa đủ xảy ra tự phát (ΔG = −0,91 kJ/mol). Tuy vậy, người ta vẫn tiến hành phản ứng ở nhiệt độ cao cùng với một chất xúc tác để tăng mạnh tốc độ phản ứng trong thực tế sản xuất (mặc dù sản lượng cao hơn ở nhiệt độ thấp, nhưng tốc độ phản ứng lại quá chậm)."])

bt("Ví dụ (tr. 53) — Nhân phương trình với thừa số n: K' = Kⁿ",
   "(a) N₂(k) + 3H₂(k) ⇌ 2NH₃(k), Kc = 2,4·10⁻³ ở 1000°C, viết: Qc = [NH₃]²/([N₂][H₂]³) và Kc = [NH₃]²/([N₂][H₂]³)cb = 2,4·10⁻³. "
   "Nếu nhân (a) × 1/3: (1/3)N₂(k) + H₂(k) ⇌ (2/3)NH₃(k), thì K'C bằng bao nhiêu?",
   ["Q'C = ([NH₃]²/([N₂][H₂]³))cb^(1/3) và K'C = (Kc)¹ᐟ³ = (2,4·10⁻³)¹ᐟ³ = 0,13.",
    "Nói chung, nếu nhân phương trình với thừa số n thì BTTDKL và hằng số cân bằng đi kèm nâng lên thừa số n: K' = (K)ⁿ."])

bt("Ví dụ (tr. 54) — Phản ứng nghịch: K(ng) = 1/K(th)",
   "Nối tiếp ví dụ phía trên, phản ứng nghịch của (a) được viết: 2NH₃(k) ⇌ N₂(k) + 3H₂(k). Tính Kc của phản ứng nghịch ở 1000°C.",
   ["Kc(ng) = ([N₂][H₂]³/[NH₃]²)cb = 1/Kc = 1/(2,4·10⁻³) = 416,7 ở 1000°C."])

bt("Ví dụ (tr. 54) — Phản ứng nối tiếp: K tổng = K₁·K₂",
   "Trong động cơ của xe cộ, t° ~ 100°C, N₂ và O₂ tạo thành NO, sau đó phản ứng tiếp với O₂ tạo ra NO₂ – một chất ô nhiễm độc hại. Hai bước phản ứng là: "
   "(1) N₂(k) + O₂(k) ⇌ 2NO(k), Kc₁ = 4,3·10⁻²⁵;  (2) 2NO(k) + O₂(k) ⇌ 2NO₂(k), Kc₂ = 6,4·10⁹. "
   "Phản ứng tổng: N₂(k) + 2O₂(k) ⇌ 2NO₂(k). Tính Kc tổng.",
   ["Nếu 1 phản ứng là tổng của 2 hay nhiều phản ứng, thì BTTDKL hay BTHSCB sẽ bằng tích các biểu thức đó của các giai đoạn: Qc tổng = Qc₁·Qc₂ và Kc tổng = Kc₁·Kc₂.",
    "Kc tổng = (4,3·10⁻²⁵)·(6,4·10⁹) = 2,8·10⁻¹⁵."])

bt("Ví dụ (tr. 54–55) — Cân bằng dị thể CaCO₃ và quy tắc đơn vị của Q, K",
   "Xét cân bằng khi đá vôi phân huỷ thành vôi sống ở ~900°C: CaCO₃(r) ⇌ CaO(r) + CO₂(k). "
   "Theo quy tắc viết BTTDKL ban đầu: Qc = [CaO][CO₂]/[CaCO₃]. Tuy nhiên, chất rắn CaCO₃ và CaO luôn có cùng nồng độ ở nhiệt độ cho trước (cùng số mol chất trong thể tích 1L chất rắn); thể tích chất rắn rất ít thay đổi theo nhiệt độ, nên nồng độ 1 chất rắn là hằng số (tương tự với 1 chất lỏng tinh khiết). "
   "Ngoài ra: nồng độ 1,50M trở thành 1,50M/1,00M = 1,5; áp suất 0,75 atm trở thành = 0,75.",
   ["Vì chỉ quan tâm đến các nồng độ thay đổi khi phản ứng tiến đến cân bằng, các số hạng nồng độ của chất rắn và chất lỏng được liên hợp lại trong hằng số chung. Chất rắn và lỏng tinh khiết không có mặt trong BTTDKL và BTHSCB.",
    "Chẳng hạn đối với phản ứng trên: Q'C = Qc·[CaCO₃]/[CaO] = [CO₂]. Dù lượng CaCO₃, CaO có mặt là bao nhiêu thì BTTDKL của phản ứng cũng chỉ tương đương với nồng độ CO₂.",
    "Vì các số hạng trong BTTDKL biểu thị tỷ lệ của lượng chất đo được so với lượng chất ở trạng thái chuẩn (1M hoặc 1 atm) nên chúng không có đơn vị; theo đó Q và K cũng không có đơn vị."])

bt("Ví dụ (tr. 55–56) — Xác định hằng số cân bằng: H₂ + I₂ ⇌ 2HI",
   "Một khối lượng tương đương của hydro và iod được tiêm vào bình phản ứng 1,50 L ở một nhiệt độ xác định. Phản ứng sau xảy ra: H₂(k) + I₂(k) ⇌ 2HI(k). "
   "Ở trạng thái cân bằng, tìm thấy trong bình phản ứng có 1,80 mol H₂, 1,80 mol I₂ và 0,520 mol HI. Tính K của phản ứng.",
   ["Lượng các chất ở trạng thái cân bằng được biết theo mol nên phải chuyển về nồng độ mol/L: [H₂] = 1,80 mol/1,50 L = 1,20 M. Tương tự, [I₂] = 1,20 M và [HI] = 0,347 M.",
    "Đây là nồng độ các chất ở trạng thái cân bằng nên khi thay vào BTTDKL ta có Kc, và tính được: Kc = [HI]²/([H₂][I₂]) = 0,347²/(1,20 × 1,20) = 8,36·10⁻²."])

bt("Ví dụ (tr. 56–57) — Kp từ áp suất: C + CO₂ ⇌ 2CO",
   "Một bình đã rút không khí chứa một lượng nhỏ bột graphite (carbon) và được nung nóng đến 1080 K, sau đó thêm CO₂ tới áp suất 0,458 atm. Trong hệ xảy ra phản ứng tạo CO. Khi đạt cân bằng, áp suất tổng trong bình là 0,757 atm. Tính K của phản ứng.",
   ["Viết phản ứng đã cân bằng: CO₂(k) + C(r) ⇌ 2CO(k).",
    "Viết BTTDKL ở trạng thái cân bằng để tìm K: Qp = (P(CO)²/P(CO₂))cb = Kp. Các số liệu đều cho ở dạng atm nên K cần xác định là Kp; C(r) không có mặt trong Qp.",
    "Lập bảng phản ứng, đặt x là số atm của CO₂ đã phản ứng: ban đầu CO₂ = 0,458, CO = 0; biến đổi −x và +2x; ở trạng thái cân bằng CO₂ = 0,458 − x, CO = 2x (1 mol CO₂ phản ứng cho 2 mol CO tạo thành).",
    "Biết P tổng nên xác định được x theo định luật Dalton: P tổng = 0,757 atm = P(CO₂) + P(CO) = (0,458 atm − x) + 2x ⇒ x = 0,299 atm.",
    "Áp suất riêng phần ở trạng thái cân bằng: P(CO₂) = 0,458 − 0,299 = 0,159 atm; P(CO) = 2x = 0,598 atm.",
    "Thay vào Qp tìm được Kp: Kp = 0,598²/0,159 = 2,25.",
    "Nhận xét sơ bộ: nếu Kp rất lớn thì hầu như tất cả CO₂ chuyển thành CO, P tổng sẽ gấp đôi áp suất ban đầu (~1 atm); nếu Kp rất nhỏ, hầu như không có CO tạo thành, P tổng gần với áp suất ban đầu (~0,5 atm). Vì P tổng thực cho bằng 0,757 atm nằm trong khoảng các cực trị này, Kp = 2,25 là hợp lý, không quá lớn hay quá bé."])

bt("Ví dụ (tr. 57) — Chuyển đổi giữa Kp và Kc: CaCO₃",
   "Tính Kc cho phản ứng sau: CaCO₃(r) ⇌ CaO(r) + CO₂(k), Kp = 2,1·10⁻⁴ (ở 1000K).",
   ["Có 1 mol khí bên về phải, không có mol khí nào bên về trái, vì vậy Δn = 1 − 0 = 1.",
    "Tính Kc theo phương trình Kp = Kc(RT)^Δn ⇒ Kc = Kp·(RT)⁻¹ = (2,1·10⁻⁴)·(0,0821 L.atm/mol.K × 1000K)⁻¹ = 2,6·10⁻⁶."])

bt("Ví dụ (tr. 58) — Tính áp suất ở cân bằng từ Kc: 2NO ⇌ N₂ + O₂",
   "Cân bằng giữa nitric oxyd, oxy và nitrogen được mô tả bằng phương trình sau: 2NO(k) ⇌ N₂(k) + O₂(k), Kc = 2,3·10³⁰ (ở 298K). "
   "Trong khí quyển: P(O₂) = 0,209 atm và P(N₂) = 0,781 atm. Tính áp suất riêng phần của NO (một khí độc gây ô nhiễm môi trường) ở trạng thái cân bằng trong không khí mà con người hít thở hàng ngày.",
   ["Vì Δn (khí) = 0, nên theo hệ thức Kp = Kc: Kp = Kc = 2,3·10³⁰ = (P(N₂)·P(O₂))/P(NO)² = (0,781 × 0,209)/P(NO)².",
    "⇒ P(NO) = 2,7·10⁻¹⁶ atm."])

bt("Ví dụ (tr. 58–59) — Tính nồng độ cân bằng từ nồng độ đầu và Kc: CO + H₂O",
   "Mức độ biến đổi CO và H₂O thành CO₂ và H₂ được sử dụng để điều hoà khí trong hỗn hợp nhiên liệu. Nếu cho 0,250 mol CO và 0,125 mol H₂O vào bình phản ứng 125 mL ở 900K thì thành phần của hỗn hợp ở trạng thái cân bằng là bao nhiêu? Biết Kc = 1,56.",
   ["Phản ứng đã cân bằng là: CO(k) + H₂O(k) ⇌ CO₂(k) + H₂(k). BTTDKL: Qc = ([CO₂][H₂])/([CO][H₂O]).",
    "Tính nồng độ ban đầu: [CO] = 0,250 mol/0,125 L = 2,00 M; [H₂O] = 0,125 mol/0,125 L = 1,00 M.",
    "Lập bảng phản ứng, đặt x = nồng độ đã phản ứng: ở trạng thái cân bằng [CO] = 2,00 − x; [H₂O] = 1,00 − x; [CO₂] = [H₂] = x.",
    "Thay các giá trị ở cân bằng vào Qc để có Kc đã biết: Kc = x·x/((2,00 − x)(1,00 − x)) = x²/(x² − 3,00x + 2,00) = 1,56.",
    "Sắp xếp lại, thu được dạng phương trình bậc 2: 0,56x² − 4,68x + 3,12 = 0. Giải phương trình này, được x = 7,60 M và x = 0,73 M.",
    "Giá trị x = 7,60 M không có ý nghĩa hóa học vì nó lớn hơn nồng độ ban đầu. Vì vậy, x = 0,73 M, và tính: [CO]cb = 2,00 − 0,73 = 1,27 M; [H₂O]cb = 1,00 − 0,73 = 0,27 M; [CO₂]cb = [H₂]cb = x = 0,73 M.",
    "Kiểm tra lại: Kc = (0,73 × 0,73)/(1,27 × 0,27) = 1,6; kết quả đúng vì 1,6 là trong phạm vi làm tròn của 1,56."])

bt("Ví dụ (tr. 59–60) — Xác định chiều phản ứng và nồng độ cân bằng: CH₄ + H₂S",
   "Hai thành phần của khí tự nhiên (CH₄ và H₂S) cần được nghiên cứu để tạo ra các sản phẩm (CS₂ và H₂) dựa theo phản ứng: CH₄(k) + 2H₂S(k) ⇌ CS₂(k) + 4H₂(k). "
   "Trong một thí nghiệm, cho 1,00 mol CH₄; 1,00 mol CS₂; 2,00 mol H₂S và 2,00 mol H₂ được trộn lẫn trong bình 250 mL ở 960°C. Ở nhiệt độ này, phản ứng có Kc = 0,036. "
   "a) Phản ứng sẽ tiến triển theo hướng nào để đạt trạng thái cân bằng. "
   "b) Bằng phép phân tích, người ta tìm thấy [H₂] = 1,76 M ở trạng thái cân bằng. Vậy, nồng độ của các chất khác là bao nhiêu?",
   ["a) Tính nồng độ ban đầu: [CH₄] = 1,00 mol/0,250 L = 4,00 M. Tương tự, [H₂S] = 8,00 M; [CS₂] = 4,00 M và [H₂] = 8,00 M.",
    "Tính BTTDKL: Qc = ([CS₂][H₂]⁴)/([CH₄][H₂S]²) = (4,00 × 8,00⁴)/(4,00 × 8,00²) = 64,0.",
    "So sánh Qc và Kc: Qc > Kc (64,0 > 0,036). Vì vậy, phản ứng tiến triển về bên trái (chiều nghịch), nồng độ chất đầu sẽ tăng và sản phẩm sẽ giảm.",
    "b) Lập bảng phản ứng với x = [CS₂] đã giảm do phản ứng (ghi −x) hay [CH₄] được tạo thành (ghi +x): ở trạng thái cân bằng [CH₄] = 4,00 + x; [H₂S] = 8,00 + 2x; [CS₂] = 4,00 − x; [H₂] = 8,00 − 4x.",
    "Tính x: biết [H₂]cb = 1,76 = 8,00 − 4x ⇒ x = 1,56 M.",
    "[CS₂]cb = 4,00 − 1,56 = 2,44 M; [CH₄]cb = 4,00 + 1,56 = 5,56 M; [H₂S]cb = 8,00 + 2 × 1,56 = 11,12 M.",
    "Kiểm tra giá trị Kc từ các giá trị vừa tìm được: Kc = (2,44 × 1,76⁴)/(5,56 × 11,12²) = 0,0341 ≈ 0,036."])

bt("Ví dụ (tr. 61–62) — Giả thiết đơn giản hoá (5%): phân hủy phosgene COCl₂",
   "Phosgen là 1 chất độc chiến tranh (đã bị cấm theo Hiệp ước Geneva) phân huỷ bởi phản ứng: COCl₂(k) ⇌ CO(k) + Cl₂(k), Kc = 8,3·10⁻⁴ (ở 360°C). "
   "Tính [CO], [Cl₂] và [COCl₂] khi những lượng sau đây của phosgen phân huỷ và đạt đến trạng thái cân bằng trong bình 10,0 L: a) 5,00 mol COCl₂;  b) 0,100 mol COCl₂.",
   ["a) BTTDKL: Qc = ([CO][Cl₂])/[COCl₂]. Tính [COCl₂]ban đầu = 5,00 mol/10,0 L = 0,500 M. Lập bảng phản ứng với x = [COCl₂] đã phản ứng: ở cân bằng [COCl₂] = 0,500 − x; [CO] = [Cl₂] = x.",
    "Qc = x·x/(0,500 − x) = Kc = 8,3·10⁻⁴. Vì K nhỏ, phản ứng không tiến triển mạnh sang phải, nên giả thiết x << 0,500 M ⇒ 0,500 − x ≈ 0,500 M, theo đó x²/0,500 = 8,3·10⁻⁴ ⇒ x = 2,0·10⁻².",
    "Kiểm tra giả thiết: (2,0·10⁻²/0,500) × 100 = 4%, nhỏ hơn 5%. Vì vậy, giả thiết đúng (thỏa mãn giả thiết 5%).",
    "Tính tiếp: [CO]cb = [Cl₂]cb = x = 2,0·10⁻² M; [COCl₂]cb = 0,500 − x = 0,480 M.",
    "b) Đối với trường hợp 0,100 mol COCl₂: [COCl₂]ban đầu = 0,100 mol/10,0 L = 0,0100 M. Qc = x²/(0,0100 − x) = Kc = 8,3·10⁻⁴.",
    "Nếu giả thiết 0,0100 M − x ≈ 0,0100 M và giải: x²/0,0100 = 8,3·10⁻⁴ ⇒ x = 2,9·10⁻³.",
    "Kiểm tra giả thiết 5%: (2,9·10⁻³/0,0100) × 100 = 29% > 5%, vậy giả thiết sai. Phải giải phương trình bậc 2: x² + 8,3·10⁻⁴x − 8,3·10⁻⁶ = 0, tìm được 1 giá trị có nghĩa: x = 2,5·10⁻³ M.",
    "Và xác định: [CO]cb = [Cl₂]cb = 2,5·10⁻³ M; [COCl₂]cb = 1,00·10⁻² M − x = 7,5·10⁻³ M."])

bt("Ví dụ (tr. 63–64) — Sự dịch chuyển cân bằng khi thêm Cl₂: PCl₃ + Cl₂ ⇌ PCl₅",
   "Xét cân bằng sau được thiết lập ở 523K: PCl₃(k) + Cl₂(k) ⇌ PCl₅(k), Qc = [PCl₅]/([PCl₃][Cl₂]) = Kc = 24,0. "
   "Trạng thái cân bằng ban đầu được xác lập bởi các nồng độ: [PCl₃] = 0,200 M; [Cl₂] = 0,125 M; và [PCl₅] = 0,600 M. Nếu thêm 0,075 M Cl₂, cân bằng dịch chuyển thế nào và nồng độ mới ra sao?",
   ["Vì Kc chỉ phụ thuộc vào nhiệt độ nên ở T = const (= 523K), nếu tăng nồng độ PCl₃ hoặc Cl₂ (các chất đầu) thì cân bằng sẽ chuyển dịch sang phải tạo ra thêm PCl₅ (sản phẩm) để giữ Kc = const.",
    "Kc (cân bằng ban đầu) = 0,600/(0,200 × 0,125) = 24,0.",
    "Nếu thêm 0,075 M Cl₂, cân bằng sẽ chuyển dịch sang phải để tiêu thụ (làm giảm) nồng độ Cl₂, tăng thêm [PCl₅], và một trạng thái cân bằng mới được thiết lập. Thực nghiệm cho biết, ở trạng thái cân bằng mới [PCl₅] = 0,637 M; [Cl₂] = 0,163 M và [PCl₃] = 0,163 M, nên: Kc (mới) = 0,637/(0,163 × 0,163) = 24,0.",
    "Giá trị Kc không thay đổi, nhưng [Cl₂] thêm vào (0,075 M) cũng chỉ tiêu thụ được: [Cl₂]tiêu thụ = ([Cl₂]cân bằng ban đầu + [Cl₂]thêm vào) − [Cl₂]cân bằng mới = (0,125 + 0,075) − 0,163 = 0,037 M (< 0,075 M), nghĩa là không loại trừ được hoàn toàn nồng độ Cl₂ mới thêm vào."])

make_pdf(B, "F:/repo/uni/bai-tap-chuong/Chuong-7.pdf", "Chương 7 — Tốc độ phản ứng và cân bằng hóa học")
print("done Chuong-7.pdf")
