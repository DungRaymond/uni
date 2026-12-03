export const subjects = [
  ['ly-duoc', 'Lý - Dược', '#0369a1', '#e0f2fe', 'Vật lý và lý sinh ứng dụng trong Y Dược.'],
  ['y-duoc', 'Modul Y - Dược', '#6d28d9', '#ede9fe', 'Sinh lý, sinh lý bệnh và miễn dịch theo đề cương Modul Y dược cơ sở 1.'],
  ['hoa-duoc', 'Hóa Vô cơ - Dược', '#0f766e', '#ccfbf1', 'Hóa đại cương và vô cơ theo đề cương và bài giảng của môn.'],
];

const y = 'modul_y_duoc/';
const outline = `${y}2026 -  ĐCCT Modul YDCS 1.docx, mục 9`;
const blood = `${y}Máu và RL tạo máu.pptx`;
const pdf = (folder, id, pages) => `${folder}/${id}.pdf, tr. PDF ${pages}`;
const ly = (id, pages) => pdf('ly_duoc', id, pages);
const hoa = (id, pages) => pdf('hoa_vo_co_duoc', id, pages);
export const lessons = {
  'ly-duoc': [
    ['chat-luu', 'Cơ học chất lưu và ứng dụng trong ngành dược', ly('c7f1e559b92e95e1e600e1a5840d2f811250f98b', '4–13'), [
      ['Dòng chảy trong ống', 'Lưu lượng thể tích là thể tích qua tiết diện trong một đơn vị thời gian. Với dòng ổn định và chất lỏng không nén được, lưu lượng qua hai tiết diện bằng nhau; dòng nhanh hơn ở tiết diện nhỏ hơn. Bernoulli liên hệ áp suất, vận tốc và độ cao trong mô hình chất lưu lý tưởng.'],
      ['Mặt phân cách', 'Sức căng bề mặt chi phối hình dạng giọt và hiện tượng mao dẫn. Khuếch tán do chênh lệch nồng độ; thẩm thấu là sự chuyển dung môi qua màng bán thấm.'],
    ]],
    ['van-chuyen-va-adme', 'Vận chuyển vật chất và dược động học', ly('0a1c186970a67745a5be090168213b23aadbdf0d', '3–9'), [
      ['Qua màng', 'Lipid màng và protein vận chuyển quyết định đường đi của chất. Khuếch tán thuận hóa cần protein nhưng không dùng năng lượng để đi ngược gradient; vận chuyển tích cực có thể đi ngược gradient.'],
      ['Hành trình của thuốc', 'ADME gồm hấp thu, phân bố, chuyển hóa và thải trừ. Khi đọc một ví dụ dược động học, xác định quá trình đang xét thay vì gộp mọi thay đổi nồng độ vào hấp thu.'],
    ]],
    ['nhiet-dong', 'Nhiệt động lực học trong Y Dược', ly('979da1f24a4efa40b5ff20784ec70a7c12fe7057', '4, 10–11 và 14'), [
      ['Hệ và môi trường', 'Xác định biên của hệ trước khi xét trao đổi chất, nhiệt và công. Enthalpy và entropy mô tả những khía cạnh khác nhau của trạng thái; cơ thể sống trao đổi cả chất và năng lượng.'],
      ['Ổn định thuốc', 'Quan hệ Arrhenius liên hệ hằng số tốc độ với nhiệt độ tuyệt đối và năng lượng hoạt hóa. Dùng đúng điều kiện của mô hình khi ngoại suy độ ổn định; không nhầm tốc độ biến đổi với chiều thuận lợi nhiệt động.'],
    ]],
    ['sieu-am', 'Siêu âm trong Y Dược học', ly('6a7cd8d2ad767e0b9aa035d4cdd6cfe8eeec1eb0', '5–9'), [
      ['Đầu dò và sóng phản xạ', 'Tinh thể áp điện làm đầu dò phát và thu sóng siêu âm. Sóng phản xạ tại ranh giới có trở kháng âm khác nhau; thời gian hồi âm cho thông tin về độ sâu.'],
      ['Doppler', 'Dịch tần cho thông tin về chuyển động theo trục chùm sóng. Góc giữa chùm siêu âm và hướng chuyển động ảnh hưởng tín hiệu khi đánh giá dòng máu.'],
    ]],
    ['dien-va-tu', 'Điện và từ trong Y Dược học', ly('37fe1fb59772b1e668930c6d976c4c2a515dd390', '7–11'), [
      ['Tín hiệu điện sinh học', 'Bơm Na⁺/K⁺ duy trì gradient ion qua màng. ECG, EEG và EMG lần lượt ghi hoạt động điện liên quan đến tim, não và cơ.'],
      ['Điện di', 'Tiểu phân mang điện di chuyển trong điện trường; mức dịch chuyển còn phụ thuộc kích thước và môi trường. Không đánh đồng điện di với phép ghi điện sinh học.'],
    ]],
  ],
  'hoa-duoc': [
    ['dai-luong-hoa-hoc', 'Đại lượng và định luật cơ bản trong hóa học', hoa('dbb89b790938bc333f7b56f1e5c5a9577b65c149', '14 và 40–45'), [
      ['Chất và trạng thái', 'Một chất có thể tồn tại ở các trạng thái khác nhau. Luôn ghi trạng thái và điều kiện khi so sánh tính chất hoặc lập phương trình phản ứng.'],
      ['Mol và đương lượng', 'Mol biểu diễn lượng chất theo số thực thể. Đương lượng phụ thuộc phản ứng đang xét; không dùng một giá trị chung cho mọi phản ứng của cùng một chất.'],
    ]],
    ['nguyen-tu', 'Cấu tạo nguyên tử và cấu hình electron', hoa('a8bdf14f6e7358e92f560dbc131aa0cd0a151b25', '25–29'), [
      ['Orbital', 'Orbital mô tả trạng thái electron với phân bố xác suất trong không gian, không phải quỹ đạo cố định. Các orbital s, p, d có hình dạng và định hướng khác nhau.'],
      ['Cấu hình', 'Khi viết cấu hình electron, xét thứ tự mức năng lượng, giới hạn electron của từng orbital và cách điền vào các orbital cùng mức.'],
    ]],
    ['tuan-hoan', 'Bảng tuần hoàn và xu hướng của nguyên tố', hoa('36eaf57163aec9350009429749de3bef59bbc2b1', '7 và 20'), [
      ['Vị trí và electron hóa trị', 'Bảng tuần hoàn sắp xếp nguyên tố theo số hiệu nguyên tử. Cấu hình electron giúp nối vị trí của nguyên tố với tính chất hóa học.'],
      ['Xu hướng và ngoại lệ', 'Năng lượng ion hóa là năng lượng cần để lấy electron khỏi nguyên tử ở pha khí. Dùng đồ thị của bài giảng để phân biệt xu hướng theo chu kỳ với ngoại lệ cục bộ.'],
    ]],
    ['cau-tao-phan-tu', 'Liên kết, cấu trúc Lewis và hình học phân tử', hoa('d3938e796bcb3176fe76c85fb473ab6eba6087e7', '7–8 và 66') + '; ' + hoa('de5e66504e4645c09307aa8fdbeb25d8f9d1baaa', '40 và 55'), [
      ['Mô hình Lewis và VSEPR', 'Cấu trúc Lewis biểu diễn electron hóa trị. VSEPR dùng số miền electron quanh nguyên tử trung tâm để dự đoán cách sắp xếp; tên hình phân tử chỉ xét vị trí các nguyên tử.'],
      ['Mô hình orbital phân tử', 'Các orbital nguyên tử tổ hợp thành orbital phân tử liên kết và phản liên kết. Số electron ở hai nhóm quyết định bậc liên kết; electron độc thân liên quan tính thuận từ.'],
    ]],
    ['phuc-chat', 'Ion trung tâm, phối tử và cấu trúc phức chất', hoa('8c075571d993efd144cb682ff154c27df9eb104f', '5, 22 và 34') + '; ' + hoa('fb8b26624858f0817e21307ebfd588da98b5ddb6', '4–5 và 18'), [
      ['Cầu phối trí', 'Phức chất gồm ion hoặc nguyên tử trung tâm và các phối tử liên kết trực tiếp. Số phối trí đếm nguyên tử cho gắn với trung tâm, không nhất thiết bằng số phân tử phối tử.'],
      ['Hình học và trường phối tử', 'Hình học quanh tâm cho phép phân biệt một số dạng đồng phân. Trong mô hình trường tinh thể, vị trí phối tử ảnh hưởng sự tách mức năng lượng orbital d.'],
    ]],
    ['lien-phan-tu', 'Lực liên phân tử và liên kết hydro', hoa('95faf647d615dff63fa684f045278a99e8bc0c8e', '1–5'), [
      ['Tương tác giữa các phân tử', 'Lực van der Waals gồm các tương tác do lưỡng cực vĩnh viễn, lưỡng cực cảm ứng và phân tán; lực phân tán vẫn tồn tại ở phân tử không phân cực.'],
      ['Liên kết hydro', 'Nhóm cho và nhóm nhận liên kết hydro có thể hình thành mạng lưới, như trong nước đá. Phân biệt tương tác giữa các phân tử với liên kết hóa trị bên trong phân tử.'],
    ]],
    ['tinh-the', 'Phân cực ion và cấu trúc tinh thể', hoa('e6dde67c6445950fb95696b966f926b31f286574', '34–36') + '; ' + hoa('e54b70969fb28a3a10517f50e4724ce9a848c1f0', '1–2 và 11'), [
      ['Ion và độ phân cực', 'Trường điện của ion có thể làm biến dạng đám mây electron của ion bên cạnh. Mức phân cực liên hệ với mật độ điện tích của ion gây phân cực và độ dễ biến dạng của ion còn lại.'],
      ['Ô mạng và đối xứng', 'Ô mạng mô tả cách cấu trúc lặp trong không gian; bảy hệ tinh thể và 14 mạng Bravais là hai cấp phân loại khác nhau.'],
    ]],
    ['nhiet-dong-hoa-hoc', 'Enthalpy, entropy và năng lượng Gibbs', hoa('814664399708ca89b34377f8191d640eb070ad98', '14–16 và 53'), [
      ['Nhiệt phản ứng', 'Enthalpy là hàm trạng thái. Có thể dùng định luật Hess để cộng các bước phản ứng; khi đảo phương trình phải đảo dấu biến thiên enthalpy.'],
      ['Chiều biến đổi', 'Ở nhiệt độ và áp suất không đổi, biến thiên Gibbs giúp xét chiều thuận lợi. Phản ứng thuận lợi về nhiệt động vẫn có thể diễn ra chậm do rào cản động học.'],
    ]],
    ['toc-do-can-bang', 'Tốc độ phản ứng và cân bằng hóa học', hoa('8b0d5ff7ac0b999eec39a25ed8eba9a1685f7b43', '6, 20 và 35') + '; ' + hoa('8a3f44972ceb926a0aabefab92dc30a717c4e86d', '1'), [
      ['Tốc độ phản ứng', 'Tốc độ cho biết thành phần thay đổi nhanh đến đâu. Bậc phản ứng lấy từ định luật tốc độ, không tự động suy từ hệ số phương trình tổng quát.'],
      ['Cân bằng động', 'Tại cân bằng, tốc độ thuận bằng tốc độ nghịch. Thay đổi nồng độ làm hệ tiến về cân bằng mới; ở nhiệt độ cố định, sự thay đổi nồng độ không tự làm đổi hằng số cân bằng.'],
    ]],
    ['dung-dich', 'Dung dịch, độ tan và áp suất thẩm thấu', hoa('0e0e2cdf223731e3697ecf36bfb0157bf50b71c7', '4, 8 và 24'), [
      ['Dung môi, chất tan', 'Nồng độ mô tả thành phần dung dịch; độ tan cho biết giới hạn hòa tan tại điều kiện xác định. Dung dịch chưa bão hòa vẫn có thể hòa tan thêm chất tan.'],
      ['Qua màng bán thấm', 'Nếu màng cho dung môi qua nhưng giữ chất tan, chênh lệch nồng độ hiệu dụng tạo xu hướng thẩm thấu. Áp suất thẩm thấu là áp suất cần để ngăn dòng dung môi thuần.'],
    ]],
    ['dien-ly', 'Điện ly, acid–base, hệ đệm và tích số tan', hoa('df75df3c42eb7d61d918fe2799f2a027123335f9', '15, 48–50 và 55'), [
      ['Acid–base và hệ đệm', 'Theo Brønsted–Lowry, acid cho proton và base nhận proton. Hệ đệm dùng một cặp liên hợp để hạn chế thay đổi pH khi thêm một lượng nhỏ acid hoặc base.'],
      ['Cân bằng hòa tan', 'Tích số tan mô tả cân bằng của chất ít tan với các ion. So sánh tích ion với tích số tan để nhận biết dung dịch dưới bão hòa, bão hòa hay có xu hướng kết tủa.'],
    ]],
    ['dien-hoa', 'Oxi hóa–khử, pin Galvani và thế điện cực', hoa('f9724da88dadc9baf9b21765ec30fe3b509de54a', '15 và 20') + '; ' + hoa('8a3f44972ceb926a0aabefab92dc30a717c4e86d', '5'), [
      ['Hai bán phản ứng', 'Oxi hóa xảy ra ở anode, khử xảy ra ở cathode. Trong pin Galvani, electron đi qua mạch ngoài từ anode tới cathode; dòng ion qua cầu muối duy trì cân bằng điện tích.'],
      ['Thế của pin', 'Tính hiệu điện thế từ thế khử cathode trừ thế khử anode. Khi điều kiện khác chuẩn, xét hoạt độ hoặc nồng độ phù hợp thay vì dùng nguyên giá trị chuẩn.'],
    ]],
  ],
  'y-duoc': [
    ['de-cuong', 'Phạm vi học phần Modul Y dược cơ sở 1', outline, [
      ['Nền tảng', 'Đề cương bắt đầu từ chức năng cơ thể, nội môi, bệnh nguyên và bệnh sinh; sau đó học màng tế bào, điện thế, dịch cơ thể, nước và điện giải.'],
      ['Máu và cân bằng', 'Các bài tiếp theo gồm chức năng máu, rối loạn tạo máu, thăng bằng acid–base và điều nhiệt.'],
      ['Viêm và miễn dịch', 'Phạm vi gồm viêm, đáp ứng miễn dịch, cơ quan và tế bào miễn dịch, lympho B, bổ thể, lympho T và bệnh lý miễn dịch. Đề cương xác định phạm vi; không thay thế bài giảng cho chủ đề chưa có nguồn chi tiết.'],
    ]],
    ['noi-moi', 'Cơ thể sống và hằng tính nội môi', `${y}Cử nhân- Đại cương cơ thể người sửa 10.2026.pptx, slide 2–5 và phần Điều hòa chức năng`, [
      ['Từ tế bào đến cơ thể', 'Tế bào là đơn vị cấu tạo cơ bản. Các tế bào cùng chất gian bào hợp thành mô; nhiều mô phối hợp tạo cơ quan, và các cơ quan hoạt động trong hệ chức năng.'],
      ['Hằng tính nội môi', 'Các biến số của môi trường bên trong được duy trì trong giới hạn phù hợp, không phải giữ bất biến. Điều hòa ngược âm làm giảm sai lệch; điều hòa ngược dương khuếch đại biến đổi cho tới khi quá trình được kết thúc.'],
    ]],
    ['benh-nguyen', 'Bệnh nguyên, bệnh sinh và vòng xoắn bệnh lý', `${y}Bệnh nguyên Benh sinh.pptx, slide 14–22`, [
      ['Nguyên nhân và điều kiện', 'Bệnh nguyên học hỏi nguyên nhân và điều kiện nào làm bệnh phát sinh. Có nguyên nhân không đồng nghĩa chắc chắn có hậu quả; một bệnh có thể có nhiều nguyên nhân.'],
      ['Cơ chế diễn biến', 'Bệnh sinh học hỏi bệnh khởi phát, tiến triển và kết thúc như thế nào. Khi hậu quả của khâu sau quay lại làm nặng khâu trước, quá trình có thể tự duy trì thành vòng xoắn bệnh lý.'],
    ]],
    ['mang-te-bao', 'Trao đổi chất qua màng tế bào', `${y}Trao đổi chất qua màng TB YDK.pptx, slide 3–22`, [
      ['Cấu trúc và tính chọn lọc', 'Lớp phospholipid kép là hàng rào; protein kênh và chất mang tạo đường đi chọn lọc cho ion và các chất phân cực.'],
      ['Các cơ chế vận chuyển', 'Khuếch tán đi theo gradient; khuếch tán thuận hóa vẫn thụ động dù cần protein. Vận chuyển tích cực nguyên phát dùng ATP trực tiếp; vận chuyển thứ phát khai thác gradient của chất khác. Nhập bào và xuất bào dùng túi màng.'],
    ]],
    ['dien-the-mang', 'Điện thế nghỉ và điện thế hoạt động', `${y}Điện thế màng điện thế hd GUI sv.pptx, slide 4–14`, [
      ['Điện thế nghỉ', 'Chênh lệch nồng độ ion và tính thấm chọn lọc tạo chênh lệch điện thế qua màng. Điện thế Nernst là điện thế cân bằng của một ion; điện thế màng chịu ảnh hưởng của nhiều ion. Bơm Na⁺/K⁺ duy trì gradient nồng độ.'],
      ['Điện thế hoạt động', 'Khi màng tế bào kích thích được đạt ngưỡng, độ dẫn ion thay đổi nhanh, tạo khử cực rồi tái cực và có thể có ưu phân cực. Dòng điện cục bộ kích thích vùng màng kế bên, giúp tín hiệu lan truyền.'],
    ]],
    ['dich-co-the', 'Dịch cơ thể, nước và điện giải', `${y}Dịch và  RL chuyển hóa nước.pptx, slide 5–10 và 19–31`, [
      ['Các khoang dịch', 'Dịch nội bào nằm trong tế bào. Dịch ngoại bào gồm huyết tương, dịch kẽ và các dịch chuyên biệt. Màng tế bào ngăn khoang nội bào với ngoại bào; thành mao mạch ngăn huyết tương với dịch kẽ.'],
      ['Mất nước và phù', 'Khi phân loại mất nước, cần xét tương quan nước với chất điện giải, không chỉ tổng lượng nước mất. Phù là tích dịch quá mức ở mô kẽ; tràn dịch là tích dịch trong khoang cơ thể. Dẫn lưu bạch huyết là một yếu tố chi phối lượng dịch kẽ.'],
    ]],
    ['mau-tao-mau', 'Máu, tạo máu và cầm máu', `${blood}, slide 3–10 và 64–67`, [
      ['Các thành phần của máu', 'Máu vận chuyển khí, chất dinh dưỡng và hormon. Hồng cầu mang hemoglobin; bạch cầu tham gia bảo vệ; tiểu cầu tham gia cầm máu. Tủy xương tạo các dòng tế bào máu.'],
      ['Liên hệ chức năng và rối loạn', 'Cung cấp oxy cho mô là tín hiệu quan trọng trong điều hòa sinh hồng cầu. Khi tiểu cầu giảm, chức năng tạo nút tiểu cầu bị ảnh hưởng, làm tăng nguy cơ chảy máu.'],
    ]],
    ['chuyen-hoa', 'Chuyển hóa glucid, lipid và protein', `${y}Chuyển hóa và RLCH.pdf, tr. PDF 7–20`, [
      ['Ba nhóm chất', 'Phân biệt chuyển hóa glucid, lipid và protein: glucid cung cấp glucose; lipid tham gia dự trữ năng lượng và cấu tạo; protein cung cấp acid amin cho cấu trúc và chức năng.'],
      ['Cách học rối loạn chuyển hóa', 'Với mỗi nhóm chất, lần lượt xác định dạng vận chuyển hoặc dự trữ, cơ chế điều hòa và hậu quả khi cân bằng bị phá vỡ. Không suy từ một chỉ số đơn lẻ sang chẩn đoán.'],
    ]],
    ['chuyen-hoa-nang-luong', 'Chuyển hóa và tiêu hao năng lượng', `${y}Chuyển hóa năng lượng 2026.pptx, slide 2–7`, [
      ['Các dạng và nhu cầu năng lượng', 'Hóa năng có thể chuyển thành công cơ học, công điện, công thẩm thấu và nhiệt. Nhu cầu sử dụng năng lượng gồm duy trì chức năng cơ bản, tiêu hóa, vận cơ, điều nhiệt, tăng trưởng và sinh sản.'],
      ['Đo tiêu hao', 'Đo trực tiếp dựa vào nhiệt do cơ thể tỏa ra. Đo gián tiếp suy ra tiêu hao từ trao đổi khí và điều kiện chuyển hóa; cần phân biệt mức chuyển hóa cơ sở với mức khi vận động.'],
    ]],
    ['dap-ung-mien-dich', 'Miễn dịch bẩm sinh và thích ứng', `${y}Chốt ĐCMD - Gui SV.pptx, slide 14–25`, [
      ['Bẩm sinh', 'Da và niêm mạc là hàng rào đầu tiên. Tế bào thực bào và các yếu tố hòa tan tham gia đáp ứng sớm.'],
      ['Thích ứng', 'Đáp ứng thích ứng nhận diện kháng nguyên có tính đặc hiệu; lympho B liên quan kháng thể, lympho T liên quan đáp ứng qua trung gian tế bào. Miễn dịch chủ động do cơ thể tạo đáp ứng; miễn dịch thụ động do nhận kháng thể có sẵn.'],
    ]],
    ['do-huyet-ap', 'Huyết áp động mạch và thực hành đo', `${y}Thực hành đo HA Gui SV.pdf, tr. PDF 5–9 và 13–23`, [
      ['Hai trị số', 'Huyết áp tâm thu là trị số cao nhất và huyết áp tâm trương là trị số thấp nhất trong chu kỳ tim. Đọc cùng đơn vị mmHg và ghi lại cả cặp trị số.'],
      ['Sai số đo', 'Tư thế, mức cánh tay, băng quấn và điều kiện nghỉ có thể ảnh hưởng kết quả. Trong phương pháp nghe, thời điểm xuất hiện và mất tiếng Korotkoff giúp xác định hai trị số; không dùng một lần đo riêng lẻ để chẩn đoán.'],
    ]],
  ],
};

export const exercises = {
  'hoa-duoc': [
    ['bai-lewis', 'Viết công thức Lewis của NF₃', hoa('763eabbacbb41709230a4b653b91ac3eb9810536', '7'), [
      ['Đề ôn tập', 'Viết công thức Lewis cho phân tử nitơ triflorua.'],
      ['Giải thích', 'NF₃ có 26 electron hóa trị. Đặt N ở tâm và tạo ba liên kết đơn N–F; mỗi F nhận ba cặp electron không liên kết, còn N giữ một cặp. Cách biểu diễn này cho điện tích hình thức bằng 0 trên các nguyên tử.'],
    ]],
    ['bai-tuan-hoan', 'So sánh bán kính nguyên tử trong bảng tuần hoàn', hoa('238b981c4e47766be19300ed9f41b457c126dce7', '4'), [
      ['Đề ôn tập', 'Nêu xu hướng bán kính nguyên tử theo chu kỳ và nhóm.'],
      ['Giải thích', 'Bán kính nhìn chung giảm từ trái sang phải trong một chu kỳ vì điện tích hạt nhân hiệu dụng tăng. Đi xuống nhóm, thêm lớp electron nên bán kính nhìn chung tăng. Đây là xu hướng, cần so cùng loại bán kính.'],
    ]],
    ['bai-dong-phan-phuc', 'Phân biệt đồng phân hình học của phức chất', hoa('d1d645ecaa635facad0fecc24d01e073a47f255f', '8'), [
      ['Đề ôn tập', 'Giải thích đồng phân hình học bằng ví dụ phức vuông phẳng MA₂B₂.'],
      ['Giải thích', 'Dạng cis có hai phối tử A kề nhau, dạng trans có hai phối tử A đối diện nhau. Hai dạng giữ nguyên công thức và liên kết giữa trung tâm với từng phối tử, nhưng khác cách sắp xếp trong không gian.'],
    ]],
    ['bai-enthalpy', 'Enthalpy là gì và dùng khi nào?', hoa('8cbce3e6dc188db0bac9ccd9db0affe3e6c57968', '4'), [
      ['Đề ôn tập', 'Định nghĩa enthalpy và giải thích vai trò trong nhiệt động hóa học.'],
      ['Giải thích', 'Enthalpy là hàm trạng thái H = U + pV. Với hệ kín ở áp suất không đổi và chỉ có công giãn nở, biến thiên enthalpy bằng nhiệt trao đổi; dấu âm tương ứng hệ tỏa nhiệt.'],
    ]],
    ['bai-bac-phan-ung', 'Suy bậc phản ứng từ thay đổi nồng độ', hoa('8a3f44972ceb926a0aabefab92dc30a717c4e86d', '1, câu 1b'), [
      ['Đề ôn tập', 'Tăng riêng nồng độ mỗi chất phản ứng lên gấp đôi đều làm tốc độ tăng gấp đôi. Suy bậc riêng và bậc tổng.'],
      ['Giải thích', 'Mỗi chất có bậc riêng bằng 1 vì 2 mũ 1 = 2. Tổng bậc là 2; dạng định luật tốc độ là v = k[A][B]. Không lấy hệ số từ phương trình tổng quát để thay cho số mũ thực nghiệm.'],
    ]],
  ],
  'y-duoc': [
    ['tao-hong-cau', 'Yếu tố điều hòa tốc độ tạo hồng cầu', `${blood}, slide 64`, [
      ['Đề ôn tập', 'Trong các yếu tố được đưa ra ở cuối bài, yếu tố nào là tín hiệu quan trọng điều hòa sự tạo hồng cầu?'],
      ['Giải thích', 'Mức cung cấp oxy cho mô. Thiếu oxy mô kích thích đáp ứng erythropoietin, qua đó tăng tạo hồng cầu.'],
    ]],
    ['giam-tieu-cau', 'Hậu quả trực tiếp khi giảm tiểu cầu', `${blood}, slide 65–67`, [
      ['Đề ôn tập', 'Giảm tiểu cầu liên hệ trực tiếp với thiếu máu, chảy máu hay suy giảm đáp ứng miễn dịch?'],
      ['Giải thích', 'Chảy máu. Tiểu cầu góp phần tạo nút cầm máu ban đầu; số lượng giảm làm suy giảm chức năng này.'],
    ]],
  ],
};
