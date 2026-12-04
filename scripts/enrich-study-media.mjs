import assert from 'node:assert/strict';
import { existsSync } from 'node:fs';
import { DatabaseSync } from 'node:sqlite';
import { join } from 'node:path';
import { writeContentJson } from './export-data.mjs';

const root = join(import.meta.dirname, '..');
const databasePath = join(root, 'data', 'uni.db');
const assetsDirectory = join(root, 'public', 'images', 'course-source');
const assets = new Map();
const addFigure = (key, relative, caption) => {
  assets.set(key, { relative, caption });
  return `<figure class="doc-fig"><a href="/images/course-source/${relative}"><img src="/images/course-source/${relative}" alt="${caption}" /></a><figcaption><span class="fig-tag">Hình nguồn</span>${caption} (tài liệu PDF).</figcaption></figure>`;
};
const formula = (title, equation, vars) => `<div class="formula-box"><strong>${title}</strong>$$${equation}$$<small>${vars}</small></div>`;
const worked = (title, prompt, steps, answer) => `<div class="example-box"><div class="example-title">Ví dụ giải mẫu — ${title}</div><p>${prompt}</p><ol>${steps.map((step) => `<li>${step}</li>`).join('')}</ol><p><strong>Kết quả:</strong> ${answer}</p></div>`;
const lessons = [
  ['ly-duoc', 'ly-duoc-chat-luu', formula('Liên tục dòng chảy', 'Q=vA,\\quad A_1v_1=A_2v_2', 'Q: lưu lượng thể tích; v: vận tốc trung bình; A: tiết diện ngang.'), worked('Vận tốc và tiết diện','Ví dụ minh họa: dòng chảy qua tiết diện 4 cm² với vận tốc 3 cm/s. Tại tiết diện 2 cm², tính vận tốc nếu dòng chảy ổn định.',['Bảo toàn lưu lượng: $A_1v_1=A_2v_2$.','Thay số: $v_2=(4\\times3)/2$.'],'$v_2=6$ cm/s. Số liệu chỉ minh họa công thức, không phải số đo nguồn.')],
  ['hoa-duoc','hoa-duoc-nhiet-dong-hoa-hoc',formula('Tiêu chuẩn Gibbs ở nhiệt độ không đổi','\\Delta G=\\Delta H-T\\Delta S','ΔG, ΔH tính cùng đơn vị; T tính bằng kelvin; ΔS đổi đơn vị cho tương thích với ΔH.'),worked('Tính ΔG từ đại lượng đã cho','Ví dụ minh họa: ΔH=−10 kJ/mol, ΔS=−20 J/(mol·K), T=300 K.',['Đổi entropy: −20 J/(mol·K)=−0,020 kJ/(mol·K).','Tính $T\\Delta S=300(-0,020)=-6$ kJ/mol.','Áp dụng $\\Delta G=\\Delta H-T\\Delta S=-10-(-6)$.'],'ΔG=−4 kJ/mol; theo tiêu chuẩn Gibbs, chiều xét thuận lợi ở điều kiện đã cho.')],
];

const db = new DatabaseSync(databasePath);
const select = db.prepare('SELECT body_html FROM docs WHERE slug = ?');
const update = db.prepare('UPDATE docs SET body_html = ?, text = ? WHERE slug = ?');
const fts = db.prepare('UPDATE docs_fts SET text = ? WHERE rowid = (SELECT id FROM docs WHERE slug = ?)');
const lookup = new Map(lessons.map(([subject, key]) => [`${subject}-${key}`, key]));
for (const [subject, key, source] of lessons) {
  const row = select.get(key);
  assert.ok(row, `Thiếu bài ${key}`);
  assert.ok(!row.body_html.includes('supplemental-formula'), `Đã bổ sung bài ${key}`);
  assert.equal(lookup.get(`${subject}-${key}`), key);
}

const figure = addFigure('physics-flow','physics-flow.png','Sơ đồ dòng chảy qua ống.');
const figureTwo = addFigure('chem-gibbs','chem-gibbs.png','Minh họa Gibbs.');
for (const { relative } of assets.values()) {
  assert.ok(existsSync(join(assetsDirectory, relative)), `Thiếu hình nguồn đã render: ${relative}`);
}
const contentUpdates = lessons.map(([subject, key, formulaBox, example]) => {
  const old = select.get(key).body_html;
  const figures = key === 'ly-duoc-chat-luu' ? figure : key === 'hoa-duoc-nhiet-dong-hoa-hoc' ? figureTwo : '';
  const cleanOld = old.replace(/<p><small><strong>Nguồn:<\/strong>[\s\S]*?<\/p>/g, '');
  const html = `${cleanOld}\n<section class="supplemental-formula"><h4>Công thức và ví dụ tính</h4>${formulaBox}${example}${figures}</section>`;
  const plain = html.replace(/<[^>]*>/g,' ').replace(/&nbsp;/g,' ').replace(/&amp;/g,'&').replace(/\\\\[a-zA-Z]+/g,' ').replace(/\\s+/g,' ').trim();
  return { key, html, plain };
});
try {
  db.exec('BEGIN IMMEDIATE');
  for (const { key, html, plain } of contentUpdates) {
    assert.equal(update.run(html, plain, key).changes, 1, key);
    fts.run(plain, key);
  }
  db.exec('COMMIT');
} catch (error) {
  db.exec('ROLLBACK');
  db.close();
  throw error;
}
db.close();
writeContentJson(databasePath);
console.log(`Đã bổ sung công thức, ví dụ và ${assets.size} hình nguồn.`);
