import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { mindmaps, mindmapNodeSize } from '../lib/mindmaps.ts';

const origin = process.argv[2] ?? 'http://localhost:3000';
async function page(path) {
  const response = await fetch(new URL(path, origin));
  assert.equal(response.status, 200);
  return (await response.text()).split('</footer>', 1)[0];
}
async function redirect(path, expected) {
  const response = await fetch(new URL(path, origin), { redirect: 'manual' });
  assert.equal(response.status, 307, path);
  assert.equal(response.headers.get('location'), expected, path);
}

// Public UI exposes docs only. Questions remain archive data, not rendered/searchable.
const home = await page('/?subject=ly-duoc&kind=question');
assert.doesNotMatch(home, /Bài tập|question-card|question-header|ly-duoc-bt-/i);
assert.match(home, /Tài liệu/);
const oldItem = await page('/?subject=y-duoc&item=y-duoc%3Aquestion%3Ay-duoc-tao-hong-cau');
assert.doesNotMatch(oldItem, /question-card|question-header|\/homework\//i);
assert.match(oldItem, /Bản đồ khái niệm|Chọn môn học/);
await redirect('/homework', '/docs');
await redirect('/homework/y-duoc', '/docs/y-duoc');
await redirect('/homework/not-a-subject', '/docs');
const api = await fetch(new URL('/api/search?q=erythropoietin&kind=question', origin));
assert.equal(api.status, 200);
const apiJson = await api.json();
assert.equal(apiJson.kind, 'doc');
assert.ok(apiJson.results.every((hit) => hit.kind === 'doc' && !hit.url.startsWith('/homework/')));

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
  // Archived questions retain their original assets; Slater is a text/table model.
  for (const [items, expected] of [[docs.filter(({ slug }) => slug !== 'hoa-duoc-thuyet-chan-slater'), 2], [questions, 1]]) {
    for (const { slug, body_html } of items) {
      const images = [...body_html.matchAll(/<img\b[^>]*src="(\/images\/lesson-visuals\/[a-z0-9-]+\.svg)"[^>]*alt="[^"]+"/g)];
      const paths = images.map(([, path]) => path);
      assert.ok(paths.length >= expected, slug);
      assert.equal(new Set(paths).size, paths.length, slug);
      for (const path of paths) assert.match(readFileSync(new URL(`../public${path}`, import.meta.url), 'utf8'), /^<svg\b/);
    }
  }
  for (const { slug, body_html } of docs) {
    // Explanations can use text/tables; images are checked above, not required per section.
    assert.match(body_html, /class="example-box"/, slug);
    assert.doesNotMatch(body_html, /<details>|Tự kiểm|Tự luyện/i, slug);
    for (const [, targetSubject, target] of body_html.matchAll(/href="\/docs\/([a-z-]+)#([a-z0-9-]+)"/g)) {
      const targetDocs = JSON.parse(readFileSync(new URL(`../data/content/${targetSubject}.json`, import.meta.url), 'utf8')).docs;
      assert.ok(targetDocs.some(({ slug }) => slug === target), `${slug}: link tài liệu hỏng ${target}`);
    }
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
