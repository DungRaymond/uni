import assert from 'node:assert/strict';

const origin = process.argv[2] ?? 'http://localhost:3000';
async function page(path) {
  const response = await fetch(new URL(path, origin));
  assert.equal(response.status, 200);
  const html = await response.text();
  return html.split('</footer>', 1)[0];
}

const filtered = await page('/?subject=ly-duoc&kind=question');
assert.match(filtered, /Chưa có nội dung thuộc loại này/);
assert.match(filtered, /Mindmap môn Lý - Dược/);
assert.match(filtered, /kind=question&amp;item=ly-duoc%3Adoc%3Aly-duoc-chat-luu#library-reader/);

const reading = await page('/?subject=ly-duoc&kind=question&view=map&item=ly-duoc%3Adoc%3Aly-duoc-chat-luu');
assert.match(reading, /id="library-reading-title">Cơ học chất lưu và ứng dụng trong ngành dược</);
assert.match(reading, /subject=ly-duoc&amp;kind=question#library-reader">Sơ đồ môn/);
assert.match(reading, /Q: lưu lượng thể tích; v: vận tốc trung bình; A: tiết diện ngang\.<\/small>/);
assert.doesNotMatch(reading, /Nguồn: Tập bài giảng/);

const exercise = await page('/?subject=y-duoc&item=y-duoc%3Aquestion%3Ay-duoc-tao-hong-cau');
assert.match(exercise, /Mức cung cấp oxy cho mô/);
assert.doesNotMatch(exercise, /<strong>Nguồn:<\/strong>/);

const chemistry = await page('/?subject=hoa-duoc&kind=question');
assert.match(chemistry, /id="library-reading-title">Bản đồ khái niệm/);
assert.equal([...chemistry.matchAll(/class="mindmap-node concept-hub"/g)].length, 4);
assert.equal([...chemistry.matchAll(/data-link="branch"/g)].length, 30);
for (const concept of ['Năng lượng ion hóa', 'VSEPR', 'Tích ion Q', 'Tách mức orbital d']) {
  assert.ok(chemistry.includes(`Mở bài: ${concept} —`), `Missing concept: ${concept}`);
}
assert.match(chemistry, /class="concept-zoom"[^>]*>100%<\/output>/);
assert.doesNotMatch(filtered, /class="concept-zoom"/);
assert.match(chemistry, /data-link="trend"[^]*?độ âm điện thường tăng/);
assert.match(chemistry, /data-link="reaction"[^]*?\+ 4NH₃ \(dư\)/);
assert.match(chemistry, /kind=question&amp;item=hoa-duoc%3Adoc%3Ahoa-duoc-phuc-chat#library-reader/);
