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

export function mindmapNodeSize(node: Pick<MindmapNode, 'label' | 'hub' | 'cluster' | 'kind'>, concept = true) {
  if (!concept) return { w: 154, h: 56 };
  const fontSize = node.kind === 'Chủ đề cấp 3' ? 21 : node.hub ? (node.cluster ? 22 : 24) : 20;
  let units = 0;
  for (const ch of node.label) {
    if ('MWmwGĐOQC@%&'.includes(ch)) units += 0.84;
    else if ("ilIjtfr1|.,:;!·()[]'–- ".includes(ch)) units += 0.36;
    else if (ch >= 'A' && ch <= 'Z') units += 0.74;
    else units += 0.60;
  }
  const textWidth = units * fontSize * 1.06;
  const w = node.hub ? Math.max(196, Math.ceil(textWidth + 36)) : Math.max(178, Math.ceil(textWidth + 32));
  return { w, h: node.hub ? 58 : 42 };
}

const spokes = [[-255, -96], [0, -178], [255, -96], [255, 96], [0, 178], [-255, 96]] as const;
const subSpokes = [[-270, -148], [270, -148], [-270, 148], [270, 148], [0, -230], [0, 230]] as const;
function cluster(id: string, label: string, lesson: string, x: number, y: number, concepts: [id: string, label: string, lesson?: string][], parent?: string): MindmapNode[] {
  const offsets = parent ? subSpokes : spokes;
  return [{ id, label, kind: parent ? 'Chủ đề con' : 'Chủ đề', lesson, position: [x, y], hub: true, cluster: parent }, ...concepts.map(([key, name, target], i): MindmapNode => ({
    id: key, label: name, kind: 'Khái niệm', lesson: target ?? lesson, position: [x + offsets[i][0], y + offsets[i][1]], cluster: id,
  }))];
}

type Topic = [id: string, label: string, lesson: string, left: [id: string, label: string], right: [id: string, label: string]];
function subtopics(parent: string, x: number, y: number, direction: -1 | 1, topics: [Topic, Topic]): MindmapNode[] {
  return topics.flatMap(([id, label, lesson, left, right], i): MindmapNode[] => {
    const cx = x + (i === 0 ? -270 : 270);
    const cy = y + direction * 350;
    return [
      { id, label, lesson, kind: 'Chủ đề cấp 3', position: [cx, cy], hub: true, cluster: parent },
      ...[left, right].map(([key, name], index): MindmapNode => ({
        id: key, label: name, lesson, kind: 'Khái niệm', position: [cx + (index === 0 ? -125 : 125), cy + direction * (112 + index * 86)], cluster: id,
      })),
    ];
  });
}

type GreatTopic = [id: string, label: string, lesson: string];
function greatGrandchildren(parent: string, topics: GreatTopic[]): MindmapNode[] {
  const origin = ({
    admeProcesses: [1280, 2050], exposureMetrics: [2460, 2050], redCellRegulation: [2420, 2110], metabolicFates: [3660, 2110],
  } as Record<string, [number, number]>)[parent];
  return topics.map(([id, label, lesson], i): MindmapNode => ({
    id, label, lesson, kind: 'Chi tiết', position: [origin[0] + (i % 2 ? 255 : -255), origin[1] + (i < 2 ? 245 : 375)], cluster: parent,
  }));
}

export const mindmaps: Record<string, Mindmap> = {
  'ly-duoc': {
    canvas: { width: 4520, height: 2560 },
    nodes: [
      ...cluster('fluids', 'Chất lưu', 'chat-luu', 460, 260, [
        ['pressure', 'Chênh lệch áp suất'], ['bernoulli', 'Bernoulli'], ['flow', 'Lưu lượng'],
        ['perfusion', 'Tưới máu', 'van-chuyen-va-adme'], ['continuity', 'Q = vA'], ['surface', 'Sức căng bề mặt'],
      ]),
      ...cluster('transport', 'Vận chuyển & ADME', 'van-chuyen-va-adme', 1520, 260, [
        ['permeability', 'Độ thấm màng'], ['gradient', 'Gradient điện hóa'], ['active', 'Vận chuyển tích cực'],
        ['distribution', 'Phân bố'], ['availability', 'Sinh khả dụng'], ['clearance', 'Độ thanh thải'],
      ]),
      ...cluster('bioelectric', 'Điện và từ', 'dien-va-tu', 2580, 260, [
        ['pump', 'Bơm Na⁺/K⁺'], ['nernst', 'Điện thế Nernst'], ['action', 'Điện thế hoạt động'],
        ['electrophoresis', 'Điện di'], ['recording', 'ECG · EEG · EMG'], ['magnetism', 'Cộng hưởng từ'],
      ]),
      ...cluster('ultrasound', 'Siêu âm', 'sieu-am', 640, 920, [
        ['doppler', 'Doppler'], ['probe', 'Đầu dò áp điện'], ['impedance', 'Trở kháng âm'],
        ['echo', 'Độ sâu hồi âm'], ['angle', 'Góc Doppler'], ['frequency', 'Tần số'],
      ]),
      ...cluster('thermal', 'Nhiệt động lực', 'nhiet-dong', 1820, 920, [
        ['heat', 'Nhiệt và công'], ['enthalpy', 'Enthalpy'], ['entropy', 'Entropy'],
        ['arrhenius', 'Arrhenius'], ['gibbs', 'Năng lượng Gibbs'], ['stability', 'Ổn định thuốc'],
      ]),
      ...cluster('optics', 'Quang phổ UV–Vis', 'quang-pho-hap-thu', 3200, 920, [
        ['absorbance', 'Độ hấp thụ A'], ['transmittance', 'Độ truyền qua T'], ['beerLambert', 'Beer–Lambert'],
        ['calibration', 'Đường chuẩn'], ['blank', 'Mẫu trắng'], ['dilution', 'Pha loãng mẫu'],
      ]),
      ...cluster('radiation', 'Bức xạ ion hóa', 'buc-xa-ion-hoa', 3720, 260, [
        ['decay', 'Phân rã · T½'], ['radDose', 'Liều Gy · Sv'], ['braggXrd', 'PXRD · Bragg'],
        ['radiopharm', 'Dược phóng xạ'], ['alara', 'An toàn ALARA'], ['radInteract', 'Quang điện · gốc tự do'],
      ]),
      ...cluster('flowRegulation', 'Điều hòa dòng chảy', 'chat-luu', 600, 1560, [
        ['poiseuille', 'Sức cản Poiseuille'], ['viscosity', 'Độ nhớt'], ['radiusFourth', 'Q ∝ r⁴'], ['laminar', 'Dòng tầng'],
      ], 'fluids'),
      ...cluster('pharmacokinetics', 'Thông số dược động học', 'van-chuyen-va-adme', 1720, 1560, [
        ['auc', 'AUC'], ['bioavailability', 'Sinh khả dụng F'], ['volumeDistribution', 'Thể tích phân bố Vd'], ['halfLife', 'Thời gian bán thải'],
      ], 'transport'),
      ...cluster('ultrasoundImaging', 'Tạo ảnh và Doppler', 'sieu-am', 2840, 1560, [
        ['echoDepth', 'Độ sâu d = ct/2'], ['acousticImpedance', 'Trở kháng âm'], ['couplingGel', 'Gel tiếp xúc'], ['dopplerAngle', 'Góc Doppler θ'],
      ], 'ultrasound'),
      ...cluster('bioelectricSignals', 'Tín hiệu điện sinh học', 'dien-va-tu', 3940, 1560, [
        ['membranePotential', 'Điện thế màng'], ['nernstPotential', 'Nernst'], ['ionChannels', 'Kênh ion'], ['actionConduction', 'Lan truyền xung'],
      ], 'bioelectric'),
      ...subtopics('flowRegulation', 600, 1560, 1, [
        ['flowResistance', 'Sức cản dòng chảy', 'chat-luu', ['radiusEffect', 'Bán kính lũy thừa bốn'], ['lengthViscosity', 'Chiều dài · độ nhớt']],
        ['surfaceTransport', 'Mặt phân cách', 'chat-luu', ['surfaceTensionChild', 'Sức căng bề mặt'], ['osmosisChild', 'Thẩm thấu']],
      ]),
      ...subtopics('pharmacokinetics', 1720, 1560, 1, [
        ['admeProcesses', 'Bốn quá trình ADME', 'van-chuyen-va-adme', ['absorption', 'Hấp thu'], ['metabolismExcretion', 'Chuyển hóa · bài xuất']],
        ['exposureMetrics', 'Đo phơi nhiễm thuốc', 'van-chuyen-va-adme', ['aucDose', 'AUC chuẩn hóa liều'], ['clearanceHalfLife', 'CL · t½ · Vd']],
      ]),
      ...subtopics('ultrasoundImaging', 2840, 1560, 1, [
        ['pulseEcho', 'Xung – hồi âm', 'sieu-am', ['roundTrip', 'Thời gian khứ hồi'], ['depthLocalization', 'Định vị độ sâu']],
        ['dopplerMeasurement', 'Đo vận tốc Doppler', 'sieu-am', ['frequencyShift', 'Dịch tần Δf'], ['beamProjection', 'Hình chiếu v cos θ']],
      ]),
      ...subtopics('bioelectricSignals', 3940, 1560, 1, [
        ['membraneElectrical', 'Điện thế màng', 'dien-va-tu', ['electrochemicalForce', 'Gradient điện hóa'], ['ghkPotential', 'Nernst · Goldman']],
        ['biomedicalRecording', 'Ghi tín hiệu sinh học', 'dien-va-tu', ['surfaceSignals', 'Điện thế bề mặt'], ['magneticResonance', 'Cộng hưởng từ']],
      ]),
      ...greatGrandchildren('admeProcesses', [
        ['admeAbsorptionSite', 'Hòa tan → vị trí hấp thu', 'van-chuyen-va-adme'],
        ['admeFirstPass', 'Qua ruột – gan → tuần hoàn', 'van-chuyen-va-adme'],
        ['admePhaseI', 'Pha I: oxy hóa · khử · thủy phân', 'van-chuyen-va-adme'],
        ['admePhaseII', 'Pha II: liên hợp', 'van-chuyen-va-adme'],
      ]),
      ...greatGrandchildren('exposureMetrics', [
        ['aucCurve', 'AUC: diện tích dưới đường cong', 'van-chuyen-va-adme'],
        ['doseNormalization', 'AUC / liều', 'van-chuyen-va-adme'],
        ['clearanceDefinition', 'CL: thể tích / thời gian', 'van-chuyen-va-adme'],
        ['halfLifeModel', 't½ = 0,693·Vd / CL', 'van-chuyen-va-adme'],
      ]),
    ],
    edges: [
      { from: 'flow', to: 'perfusion', relation: 'cấp máu cho mô', route: [840, 260] },
      { from: 'perfusion', to: 'clearance', relation: 'có thể ảnh hưởng', route: [990, 415] },
      { from: 'pump', to: 'active', relation: 'ví dụ nguyên phát', route: [2050, 260] },
      { from: 'continuity', to: 'doppler', relation: 'liên hệ vận tốc dòng', route: [380, 610] },
      { from: 'heat', to: 'entropy', relation: 'thuận nghịch: dS = δQ/T', route: [1820, 620] },
      { from: 'flow', to: 'poiseuille', relation: 'cùng xét lưu lượng', route: [1100, 1080] },
      { from: 'perfusion', to: 'flowResistance', relation: 'sức cản ảnh hưởng tưới máu', route: [1120, 1245] },
      { from: 'availability', to: 'aucDose', relation: 'đánh giá theo AUC/liều', route: [1340, 615] },
      { from: 'doppler', to: 'beamProjection', relation: 'đo hình chiếu vận tốc', route: [2320, 1245] },
      { from: 'nernst', to: 'electrochemicalForce', relation: 'cân bằng ion', route: [3580, 1245] },
      { from: 'magnetism', to: 'radiopharm', relation: 'so sánh MRI & PET', route: [3150, 356] },
    ],
  },
  'y-duoc': {
    canvas: { width: 4620, height: 2620 },
    nodes: [
      ...cluster('homeostasis', 'Nội môi', 'noi-moi', 460, 260, [
        ['negative', 'Điều hòa ngược âm'], ['positive', 'Điều hòa ngược dương'], ['extracellular', 'Dịch ngoại bào', 'dich-co-the'],
        ['intracellular', 'Dịch nội bào', 'dich-co-the'], ['edema', 'Phù và tràn dịch', 'dich-co-the'], ['water', 'Nước và điện giải', 'dich-co-the'],
      ]),
      ...cluster('cellular', 'Màng tế bào', 'mang-te-bao', 1520, 260, [
        ['osmosis', 'Thẩm thấu'], ['channels', 'Kênh và chất mang'], ['atpase', 'Bơm Na⁺/K⁺', 'dien-the-mang'],
        ['ionGradient', 'Gradient ion', 'dien-the-mang'], ['resting', 'Điện thế nghỉ', 'dien-the-mang'], ['actionPotential', 'Điện thế hoạt động', 'dien-the-mang'],
      ]),
      ...cluster('circulation', 'Máu và huyết áp', 'mau-tao-mau', 2580, 260, [
        ['hemoglobin', 'Hemoglobin'], ['erythropoietin', 'Erythropoietin'], ['redCells', 'Hồng cầu'],
        ['hemostasis', 'Tiểu cầu và cầm máu'], ['pressure', 'Huyết áp động mạch', 'do-huyet-ap'], ['korotkoff', 'Tiếng Korotkoff', 'do-huyet-ap'],
      ]),
      ...cluster('disease', 'Bệnh sinh', 'benh-nguyen', 460, 920, [
        ['cause', 'Nguyên nhân'], ['conditions', 'Điều kiện phát bệnh'], ['mechanism', 'Cơ chế bệnh sinh'],
        ['feedbackLoop', 'Vòng xoắn bệnh lý'], ['outcome', 'Hậu quả'], ['course', 'Phạm vi học phần', 'de-cuong'],
      ]),
      ...cluster('energy', 'Chuyển hóa', 'chuyen-hoa', 1520, 920, [
        ['glucid', 'Glucid'], ['lipid', 'Lipid'], ['protein', 'Protein'],
        ['expenditure', 'Tiêu hao năng lượng', 'chuyen-hoa-nang-luong'], ['basal', 'Chuyển hóa cơ sở', 'chuyen-hoa-nang-luong'], ['gas', 'Đo qua trao đổi khí', 'chuyen-hoa-nang-luong'],
      ]),
      ...cluster('immunity', 'Miễn dịch', 'dap-ung-mien-dich', 2580, 920, [
        ['innate', 'Bẩm sinh'], ['barriers', 'Da và niêm mạc'], ['adaptive', 'Thích ứng'],
        ['tCells', 'Lympho T'], ['antibody', 'Lympho B và kháng thể'], ['passive', 'Miễn dịch thụ động'],
      ]),
      { id: 'autoimmune', label: 'Tự miễn', kind: 'Khái niệm', lesson: 'tu-mien', position: [2100, 1320], cluster: 'immunity' },
      { id: 'allergy', label: 'Dị ứng', kind: 'Khái niệm', lesson: 'di-ung', position: [3100, 1320], cluster: 'immunity' },
      ...cluster('tissue', 'Mô và tổ chức cơ thể', 'noi-moi', 3660, 920, [
        ['cellUnit', 'Tế bào'], ['tissueTypes', '4 loại mô'], ['organ', 'Cơ quan'],
        ['organSystems', 'Hệ cơ quan'], ['apoptosis', 'Chết theo chương trình'], ['necrosis', 'Hoại tử'],
      ]),
      ...cluster('fluidBalance', 'Cân bằng dịch', 'dich-co-the', 580, 1600, [
        ['intracellularFluid', 'Dịch nội bào'], ['extracellularFluid', 'Dịch ngoại bào'], ['interstitialFluid', 'Dịch kẽ'],
        ['fluidExchange', 'Trao đổi mao mạch'], ['edemaMechanism', 'Phù · tràn dịch'], ['waterElectrolyte', 'Nước · điện giải'],
      ], 'homeostasis'),
      ...cluster('membranePotential', 'Điện thế và kích thích', 'dien-the-mang', 1720, 1600, [
        ['restingPotential', 'Điện thế nghỉ'], ['nernstBalance', 'Cân bằng Nernst'], ['goldmanModel', 'Mô hình Goldman'],
        ['threshold', 'Ngưỡng kích thích'], ['repolarization', 'Tái cực'], ['refractory', 'Thời kỳ trơ'],
      ], 'cellular'),
      ...cluster('bloodFormation', 'Tạo máu và cầm máu', 'mau-tao-mau', 2860, 1600, [
        ['erythropoiesis', 'Tạo hồng cầu'], ['erythropoietinControl', 'Điều hòa EPO'], ['platelets', 'Tiểu cầu'],
        ['hemostasisSteps', 'Cầm máu'], ['thrombocytopenia', 'Giảm tiểu cầu'], ['bloodPressure', 'Huyết áp', 'do-huyet-ap'],
      ], 'circulation'),
      ...cluster('metabolicFuel', 'Dòng cơ chất và năng lượng', 'chuyen-hoa', 4000, 1600, [
        ['glucoseFuel', 'Glucid · glucose'], ['lipidReserve', 'Lipid dự trữ'], ['proteinAmino', 'Protein · acid amin'],
        ['glycogenReserve', 'Glycogen'], ['basalMetabolism', 'Chuyển hóa cơ sở', 'chuyen-hoa-nang-luong'], ['gasExchangeMeasure', 'Trao đổi khí', 'chuyen-hoa-nang-luong'],
      ], 'energy'),
      ...subtopics('fluidBalance', 580, 1600, 1, [
        ['bodyFluidCompartments', 'Khoang dịch cơ thể', 'dich-co-the', ['intracellularCompartment', 'Khoang nội bào'], ['extracellularCompartment', 'Khoang ngoại bào']],
        ['fluidDisorders', 'Rối loạn phân bố dịch', 'dich-co-the', ['edemaTypes', 'Phù mô kẽ'], ['effusion', 'Tràn dịch']],
      ]),
      ...subtopics('membranePotential', 1720, 1600, 1, [
        ['restingIonBalance', 'Cân bằng ion lúc nghỉ', 'dien-the-mang', ['potassiumGradient', 'Gradient K⁺'], ['membranePermeability', 'Độ thấm màng']],
        ['actionPotentialPhases', 'Các pha điện thế hoạt động', 'dien-the-mang', ['sodiumDepolarization', 'Na⁺: khử cực'], ['potassiumRepolarization', 'K⁺: tái cực']],
      ]),
      ...subtopics('bloodFormation', 2860, 1600, 1, [
        ['redCellRegulation', 'Điều hòa tạo hồng cầu', 'mau-tao-mau', ['hypoxiaSignal', 'Thiếu O₂'], ['erythropoietinSignal', 'Erythropoietin']],
        ['hemostasisAndPlatelets', 'Tiểu cầu và cầm máu', 'mau-tao-mau', ['plateletRole', 'Tiểu cầu'], ['plateletDecrease', 'Giảm tiểu cầu']],
      ]),
      ...subtopics('metabolicFuel', 4000, 1600, 1, [
        ['metabolicFates', 'Sử dụng và dự trữ', 'chuyen-hoa', ['glucoseGlycogen', 'Glucose ↔ glycogen'], ['lipidStorage', 'Dự trữ lipid']],
        ['energyExpenditure', 'Tiêu hao năng lượng', 'chuyen-hoa-nang-luong', ['basalVsTotal', 'Cơ sở ≠ tổng ngày'], ['directIndirectCalorimetry', 'Đo trực tiếp · gián tiếp']],
      ]),
      ...greatGrandchildren('redCellRegulation', [
        ['hypoxiaEpoSignal', 'Thiếu O₂ mô → tăng EPO', 'mau-tao-mau'],
        ['epoMarrowResponse', 'EPO kích thích tủy xương', 'mau-tao-mau'],
        ['plateletPrimaryHemostasis', 'Tiểu cầu: cầm máu ban đầu', 'mau-tao-mau'],
        ['plateletCountRisk', 'Giảm tiểu cầu → dễ chảy máu', 'mau-tao-mau'],
      ]),
      ...greatGrandchildren('metabolicFates', [
        ['glycogenStorage', 'Glucose dư → glycogen dự trữ', 'chuyen-hoa'],
        ['glycogenMobilization', 'Glycogen → glucose khi cần', 'chuyen-hoa'],
        ['lipidEnergyReserve', 'Lipid: dự trữ năng lượng', 'chuyen-hoa'],
        ['lipidMembraneStructure', 'Lipid: cấu trúc tế bào', 'chuyen-hoa'],
      ]),
    ],
    edges: [
      { from: 'extracellular', to: 'osmosis', relation: 'độ trương chi phối dòng nước', route: [990, 260] },
      { from: 'atpase', to: 'ionGradient', relation: 'duy trì chênh lệch ion', route: [2040, 260] },
      { from: 'resting', to: 'actionPotential', relation: 'khử cực tới ngưỡng', route: [1450, 540] },
      { from: 'edema', to: 'conditions', relation: 'cần xét cân bằng dịch', route: [460, 610] },
      { from: 'extracellular', to: 'pressure', relation: 'thể tích dịch ảnh hưởng huyết áp', route: [1520, 610] },
      { from: 'hemoglobin', to: 'protein', relation: 'là protein vận chuyển O₂', route: [2050, 560] },
      { from: 'barriers', to: 'mechanism', relation: 'là hàng rào chống nhiễm trùng', route: [1520, 690] },
      { from: 'extracellular', to: 'interstitialFluid', relation: 'dịch kẽ thuộc dịch ngoại bào', route: [990, 1245] },
      { from: 'actionPotential', to: 'sodiumDepolarization', relation: 'Na⁺ vào gây khử cực', route: [1940, 1245] },
      { from: 'erythropoietin', to: 'hypoxiaSignal', relation: 'đáp ứng thiếu O₂', route: [2620, 1245] },
      { from: 'glucid', to: 'glucoseGlycogen', relation: 'dự trữ và huy động', route: [3240, 1245] },
      { from: 'innate', to: 'adaptive', relation: 'hai nhánh phối hợp', route: [2580, 635] },
    ],
  },
  'hoa-duoc': {
    canvas: { width: 4320, height: 3840 },
    nodes: [
      ...cluster('metals', 'Kim loại', 'tuan-hoan', 920, 600, []),
      ...cluster('metalElectrons', 'Electron và tuần hoàn', 'tuan-hoan', 430, 290, [
        ['valence', 'Electron hóa trị', 'nguyen-tu'], ['ionization', 'Năng lượng ion hóa'],
        ['ionizationJump', 'Bước nhảy ion hóa'], ['transition', 'Kim loại d', 'phuc-chat'],
      ], 'metals'),
      ...cluster('metalRedox', 'Oxi hóa–khử', 'dien-hoa', 1410, 290, [
        ['anode', 'Anode: oxi hóa'], ['cathode', 'Cathode: khử'],
        ['copper', 'Cu'], ['copperIon', 'Cu²⁺(aq)'],
      ], 'metals'),
      ...cluster('metalSolids', 'Cấu trúc chất rắn', 'tinh-the', 920, 910, [
        ['lattice', 'Mạng tinh thể'], ['unitCell', 'Ô mạng'],
        ['ionicPolarization', 'Phân cực ion'], ['crystalDensity', 'Khối lượng riêng'],
      ], 'metals'),
      ...cluster('nonmetals', 'Phi kim', 'tuan-hoan', 3160, 1020, []),
      ...cluster('molecularGeometry', 'Lewis và VSEPR', 'cau-tao-phan-tu', 2600, 740, [
        ['lewis', 'Cấu trúc Lewis'], ['vsepr', 'VSEPR'],
        ['ammonia', 'NH₃'], ['shape', 'Hình học phân tử'],
      ], 'nonmetals'),
      ...subtopics('molecularGeometry', 2600, 740, -1, [
        ['electronCounting', 'Đếm electron Lewis', 'cau-tao-phan-tu', ['valenceCount', 'Electron hóa trị'], ['formalCharge', 'Điện tích hình thức']],
        ['electronDomains', 'Miền electron', 'cau-tao-phan-tu', ['linearCO2', 'CO₂: thẳng'], ['pyramidalNH3', 'NH₃: chóp tam giác']],
      ]),
      ...cluster('molecularOrbitals', 'Orbital phân tử', 'cau-tao-phan-tu', 3720, 740, [
        ['bonding', 'MO liên kết'], ['antibonding', 'MO phản liên kết'],
        ['bondOrder', 'Bậc liên kết'], ['paramagneticOxygen', 'O₂ thuận từ'],
      ], 'nonmetals'),
      ...subtopics('molecularOrbitals', 3720, 740, -1, [
        ['orbitalCombination', 'Tổ hợp orbital', 'cau-tao-phan-tu', ['samePhase', 'Cùng pha: liên kết'], ['oppositePhase', 'Ngược pha: phản liên kết']],
        ['moOccupancy', 'Điền electron', 'cau-tao-phan-tu', ['pairedElectrons', 'Electron ghép đôi'], ['unpairedElectrons', 'Electron độc thân']],
      ]),
      ...cluster('molecularForces', 'Lực liên phân tử', 'lien-phan-tu', 3160, 1320, [
        ['hydrogenBond', 'Liên kết hydro'], ['dispersion', 'Lực London'],
        ['dipole', 'Lưỡng cực phân tử'], ['lonePair', 'Cặp e⁻ tự do', 'cau-tao-phan-tu'],
      ], 'nonmetals'),
      ...subtopics('molecularForces', 3160, 1320, 1, [
        ['hydrogenRoles', 'Cho và nhận liên kết H', 'lien-phan-tu', ['donorOH', 'O–H: nhóm cho'], ['acceptorO', 'O có cặp e⁻: nhóm nhận']],
        ['boilingComparison', 'So sánh độ bay hơi', 'lien-phan-tu', ['ethanol', 'Ethanol: tự tạo LK H'], ['dimethylEther', 'Ether: không tự cho H']],
      ]),
      ...cluster('ions', 'Cân bằng ion', 'dien-ly', 1100, 2860, []),
      ...cluster('ionBuffers', 'Acid–base và đệm', 'dien-ly', 540, 2580, [
        ['acidBase', 'Cặp acid–base'], ['acidStrength', 'pH và pKₐ'],
        ['buffer', 'Hệ đệm'], ['bufferCapacity', 'Dung lượng đệm'],
      ], 'ions'),
      ...subtopics('ionBuffers', 540, 2580, -1, [
        ['protonTransfer', 'Chuyển proton', 'dien-ly', ['acidDonates', 'Acid cho H⁺'], ['baseAccepts', 'Base nhận H⁺']],
        ['acetateBuffer', 'Đệm acetat', 'dien-ly', ['aceticAcid', 'CH₃COOH'], ['acetate', 'CH₃COO⁻']],
      ]),
      ...cluster('ionPrecipitation', 'Hòa tan và kết tủa', 'dien-ly', 1660, 2580, [
        ['ksp', 'Tích số tan'], ['precipitate', 'Cu(OH)₂(s)'],
        ['solubility', 'Độ tan', 'dung-dich'], ['ionProduct', 'Tích ion Q'],
      ], 'ions'),
      ...subtopics('ionPrecipitation', 1660, 2580, -1, [
        ['saturationCheck', 'So sánh Q với Kₛₚ', 'dien-ly', ['undersaturated', 'Q < Kₛₚ: chưa bão hòa'], ['supersaturated', 'Q > Kₛₚ: dễ kết tủa']],
        ['freeIon', 'Nồng độ ion tự do', 'dien-ly', ['protonation', 'Proton hóa'], ['complexFormation', 'Tạo phức']],
      ]),
      ...cluster('ionSolutions', 'Tính chất dung dịch', 'dung-dich', 1100, 3160, [
        ['henry', 'Định luật Henry'], ['raoult', 'Định luật Raoult'],
        ['osmosis', 'Thẩm thấu'], ['equilibrium', 'Cân bằng động', 'toc-do-can-bang'],
      ], 'ions'),
      ...subtopics('ionSolutions', 1100, 3160, 1, [
        ['gasSolubility', 'Khí tan trong dung dịch', 'dung-dich', ['partialPressure', 'Áp suất riêng phần'], ['dissolvedGas', 'Nồng độ khí hòa tan']],
        ['osmoticPressure', 'Áp suất thẩm thấu', 'dung-dich', ['glucoseOsmosis', 'Glucose: không điện ly'], ['naclOsmosis', 'NaCl: tạo ion']],
      ]),
      ...cluster('complexes', 'Phức chất', 'phuc-chat', 3160, 2860, []),
      ...cluster('complexComposition', 'Thành phần phức', 'phuc-chat', 2600, 2580, [
        ['ligand', 'Phối tử'], ['centralIon', 'Ion trung tâm'],
        ['chelation', 'Phối tử đa càng'],
      ], 'complexes'),
      { id: 'copperComplex', label: '[Cu(NH₃)₄]²⁺', kind: 'Ion phức', lesson: 'phuc-chat', position: [2150, 2580], cluster: 'complexComposition' },
      ...subtopics('complexComposition', 2600, 2580, -1, [
        ['coordinationSphere', 'Cầu nội và cầu ngoại', 'phuc-chat', ['insideBrackets', 'Ion trong ngoặc vuông'], ['counterIon', 'Ion đối ngoài ngoặc']],
        ['ligandDenticity', 'Số càng phối tử', 'phuc-chat', ['monodentateNH3', 'NH₃: một càng'], ['bidentateEn', 'en: hai càng']],
      ]),
      ...cluster('complexGeometry', 'Hình học phối trí', 'phuc-chat', 3720, 2580, [
        ['coordination', 'Số phối trí'], ['squarePlanar', 'Vuông phẳng'],
        ['octahedral', 'Bát diện'], ['isomer', 'Đồng phân cis–trans'],
      ], 'complexes'),
      ...subtopics('complexGeometry', 3720, 2580, -1, [
        ['fourCoordinate', 'Số phối trí 4', 'phuc-chat', ['tetrahedralShape', 'Tứ diện'], ['squarePlanarShape', 'Vuông phẳng']],
        ['geometricIsomers', 'Đồng phân hình học', 'phuc-chat', ['cisNeighbors', 'Cis: kề nhau'], ['transOpposite', 'Trans: đối nhau']],
      ]),
      ...cluster('ligandField', 'Trường phối tử', 'phuc-chat', 3160, 3160, [
        ['orbitalSplitting', 'Tách mức orbital d'], ['dConfiguration', 'Cấu hình dⁿ'],
        ['highSpin', 'Spin cao'], ['lowSpin', 'Spin thấp'],
      ], 'complexes'),
      ...subtopics('ligandField', 3160, 3160, 1, [
        ['octahedralLevels', 'Tách mức bát diện', 'phuc-chat', ['lowerT2g', 't₂g: mức thấp'], ['upperEg', 'e_g: mức cao']],
        ['spinBalance', 'Spin của phức bát diện d⁶', 'phuc-chat', ['weakSplitting', 'Δₒ < P: spin cao'], ['strongSplitting', 'Δₒ > P: spin thấp']],
      ]),
    ],
    edges: [
      { from: 'metals', to: 'nonmetals', kind: 'trend', relation: 'Cùng chu kỳ: độ âm điện thường tăng', route: [1990, 1020] },
      { from: 'copperIon', to: 'copper', kind: 'reaction', relation: '+ 2e⁻ (khử)', route: [1410, 520] },
      { from: 'copperIon', to: 'precipitate', kind: 'reaction', relation: 'Q > Kₛₚ: tạo Cu(OH)₂', route: [1620, 1340] },
      { from: 'copperIon', to: 'copperComplex', kind: 'reaction', relation: '+ 4NH₃ (dư)', route: [2040, 1340] },
      { from: 'ammonia', to: 'ligand', relation: 'NH₃ có thể làm phối tử', route: [2420, 1520] },
      { from: 'equilibrium', to: 'complexes', relation: 'cân bằng tạo phức', route: [2150, 2960] },
    ],
  },
};
