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

const spokes = [[-200, -90], [0, -155], [200, -90], [200, 90], [0, 155], [-200, 90]] as const;
function cluster(id: string, label: string, lesson: string, x: number, y: number, concepts: [id: string, label: string, lesson?: string][]): MindmapNode[] {
  return [{ id, label, kind: 'Chủ đề', lesson, position: [x, y], hub: true }, ...concepts.map(([key, name, target], i): MindmapNode => ({
    id: key, label: name, kind: 'Khái niệm', lesson: target ?? lesson, position: [x + spokes[i][0], y + spokes[i][1]], cluster: id,
  }))];
}

export const mindmaps: Record<string, Mindmap> = {
  'ly-duoc': {
    canvas: { width: 2360, height: 1130 },
    nodes: [
      ...cluster('fluids', 'Chất lưu', 'chat-luu', 335, 250, [
        ['pressure', 'Chênh lệch áp suất'], ['bernoulli', 'Bernoulli'], ['flow', 'Lưu lượng'],
        ['perfusion', 'Tưới máu', 'van-chuyen-va-adme'], ['continuity', 'Q = vA'], ['surface', 'Sức căng bề mặt'],
      ]),
      ...cluster('transport', 'Vận chuyển & ADME', 'van-chuyen-va-adme', 1180, 250, [
        ['permeability', 'Độ thấm màng'], ['gradient', 'Gradient điện hóa'], ['active', 'Vận chuyển tích cực'],
        ['distribution', 'Phân bố'], ['availability', 'Sinh khả dụng'], ['clearance', 'Độ thanh thải'],
      ]),
      ...cluster('bioelectric', 'Điện và từ', 'dien-va-tu', 2025, 250, [
        ['pump', 'Bơm Na⁺/K⁺'], ['nernst', 'Điện thế Nernst'], ['action', 'Điện thế hoạt động'],
        ['electrophoresis', 'Điện di'], ['recording', 'ECG · EEG · EMG'], ['magnetism', 'Cộng hưởng từ'],
      ]),
      ...cluster('ultrasound', 'Siêu âm', 'sieu-am', 530, 880, [
        ['doppler', 'Doppler'], ['probe', 'Đầu dò áp điện'], ['impedance', 'Trở kháng âm'],
        ['echo', 'Độ sâu hồi âm'], ['angle', 'Góc Doppler'], ['frequency', 'Tần số'],
      ]),
      ...cluster('thermal', 'Nhiệt động lực', 'nhiet-dong', 1490, 880, [
        ['heat', 'Nhiệt và công'], ['enthalpy', 'Enthalpy'], ['entropy', 'Entropy'],
        ['arrhenius', 'Arrhenius'], ['gibbs', 'Năng lượng Gibbs'], ['stability', 'Ổn định thuốc'],
      ]),
    ],
    edges: [
      { from: 'flow', to: 'perfusion', relation: 'cấp máu cho mô', route: [592, 250] },
      { from: 'perfusion', to: 'clearance', relation: 'có thể ảnh hưởng', route: [757, 380] },
      { from: 'pump', to: 'active', relation: 'ví dụ nguyên phát', route: [1600, 250] },
      { from: 'continuity', to: 'doppler', relation: 'liên hệ vận tốc dòng', route: [300, 589] },
      { from: 'heat', to: 'entropy', relation: 'thuận nghịch: dS = δQ/T' },
    ],
  },
  'y-duoc': {
    canvas: { width: 2360, height: 1130 },
    nodes: [
      ...cluster('homeostasis', 'Nội môi', 'noi-moi', 335, 250, [
        ['negative', 'Điều hòa ngược âm'], ['positive', 'Điều hòa ngược dương'], ['extracellular', 'Dịch ngoại bào', 'dich-co-the'],
        ['intracellular', 'Dịch nội bào', 'dich-co-the'], ['edema', 'Phù và tràn dịch', 'dich-co-the'], ['water', 'Nước và điện giải', 'dich-co-the'],
      ]),
      ...cluster('cellular', 'Màng tế bào', 'mang-te-bao', 1180, 250, [
        ['osmosis', 'Thẩm thấu'], ['channels', 'Kênh và chất mang'], ['atpase', 'Bơm Na⁺/K⁺', 'dien-the-mang'],
        ['ionGradient', 'Gradient ion', 'dien-the-mang'], ['resting', 'Điện thế nghỉ', 'dien-the-mang'], ['actionPotential', 'Điện thế hoạt động', 'dien-the-mang'],
      ]),
      ...cluster('circulation', 'Máu và huyết áp', 'mau-tao-mau', 2025, 250, [
        ['hemoglobin', 'Hemoglobin'], ['erythropoietin', 'Erythropoietin'], ['redCells', 'Hồng cầu'],
        ['hemostasis', 'Tiểu cầu và cầm máu'], ['pressure', 'Huyết áp động mạch', 'do-huyet-ap'], ['korotkoff', 'Tiếng Korotkoff', 'do-huyet-ap'],
      ]),
      ...cluster('disease', 'Bệnh sinh', 'benh-nguyen', 335, 880, [
        ['cause', 'Nguyên nhân'], ['conditions', 'Điều kiện phát bệnh'], ['mechanism', 'Cơ chế bệnh sinh'],
        ['feedbackLoop', 'Vòng xoắn bệnh lý'], ['outcome', 'Hậu quả'], ['course', 'Phạm vi học phần', 'de-cuong'],
      ]),
      ...cluster('energy', 'Chuyển hóa', 'chuyen-hoa', 1180, 880, [
        ['glucid', 'Glucid'], ['lipid', 'Lipid'], ['protein', 'Protein'],
        ['expenditure', 'Tiêu hao năng lượng', 'chuyen-hoa-nang-luong'], ['basal', 'Chuyển hóa cơ sở', 'chuyen-hoa-nang-luong'], ['gas', 'Đo qua trao đổi khí', 'chuyen-hoa-nang-luong'],
      ]),
      ...cluster('immunity', 'Miễn dịch', 'dap-ung-mien-dich', 2025, 880, [
        ['innate', 'Bẩm sinh'], ['barriers', 'Da và niêm mạc'], ['adaptive', 'Thích ứng'],
        ['tCells', 'Lympho T'], ['antibody', 'Lympho B và kháng thể'], ['passive', 'Miễn dịch thụ động'],
      ]),
    ],
    edges: [
      { from: 'extracellular', to: 'osmosis', relation: 'độ trương chi phối dòng nước', route: [759, 250] },
      { from: 'atpase', to: 'ionGradient', relation: 'duy trì chênh lệch ion', route: [1550, 250] },
      { from: 'resting', to: 'actionPotential', relation: 'khử cực tới ngưỡng', route: [1060, 480] },
      { from: 'edema', to: 'conditions', relation: 'cần xét cân bằng dịch' },
      { from: 'extracellular', to: 'pressure', relation: 'thể tích dịch ảnh hưởng huyết áp', route: [1200, 520] },
      { from: 'hemoglobin', to: 'protein', relation: 'là protein vận chuyển O₂', route: [1610, 500] },
      { from: 'barriers', to: 'mechanism', relation: 'là hàng rào chống nhiễm trùng', route: [1180, 636] },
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
