export type MindmapNode = {
  id: string;
  label: string;
  kind: string;
  lesson: string;
  position?: readonly [number, number];
  hub?: boolean;
  cluster?: string;
};

export type MindmapEdge = {
  from: string;
  relation: string;
  to: string;
  kind?: 'branch' | 'trend' | 'reaction';
  route?: readonly [number, number];
};

export type Mindmap = {
  nodes: MindmapNode[];
  edges: MindmapEdge[];
  canvas?: { width: number; height: number };
};

export const mindmaps: Record<string, Mindmap> = {
  'ly-duoc': {
    nodes: [
      { id: 'lumen', label: 'Lòng mạch', kind: 'Cấu trúc', lesson: 'chat-luu' },
      { id: 'radius', label: 'Bán kính mạch', kind: 'Đại lượng', lesson: 'chat-luu' },
      { id: 'pressure', label: 'Chênh lệch áp suất', kind: 'Đại lượng', lesson: 'chat-luu' },
      { id: 'flow', label: 'Lưu lượng máu', kind: 'Đại lượng', lesson: 'chat-luu' },
      { id: 'membrane', label: 'Màng tế bào', kind: 'Cấu trúc', lesson: 'van-chuyen-va-adme' },
      { id: 'concentration', label: 'Gradient nồng độ', kind: 'Đại lượng', lesson: 'van-chuyen-va-adme' },
      { id: 'transport', label: 'Vận chuyển chất', kind: 'Quá trình', lesson: 'van-chuyen-va-adme' },
      { id: 'drug', label: 'Thuốc', kind: 'Đối tượng', lesson: 'van-chuyen-va-adme' },
      { id: 'adme', label: 'Hành trình ADME', kind: 'Quá trình', lesson: 'van-chuyen-va-adme' },
      { id: 'temperature', label: 'Nhiệt độ', kind: 'Đại lượng', lesson: 'nhiet-dong' },
      { id: 'degradation', label: 'Tốc độ phân hủy', kind: 'Đại lượng', lesson: 'nhiet-dong' },
      { id: 'probe', label: 'Đầu dò áp điện', kind: 'Thiết bị', lesson: 'sieu-am' },
      { id: 'ultrasound', label: 'Sóng siêu âm', kind: 'Hiện tượng', lesson: 'sieu-am' },
      { id: 'echo', label: 'Sóng phản xạ', kind: 'Tín hiệu', lesson: 'sieu-am' },
      { id: 'electricField', label: 'Điện trường', kind: 'Điều kiện', lesson: 'dien-va-tu' },
      { id: 'chargedParticle', label: 'Tiểu phân mang điện', kind: 'Đối tượng', lesson: 'dien-va-tu' },
      { id: 'electrophoresis', label: 'Điện di', kind: 'Quá trình', lesson: 'dien-va-tu' },
    ],
    edges: [
      { from: 'lumen', relation: 'có bán kính', to: 'radius' },
      { from: 'radius', relation: 'ảnh hưởng', to: 'flow' },
      { from: 'pressure', relation: 'tạo động lực cho', to: 'flow' },
      { from: 'membrane', relation: 'kiểm soát', to: 'transport' },
      { from: 'concentration', relation: 'tạo động lực cho', to: 'transport' },
      { from: 'transport', relation: 'tác động đến', to: 'drug' },
      { from: 'drug', relation: 'trải qua', to: 'adme' },
      { from: 'temperature', relation: 'ảnh hưởng', to: 'degradation' },
      { from: 'probe', relation: 'phát và thu', to: 'ultrasound' },
      { from: 'ultrasound', relation: 'tạo', to: 'echo' },
      { from: 'electricField', relation: 'làm dịch chuyển', to: 'chargedParticle' },
      { from: 'chargedParticle', relation: 'tham gia', to: 'electrophoresis' },
    ],
  },
  'y-duoc': {
    nodes: [
      { id: 'cell', label: 'Tế bào', kind: 'Cấu trúc', lesson: 'mang-te-bao' },
      { id: 'membrane', label: 'Màng tế bào', kind: 'Cấu trúc', lesson: 'mang-te-bao' },
      { id: 'ionGradient', label: 'Gradient ion', kind: 'Đại lượng', lesson: 'dien-the-mang' },
      { id: 'membranePotential', label: 'Điện thế màng', kind: 'Đại lượng', lesson: 'dien-the-mang' },
      { id: 'actionPotential', label: 'Điện thế hoạt động', kind: 'Tín hiệu', lesson: 'dien-the-mang' },
      { id: 'homeostasis', label: 'Hằng tính nội môi', kind: 'Trạng thái', lesson: 'noi-moi' },
      { id: 'negativeFeedback', label: 'Điều hòa ngược âm', kind: 'Cơ chế', lesson: 'noi-moi' },
      { id: 'blood', label: 'Máu', kind: 'Dịch cơ thể', lesson: 'mau-tao-mau' },
      { id: 'redCell', label: 'Hồng cầu', kind: 'Tế bào', lesson: 'mau-tao-mau' },
      { id: 'hemoglobin', label: 'Hemoglobin', kind: 'Phân tử', lesson: 'mau-tao-mau' },
      { id: 'tissueOxygen', label: 'Cung cấp oxy mô', kind: 'Quá trình', lesson: 'mau-tao-mau' },
      { id: 'erythropoietin', label: 'Erythropoietin', kind: 'Điều hòa', lesson: 'mau-tao-mau' },
      { id: 'platelet', label: 'Tiểu cầu', kind: 'Tế bào', lesson: 'mau-tao-mau' },
      { id: 'hemostasis', label: 'Cầm máu', kind: 'Quá trình', lesson: 'mau-tao-mau' },
      { id: 'bCell', label: 'Lympho B', kind: 'Tế bào', lesson: 'dap-ung-mien-dich' },
      { id: 'plasmaCell', label: 'Tương bào', kind: 'Tế bào', lesson: 'dap-ung-mien-dich' },
      { id: 'antibody', label: 'Kháng thể', kind: 'Phân tử', lesson: 'dap-ung-mien-dich' },
      { id: 'heartCycle', label: 'Chu kỳ tim', kind: 'Quá trình', lesson: 'do-huyet-ap' },
      { id: 'artery', label: 'Động mạch', kind: 'Cấu trúc', lesson: 'do-huyet-ap' },
      { id: 'bloodPressure', label: 'Huyết áp', kind: 'Đại lượng', lesson: 'do-huyet-ap' },
      { id: 'diseaseCause', label: 'Bệnh nguyên', kind: 'Nguyên nhân', lesson: 'benh-nguyen' },
      { id: 'diseaseProcess', label: 'Quá trình bệnh', kind: 'Quá trình', lesson: 'benh-nguyen' },
      { id: 'diseaseOutcome', label: 'Hậu quả', kind: 'Kết quả', lesson: 'benh-nguyen' },
      { id: 'nutrient', label: 'Chất dinh dưỡng', kind: 'Đối tượng', lesson: 'chuyen-hoa' },
      { id: 'metabolism', label: 'Chuyển hóa', kind: 'Quá trình', lesson: 'chuyen-hoa' },
      { id: 'chemicalEnergy', label: 'Hóa năng', kind: 'Dạng năng lượng', lesson: 'chuyen-hoa-nang-luong' },
    ],
    edges: [
      { from: 'cell', relation: 'được bao bởi', to: 'membrane' },
      { from: 'membrane', relation: 'duy trì', to: 'ionGradient' },
      { from: 'ionGradient', relation: 'góp phần tạo', to: 'membranePotential' },
      { from: 'membranePotential', relation: 'khi đạt ngưỡng tạo', to: 'actionPotential' },
      { from: 'negativeFeedback', relation: 'ổn định', to: 'homeostasis' },
      { from: 'blood', relation: 'chứa', to: 'redCell' },
      { from: 'redCell', relation: 'chứa', to: 'hemoglobin' },
      { from: 'hemoglobin', relation: 'tham gia', to: 'tissueOxygen' },
      { from: 'tissueOxygen', relation: 'điều hòa tiết', to: 'erythropoietin' },
      { from: 'erythropoietin', relation: 'kích thích tạo', to: 'redCell' },
      { from: 'blood', relation: 'chứa', to: 'platelet' },
      { from: 'platelet', relation: 'tham gia', to: 'hemostasis' },
      { from: 'bCell', relation: 'biệt hóa thành', to: 'plasmaCell' },
      { from: 'plasmaCell', relation: 'tiết', to: 'antibody' },
      { from: 'heartCycle', relation: 'gây biến thiên', to: 'bloodPressure' },
      { from: 'artery', relation: 'là nơi đo', to: 'bloodPressure' },
      { from: 'diseaseCause', relation: 'khởi phát', to: 'diseaseProcess' },
      { from: 'diseaseProcess', relation: 'tạo ra', to: 'diseaseOutcome' },
      { from: 'diseaseOutcome', relation: 'có thể làm nặng', to: 'diseaseProcess' },
      { from: 'nutrient', relation: 'được biến đổi qua', to: 'metabolism' },
      { from: 'metabolism', relation: 'chuyển hóa thành', to: 'chemicalEnergy' },
    ],
  },
  'hoa-duoc': {
    canvas: { width: 1640, height: 1100 },
    nodes: [
      { id: 'metals', label: 'Kim loại', kind: 'Nhóm chất', lesson: 'tuan-hoan', position: [285, 225], hub: true },
      { id: 'valence', label: 'Electron hóa trị', kind: 'Cấu hình', lesson: 'nguyen-tu', position: [118, 111], cluster: 'metals' },
      { id: 'ionization', label: 'Năng lượng ion hóa', kind: 'Đại lượng', lesson: 'tuan-hoan', position: [285, 64], cluster: 'metals' },
      { id: 'transition', label: 'Kim loại d', kind: 'Nhóm nguyên tố', lesson: 'phuc-chat', position: [455, 112], cluster: 'metals' },
      { id: 'lattice', label: 'Mạng tinh thể', kind: 'Cấu trúc', lesson: 'tinh-the', position: [96, 225], cluster: 'metals' },
      { id: 'anode', label: 'Anode: oxi hóa', kind: 'Điện cực', lesson: 'dien-hoa', position: [104, 324], cluster: 'metals' },
      { id: 'copper', label: 'Cu', kind: 'Đơn chất', lesson: 'dien-hoa', position: [284, 382], cluster: 'metals' },
      { id: 'copperIon', label: 'Cu²⁺(aq)', kind: 'Ion', lesson: 'dien-hoa', position: [492, 350], cluster: 'metals' },
      { id: 'cathode', label: 'Cathode: khử', kind: 'Điện cực', lesson: 'dien-hoa', position: [472, 258], cluster: 'metals' },
      { id: 'nonmetals', label: 'Phi kim', kind: 'Nhóm chất', lesson: 'tuan-hoan', position: [1315, 225], hub: true },
      { id: 'lewis', label: 'Cấu trúc Lewis', kind: 'Mô hình', lesson: 'cau-tao-phan-tu', position: [1145, 111], cluster: 'nonmetals' },
      { id: 'vsepr', label: 'VSEPR', kind: 'Mô hình', lesson: 'cau-tao-phan-tu', position: [1315, 64], cluster: 'nonmetals' },
      { id: 'shape', label: 'Hình học phân tử', kind: 'Thuộc tính', lesson: 'cau-tao-phan-tu', position: [1482, 111], cluster: 'nonmetals' },
      { id: 'bondOrder', label: 'Bậc liên kết', kind: 'Đại lượng', lesson: 'cau-tao-phan-tu', position: [1500, 225], cluster: 'nonmetals' },
      { id: 'hydrogenBond', label: 'Liên kết hydro', kind: 'Tương tác', lesson: 'lien-phan-tu', position: [1498, 324], cluster: 'nonmetals' },
      { id: 'ammonia', label: 'NH₃', kind: 'Phân tử', lesson: 'cau-tao-phan-tu', position: [1315, 382], cluster: 'nonmetals' },
      { id: 'lonePair', label: 'Cặp e⁻ tự do', kind: 'Cấu hình', lesson: 'cau-tao-phan-tu', position: [1135, 345], cluster: 'nonmetals' },
      { id: 'ions', label: 'Cân bằng ion', kind: 'Chủ đề', lesson: 'dien-ly', position: [285, 890], hub: true },
      { id: 'buffer', label: 'Hệ đệm', kind: 'Hệ hóa học', lesson: 'dien-ly', position: [110, 776], cluster: 'ions' },
      { id: 'acidBase', label: 'Cặp acid–base', kind: 'Cặp liên hợp', lesson: 'dien-ly', position: [285, 730], cluster: 'ions' },
      { id: 'precipitate', label: 'Cu(OH)₂(s)', kind: 'Kết tủa', lesson: 'dien-ly', position: [475, 755], cluster: 'ions' },
      { id: 'solubility', label: 'Độ tan', kind: 'Đại lượng', lesson: 'dung-dich', position: [93, 890], cluster: 'ions' },
      { id: 'osmosis', label: 'Thẩm thấu', kind: 'Quá trình', lesson: 'dung-dich', position: [475, 890], cluster: 'ions' },
      { id: 'ksp', label: 'Tích số tan', kind: 'Hằng số', lesson: 'dien-ly', position: [113, 1004], cluster: 'ions' },
      { id: 'ionProduct', label: 'Tích ion Q', kind: 'Tiêu chí kết tủa', lesson: 'dien-ly', position: [285, 1054], cluster: 'ions' },
      { id: 'equilibrium', label: 'Cân bằng động', kind: 'Trạng thái', lesson: 'toc-do-can-bang', position: [464, 1004], cluster: 'ions' },
      { id: 'complexes', label: 'Phức chất', kind: 'Nhóm chất', lesson: 'phuc-chat', position: [1315, 890], hub: true },
      { id: 'copperComplex', label: '[Cu(NH₃)₄]²⁺', kind: 'Ion phức', lesson: 'phuc-chat', position: [1115, 755], cluster: 'complexes' },
      { id: 'centralIon', label: 'Ion trung tâm', kind: 'Thành phần', lesson: 'phuc-chat', position: [1315, 730], cluster: 'complexes' },
      { id: 'ligand', label: 'Phối tử', kind: 'Thành phần', lesson: 'phuc-chat', position: [1490, 776], cluster: 'complexes' },
      { id: 'orbitalSplitting', label: 'Tách mức orbital d', kind: 'Hiện tượng', lesson: 'phuc-chat', position: [1528, 890], cluster: 'complexes' },
      { id: 'coordination', label: 'Số phối trí', kind: 'Đại lượng', lesson: 'phuc-chat', position: [1490, 1004], cluster: 'complexes' },
      { id: 'ligandField', label: 'Trường phối tử', kind: 'Mô hình', lesson: 'phuc-chat', position: [1315, 1041], cluster: 'complexes' },
      { id: 'isomer', label: 'Đồng phân', kind: 'Cấu trúc', lesson: 'phuc-chat', position: [1135, 1004], cluster: 'complexes' },
    ],
    edges: [
      { from: 'metals', to: 'nonmetals', kind: 'trend', relation: 'Cùng chu kỳ: độ âm điện thường tăng' },
      { from: 'copperIon', to: 'copper', kind: 'reaction', relation: '+ 2e⁻ (khử)', route: [379, 438] },
      { from: 'copperIon', to: 'precipitate', kind: 'reaction', relation: '+ 2OH⁻', route: [503, 566] },
      { from: 'copperIon', to: 'copperComplex', kind: 'reaction', relation: '+ 4NH₃ (dư)', route: [830, 520] },
      { from: 'ammonia', to: 'ligand', relation: 'có thể làm', route: [1450, 552] },
      { from: 'equilibrium', to: 'complexes', relation: 'cân bằng tạo phức', route: [884, 924] },
    ],
  },
};
