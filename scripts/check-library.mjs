import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { mindmaps, mindmapNodeSize } from '../lib/mindmaps.ts';

const origin = process.argv[2] ?? 'http://localhost:3000';
async function page(path) {
  const response = await fetch(new URL(path, origin));
  assert.equal(response.status, 200);
  const html = await response.text();
  return html.split('</footer>', 1)[0];
}

const filtered = await page('/?subject=ly-duoc&kind=question');
assert.match(filtered, /14 mục/);
assert.match(filtered, /ly-duoc-bt-c1-tinh-toan/);
assert.match(filtered, /Bản đồ khái niệm môn Lý - Dược/);
assert.equal([...filtered.matchAll(/class="mindmap-node concept-hub"/g)].length, 7);
for (const concept of ['Quang phổ UV–Vis', 'Bức xạ ion hóa', 'Điều hòa dòng chảy', 'Thông số dược động học', 'Tạo ảnh và Doppler', 'Tín hiệu điện sinh học', 'Chủ đề cấp 3', 'AUC / liều']) {
  assert.ok(filtered.includes(concept), `Missing Lý - Dược mindmap item: ${concept}`);
}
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
assert.equal([...chemistry.matchAll(/class="mindmap-node concept-subhub"/g)].length, 12);
assert.equal([...chemistry.matchAll(/class="mindmap-node concept-thirdhub"/g)].length, 18);
assert.equal([...chemistry.matchAll(/data-link="branch"/g)].length, 114);
for (const cluster of ['nonmetals', 'ions', 'complexes']) {
  assert.equal([...chemistry.matchAll(new RegExp(`class="mindmap-node concept-thirdhub" data-cluster="${cluster}"`, 'g'))].length, 6);
}
assert.match(chemistry, /<a\b(?=[^>]*aria-label="Mở bài: Đệm acetat — Chủ đề cấp 3")(?=[^>]*item=hoa-duoc%3Adoc%3Ahoa-duoc-dien-ly#library-reader)/);
for (const concept of ['Năng lượng ion hóa', 'VSEPR', 'Tích ion Q', 'Tách mức orbital d', 'Trường phối tử', 'Spin thấp', 'Định luật Raoult', 'MO phản liên kết']) {
  assert.ok(chemistry.includes(`Mở bài: ${concept} —`), `Missing concept: ${concept}`);
}
assert.match(chemistry, /class="concept-zoom"[^>]*>100%<\/output>/);
const medicine = await page('/?subject=y-duoc');
assert.equal([...medicine.matchAll(/class="mindmap-node concept-hub"/g)].length, 7);
for (const concept of ['Mô và tổ chức cơ thể', 'Cân bằng dịch', 'Điện thế và kích thích', 'Tạo máu và cầm máu', 'Dòng cơ chất và năng lượng', 'Chủ đề cấp 3', 'EPO kích thích tủy xương']) {
  assert.ok(medicine.includes(concept), `Missing Modul Y - Dược mindmap item: ${concept}`);
}
assert.match(medicine, /<a\b(?=[^>]*aria-label="Mở bài: Bơm Na⁺\/K⁺)(?=[^>]*item=y-duoc%3Adoc%3Ay-duoc-dien-the-mang#library-reader)/);
assert.match(chemistry, /data-link="trend"[^]*?độ âm điện thường tăng/);
assert.match(chemistry, /data-link="reaction"[^]*?\+ 4NH₃ \(dư\)/);
assert.match(chemistry, /kind=question&amp;item=hoa-duoc%3Adoc%3Ahoa-duoc-phuc-chat#library-reader/);

const kinetics = await page('/?subject=hoa-duoc&item=hoa-duoc%3Adoc%3Ahoa-duoc-toc-do-can-bang');
assert.match(kinetics, /Bậc phản ứng phải xác định bằng thực nghiệm/);
assert.match(kinetics, /<strong>Q &lt; K:<\/strong>/);
assert.match(kinetics, /<strong>Q &gt; K:<\/strong>/);
assert.match(kinetics, /<strong>Q = K:<\/strong>/);
assert.match(kinetics, /<div class="formula-box">\$\$v=k\[A\]\^m\[B\]\^n\$\$<\/div>/);

const atom = await page('/?subject=hoa-duoc&item=hoa-duoc%3Adoc%3Ahoa-duoc-nguyen-tu');
assert.match(atom, /Ví dụ — Z = 7, 19, 32/);
assert.match(atom, /src="\/images\/lesson-visuals\/hoa-duoc-nguyen-tu-3\.svg"/);
assert.match(atom, /href="\/xem-hinh\?src=\/images\/lesson-visuals\/hoa-duoc-nguyen-tu-3\.svg"/);

const viewer = await page('/xem-hinh?src=/images/lesson-visuals/hoa-duoc-nguyen-tu-3.svg');
assert.match(viewer, /aria-label="Độ phóng đại"/);
assert.match(viewer, /Tải SVG/);
assert.match(viewer, /Sao chép SVG/);
assert.match(viewer, /Ba nguyên tử: Z = 7, 19, 32/);

const crystal = await page('/?subject=hoa-duoc&item=hoa-duoc%3Adoc%3Ahoa-duoc-tinh-the');
const polarization = crystal.split('Bốn hình minh họa quy tắc Fajans')[1]?.split('2. Mạng, cơ sở và ô mạng')[0] ?? '';
const illustrations = [...polarization.matchAll(/<img\b[^>]*src="(\/images\/course-source\/ion-polarization-[a-z]+\.svg)"[^>]*alt="[^"]+"/g)];
assert.equal(new Set(illustrations.map(([, path]) => path)).size, 4);
for (const [, path] of illustrations) {
  assert.ok(polarization.includes(`href="/xem-hinh?src=${path}"`));
  const image = await fetch(new URL(path, origin));
  assert.equal(image.status, 200);
  assert.match(image.headers.get('content-type') ?? '', /^image\/svg\+xml\b/);
  await image.body?.cancel();
}

for (const [subject, topic, expected] of [
  ['ly-duoc', 'quang-pho-hap-thu', /Beer–Lambert/],
  ['ly-duoc', 'buc-xa-ion-hoa', /Bragg/],
  ['y-duoc', 'do-huyet-ap', /xoang cảnh và quai động mạch chủ/],
  ['hoa-duoc', 'nhiet-dong-hoa-hoc', /Định luật Kirchhoff/],
]) {
  const slug = `${subject}-${topic}`;
  const item = encodeURIComponent(`${subject}:doc:${slug}`);
  const html = await page(`/?subject=${subject}&item=${item}`);
  assert.match(html, expected, slug);
  assert.doesNotMatch(html, /Nguồn:/, slug);
  const { docs, questions } = JSON.parse(readFileSync(new URL(`../data/content/${subject}.json`, import.meta.url), 'utf8'));
  for (const [items, expected] of [[docs, 2], [questions, 1]]) {
    for (const { slug, body_html } of items) {
      const images = [...body_html.matchAll(/<img\b[^>]*src="(\/images\/lesson-visuals\/[a-z0-9-]+\.svg)"[^>]*alt="[^"]+"/g)];
      const paths = images.map(([, path]) => path);
      assert.ok(paths.length >= expected, slug);
      assert.equal(new Set(paths).size, paths.length, slug);
      for (const path of paths) assert.match(readFileSync(new URL(`../public${path}`, import.meta.url), 'utf8'), /^<svg\b/);
    }
  }
  for (const { slug, body_html } of docs) {
    for (const section of body_html.split(/<h4\b[^>]*>/i).slice(1)) {
      const heading = section.split('</h4>', 1)[0];
      if (!/Tự kiểm tra/i.test(heading) && /class="(?:example-box|formula-box)"/.test(section)) {
        assert.match(section, /<img\b[^>]*src="\/images\/[^"\s]+"/, `${slug}: ${heading}`);
      }
    }
    assert.match(body_html, /class="example-box"/, slug);
    assert.match(body_html, /<details>/, slug);
    assert.doesNotMatch(body_html, /Nguồn:/, slug);
  }
}

for (const [slug, map] of Object.entries(mindmaps)) {
  const { width, height } = map.canvas;
  const boxes = map.nodes.map((node) => {
    const [x, y] = node.position;
    const { w, h } = mindmapNodeSize(node, true);
    const cw = node.hub ? Math.max(210, node.label.length * 16 + 32) : Math.max(188, node.label.length * 13.5 + 32);
    const ch = node.hub ? 64 : 50;
    return { ...node, x, y, w, h, cw, ch };
  });
  for (const box of boxes) {
    assert.ok(box.x - box.w / 2 >= 30 && box.x + box.w / 2 <= width - 30, `${slug}: out-of-bounds X ${box.id}`);
    assert.ok(box.y - box.h / 2 >= 30 && box.y + box.h / 2 <= height - 30, `${slug}: out-of-bounds Y ${box.id}`);
  }
  for (let i = 0; i < boxes.length; i++) {
    for (let j = i + 1; j < boxes.length; j++) {
      const a = boxes[i];
      const b = boxes[j];
      const gap = Math.max(Math.abs(a.x - b.x) - (a.w + b.w) / 2, Math.abs(a.y - b.y) - (a.h + b.h) / 2);
      assert.ok(gap >= 28, `${slug}: node overlap/tight (${Math.round(gap)}px) ${a.id} <-> ${b.id}`);
      const cgap = Math.max(Math.abs(a.x - b.x) - (a.cw + b.cw) / 2, Math.abs(a.y - b.y) - (a.ch + b.ch) / 2);
      assert.ok(cgap >= 16, `${slug}: conservative overlap (${Math.round(cgap)}px) ${a.id} <-> ${b.id}`);
    }
  }
  const byId = new Map(boxes.map((b) => [b.id, b]));
  for (const edge of map.edges) {
    const from = byId.get(edge.from);
    const to = byId.get(edge.to);
    assert.ok(from && to, `${slug}: invalid edge ${edge.from} -> ${edge.to}`);
    const mx = edge.route ? edge.route[0] : (from.x + to.x) / 2;
    const my = (edge.route ? edge.route[1] : (from.y + to.y) / 2) - 13;
    const rw = edge.relation.length * 10.5 + 16;
    const rh = 24;
    for (const box of boxes) {
      const egap = Math.max(Math.abs(box.x - mx) - (box.w + rw) / 2, Math.abs(box.y - my) - (box.h + rh) / 2);
      assert.ok(egap >= 12, `${slug}: edge label "${edge.relation}" hits ${box.id}`);
    }
  }
}
