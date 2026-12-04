import assert from 'node:assert/strict';
import { existsSync, mkdtempSync, renameSync, rmdirSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { backup, DatabaseSync } from 'node:sqlite';
import { subjects, lessons, exercises } from '../data/study-sources.mjs';
import { mindmaps } from '../lib/mindmaps.ts';
import { writeContentJson } from './export-data.mjs';

const root = join(import.meta.dirname, '..');
const dbPath = join(root, 'data', 'uni.db');
const backupDir = mkdtempSync(join(tmpdir(), 'almanach-db-backup-'));
const backupPath = join(backupDir, 'uni.db');
const escapeHtml = (value) => value.replace(/[&<>]/g, (char) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;' })[char]);

const previous = new DatabaseSync(dbPath, { readOnly: true });
const changesBefore = previous.prepare('PRAGMA data_version').get().data_version;
await backup(previous, backupPath);
const schema = previous.prepare(`SELECT sql FROM sqlite_schema WHERE name IN
  ('subjects', 'docs', 'questions', 'idx_docs_subject', 'idx_questions_subject', 'meta', 'docs_fts', 'questions_fts') ORDER BY rowid`).all();
assert.equal(schema.length, 8, 'Schema SQLite không khớp');

const stagedDir = mkdtempSync(join(root, 'data', '.rebuild-'));
const candidatePath = join(stagedDir, 'uni.db');
const candidate = new DatabaseSync(candidatePath);
try {
  candidate.exec('PRAGMA foreign_keys = ON; BEGIN;');
  for (const { sql } of schema) candidate.exec(sql);
  const insertSubject = candidate.prepare('INSERT INTO subjects (slug, name, accent, accent_soft, description, badge_doc, badge_hw, sort) VALUES (?, ?, ?, ?, ?, ?, ?, ?)');
  const insertDoc = candidate.prepare('INSERT INTO docs (subject_id, slug, num, title, tag, body_html, text, sort) VALUES (?, ?, ?, ?, ?, ?, ?, ?)');
  const insertQuestion = candidate.prepare('INSERT INTO questions (subject_id, slug, num, title, status, note, body_html, text, sort) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)');
  for (const [sort, [slug, name, accent, soft, description]] of subjects.entries()) {
    const docs = lessons[slug];
    const questions = exercises[slug] ?? [];
    assert.ok(docs?.length, `Thiếu tài liệu cho ${slug}`);
    const keys = new Set(docs.map(([key]) => key));
    const map = mindmaps[slug];
    assert.ok(map?.nodes.length, `Thiếu sơ đồ cho ${slug}`);
    const nodes = new Set(map.nodes.map(({ id }) => id));
    const hubs = new Set(map.nodes.filter(({ hub }) => hub).map(({ id }) => id));
    assert.equal(nodes.size, map.nodes.length, `Nút sơ đồ bị trùng: ${slug}`);
    for (const { id, lesson, cluster } of map.nodes) {
      assert.ok(keys.has(lesson) && (!cluster || hubs.has(cluster)), `Nút sơ đồ sai: ${slug}/${id}`);
    }
    for (const { from, to, relation } of map.edges) {
      assert.ok(nodes.has(from) && nodes.has(to) && relation, `Liên kết sơ đồ sai: ${slug}/${from}/${to}`);
    }
    const { lastInsertRowid: id } = insertSubject.run(slug, name, accent, soft, description, `${docs.length} tài liệu`, `${questions.length} bài tập`, sort);
    for (const [kind, items] of [['doc', docs], ['question', questions]]) {
      for (const [index, [key, title, source, sections]] of items.entries()) {
        assert.match(key, /^[a-z0-9-]+$/);
        assert.ok(source && sections.length && sections.every(([heading, body]) => heading && body), `Thiếu nội dung hoặc nguồn: ${key}`);
        for (const citation of source.split('; ')) {
          const file = citation.match(/^(.+?\.(?:pdf|pptx|docx)), /)?.[1];
          assert.ok(file && existsSync(join(root, 'tai-lieu', file)), `Không tìm thấy nguồn: ${citation}`);
        }
        const html = sections.map(([heading, body]) => `<h4>${escapeHtml(heading)}</h4><p>${escapeHtml(body)}</p>`).join('') + `<p><small><strong>Nguồn:</strong> ${escapeHtml(source)}</small></p>`;
        const text = [...sections.flat(), `Nguồn: ${source}`].join(' ');
        const itemSlug = `${slug}-${key}`;
        if (kind === 'doc') insertDoc.run(id, itemSlug, String(index + 1), title, 'Theo tài liệu môn', html, text, index);
        else insertQuestion.run(id, itemSlug, String(index + 1), title, 'Có lời giải', '', html, text, index);
      }
    }
  }
  candidate.exec(`INSERT INTO meta VALUES ('fts', '1'), ('source', 'tai-lieu');
    INSERT INTO docs_fts(docs_fts) VALUES ('rebuild');
    INSERT INTO questions_fts(questions_fts) VALUES ('rebuild');
    INSERT INTO docs_fts(docs_fts, rank) VALUES ('integrity-check', 1);
    INSERT INTO questions_fts(questions_fts, rank) VALUES ('integrity-check', 1);
    COMMIT;`);
  assert.equal(candidate.prepare('PRAGMA integrity_check').get().integrity_check, 'ok');
  assert.deepEqual(candidate.prepare('PRAGMA foreign_key_check').all(), []);
  assert.equal(previous.prepare('PRAGMA data_version').get().data_version, changesBefore, 'DB cũ thay đổi trong lúc dựng, chưa thay file');
} finally {
  candidate.close();
  previous.close();
}

const old = new DatabaseSync(dbPath);
try {
  assert.equal(old.prepare('PRAGMA wal_checkpoint(TRUNCATE)').get().busy, 0, 'DB đang được ghi bởi tiến trình khác');
  assert.equal(old.prepare('PRAGMA journal_mode = DELETE').get().journal_mode, 'delete', 'Không thể đóng WAL của DB cũ');
} finally {
  old.close();
}
console.log(`Bản sao DB cũ: ${backupPath}`);
renameSync(candidatePath, dbPath);
rmdirSync(stagedDir);
console.log(writeContentJson(dbPath));
