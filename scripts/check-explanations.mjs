import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { DatabaseSync } from 'node:sqlite';

const root = path.resolve(import.meta.dirname, '..');
const db = new DatabaseSync(path.join(root, 'data/uni.db'), { readOnly: true });
let count = 0;
try {
  for (const subject of db.prepare('SELECT id,slug FROM subjects').all()) {
    const snapshot = JSON.parse(fs.readFileSync(path.join(root, 'data/content', `${subject.slug}.json`), 'utf8'));
    const docs = db.prepare('SELECT slug,body_html,text FROM docs WHERE subject_id=? ORDER BY sort').all(subject.id);
    assert.equal(snapshot.docs.length, docs.length, `${subject.slug}: snapshot thiếu tài liệu`);
    for (const doc of docs) {
      const exported = snapshot.docs.find(({ slug }) => slug === doc.slug);
      assert.equal(exported?.body_html, doc.body_html, `${doc.slug}: snapshot chưa đồng bộ`);
      assert.equal(exported?.text, doc.text, `${doc.slug}: text chưa đồng bộ`);
      assert(doc.text.trim().length > 500, `${doc.slug}: thiếu nội dung`);
      assert.match(doc.body_html, /<h4>/, `${doc.slug}: thiếu cấu trúc mục`);
      assert(!/[\x00-\x08\x0b\x0c\x0e-\x1f]/.test(doc.body_html), `${doc.slug}: escape MathJax lỗi`);
      assert(!/<(?:h[45]|summary|div)[^>]*>\s*(?:<[^>]*>\s*)*(?:\d+[.)]?\s*)?(?:Tự kiểm|Tự luyện|Bài tập|Đề bài|Đáp án|Đáp số)/i.test(doc.body_html), `${doc.slug}: còn mục bài tập`);
      assert(!/Qpropto1\/eta|EOF|cat >>|python - <</.test(doc.body_html), `${doc.slug}: công thức hoặc mã mẫu lỗi`);
      const tags = new Set(['p', 'h4', 'h5', 'ul', 'ol', 'li', 'strong', 'em', 'b', 'i', 'div', 'span', 'table', 'thead', 'tbody', 'tr', 'td', 'th', 'figure', 'a', 'img', 'figcaption', 'small', 'br', 'sup', 'sub', 'code']);
      const stack = [];
      for (const [markup, rawTag] of doc.body_html.matchAll(/<\/?([a-z][^\s/>]*)[^>]*>/gi)) {
        const tag = rawTag.toLowerCase();
        assert(tags.has(tag), `${doc.slug}: thẻ HTML ngoài mẫu hoặc dấu < chưa escape: ${tag}`);
        if (['img', 'br'].includes(tag)) continue;
        if (markup.startsWith('</')) assert.equal(stack.pop(), tag, `${doc.slug}: thẻ đóng sai ${tag}`);
        else stack.push(tag);
      }
      assert.equal(stack.length, 0, `${doc.slug}: thẻ chưa đóng`);
      for (const [, display, inline] of doc.body_html.matchAll(/\$\$([\s\S]*?)\$\$|\$([^$]*?)\$/g)) {
        const math = display ?? inline;
        assert(!/[\t\r\n]/.test(math), `${doc.slug}: escape thành tab hoặc xuống dòng trong công thức`);
        assert(!/(?<![\\a-zA-Z])(?:frac|varepsilon|Delta|mathrm|propto|theta|times|lambda)/.test(math), `${doc.slug}: lệnh MathJax mất dấu gạch chéo`);
      }
      for (const [, image] of doc.body_html.matchAll(/(?:src|href)="(\/images\/[^"?#]+)[^"]*"/g)) {
        assert(fs.existsSync(path.join(root, 'public', image)), `${doc.slug}: thiếu ảnh ${image}`);
      }
      count++;
    }
  }
  const fluid = db.prepare('SELECT body_html FROM docs WHERE subject_id=1 AND slug=?').get('ly-duoc-chat-luu').body_html;
  assert(!/bắt buộc phải\s*(?:<[^>]*>)*đẳng trương|CaCl₂ 0,9% ưu trương|muốn đẳng trương phải dùng glucose/i.test(fluid), 'Còn khẳng định sai về tonicity');
  assert.equal(db.prepare('PRAGMA integrity_check').get().integrity_check, 'ok');
  console.log(`PASS: ${count} tài liệu; snapshot, ảnh, cấu trúc và lỗi biên tập đã biết.`);
} finally {
  db.close();
}
