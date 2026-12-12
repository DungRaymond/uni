import Link from 'next/link';
import type { CSSProperties } from 'react';
import { getDocs, type Subject } from '@/lib/db';

const accentStyle = (subject: Subject) =>
  ({
    '--accent': subject.accent,
    '--accent-soft': subject.accent_soft,
    '--primary': subject.accent,
  }) as CSSProperties;

export function StatsRow({ subjects }: { subjects: Subject[] }) {
  const docs = subjects.reduce((sum, subject) => sum + subject.doc_count, 0);
  return (
    <div className="stat-row">
      <div className="stat">
        <strong>{docs}</strong>
        <span>chuyên đề &amp; giáo trình</span>
      </div>
      <div className="stat">
        <strong>{subjects.length}</strong>
        <span>môn học</span>
      </div>
      <div className="stat">
        <strong style={{ fontSize: '1.1rem', paddingTop: 5 }}>SQLite</strong>
        <span>cơ sở dữ liệu nội bộ</span>
      </div>
    </div>
  );
}

export async function DocsOverview({ subjects }: { subjects: Subject[] }) {
  return (
    <>
      {await Promise.all(subjects.map(async (subject) => {
        const docs = await getDocs(subject.slug);
        return (
          <article
            key={subject.slug}
            id={`subject-${subject.slug}`}
            className="subject-card is-accent"
            style={accentStyle(subject)}
          >
            <div className="subject-header">
              <div className="subject-title">
                <span>
                  {subject.emoji} Môn: {subject.name}
                </span>
                <span className="subject-badge">{subject.doc_count} tài liệu</span>
              </div>
            </div>
            <div className="subject-body">
              <p className="subject-desc">{subject.description}</p>
              <ul className="topic-list">
                {docs.map((doc) => (
                  <li key={doc.slug} className="topic-item">
                    <span className="num">{doc.num}</span>
                    <span>{doc.title}</span>
                  </li>
                ))}
              </ul>
              <div className="action-row">
                <Link
                  href={`/docs/${subject.slug}`}
                  className="btn btn-primary btn-lg"
                  style={{ background: subject.accent, borderColor: subject.accent }}
                >
                  📂 Mở toàn bộ tài liệu {subject.name} ({subject.doc_count} tài liệu) →
                </Link>
              </div>
            </div>
          </article>
        );
      }))}
    </>
  );
}
