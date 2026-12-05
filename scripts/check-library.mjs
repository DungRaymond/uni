import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';

const origin = process.argv[2] ?? 'http://localhost:3000';
async function page(path) {
  const response = await fetch(new URL(path, origin));
  assert.equal(response.status, 200);
  const html = await response.text();
  return html.split('</footer>', 1)[0];
}

const filtered = await page('/?subject=ly-duoc&kind=question');
assert.match(filtered, /Chưa có nội dung thuộc loại này/);
assert.match(filtered, /Bản đồ khái niệm môn Lý - Dược/);
assert.equal([...filtered.matchAll(/class="mindmap-node concept-hub"/g)].length, 5);
assert.match(filtered, /class="concept-zoom"[^>]*>100%<\/output>/);
assert.doesNotMatch(filtered, /legend-trend|legend-reaction/);
assert.match(filtered, /kind=question&amp;item=ly-duoc%3Adoc%3Aly-duoc-chat-luu#library-reader/);

const reading = await page('/?subject=ly-duoc&kind=question&view=map&item=ly-duoc%3Adoc%3Aly-duoc-chat-luu');
assert.match(reading, /id="library-reading-title">Cơ học chất lưu và ứng dụng trong ngành dược</);
assert.match(reading, /subject=ly-duoc&amp;kind=question#library-reader">Bản đồ khái niệm/);
assert.match(reading, /Q: lưu lượng thể tích; v: vận tốc trung bình; A: tiết diện ngang\.<\/small>/);
assert.doesNotMatch(reading, /Nguồn: Tập bài giảng/);

const exercise = await page('/?subject=y-duoc&item=y-duoc%3Aquestion%3Ay-duoc-tao-hong-cau');
assert.match(exercise, /erythropoietin/i);
assert.match(exercise, /Giải thích từng bước/);
assert.doesNotMatch(exercise, /<strong>Nguồn:<\/strong>/);

const chemistry = await page('/?subject=hoa-duoc&kind=question');
assert.match(chemistry, /id="library-reading-title">Bản đồ khái niệm/);
assert.equal([...chemistry.matchAll(/class="mindmap-node concept-hub"/g)].length, 4);
assert.match(chemistry, /aria-label="Mở chế độ toàn màn hình"/);
assert.equal([...chemistry.matchAll(/data-link="branch"/g)].length, 30);
for (const concept of ['Năng lượng ion hóa', 'VSEPR', 'Tích ion Q', 'Tách mức orbital d']) {
  assert.ok(chemistry.includes(`Mở bài: ${concept} —`), `Missing concept: ${concept}`);
}
assert.match(chemistry, /class="concept-zoom"[^>]*>100%<\/output>/);
const medicine = await page('/?subject=y-duoc');
assert.equal([...medicine.matchAll(/class="mindmap-node concept-hub"/g)].length, 6);
assert.match(medicine, /<a\b(?=[^>]*aria-label="Mở bài: Bơm Na⁺\/K⁺)(?=[^>]*item=y-duoc%3Adoc%3Ay-duoc-dien-the-mang#library-reader)/);
assert.match(chemistry, /data-link="trend"[^]*?độ âm điện thường tăng/);
assert.match(chemistry, /data-link="reaction"[^]*?\+ 4NH₃ \(dư\)/);
assert.match(chemistry, /kind=question&amp;item=hoa-duoc%3Adoc%3Ahoa-duoc-phuc-chat#library-reader/);

for (const [subject, topic, expected] of [
  ['ly-duoc', 'quang-pho-hap-thu', /Beer–Lambert/],
  ['y-duoc', 'do-huyet-ap', /xoang cảnh và quai động mạch chủ/],
  ['hoa-duoc', 'nhiet-dong-hoa-hoc', /Định luật Kirchhoff/],
]) {
  const slug = `${subject}-${topic}`;
  const item = encodeURIComponent(`${subject}:doc:${slug}`);
  const html = await page(`/?subject=${subject}&item=${item}`);
  assert.match(html, expected, slug);
  assert.doesNotMatch(html, /Nguồn:/, slug);
  const { docs } = JSON.parse(readFileSync(new URL(`../data/content/${subject}.json`, import.meta.url), 'utf8'));
  for (const { slug, body_html } of docs) {
    assert.match(body_html, /class="example-box"/, slug);
    assert.match(body_html, /<details>/, slug);
    assert.doesNotMatch(body_html, /Nguồn:/, slug);
  }
}
