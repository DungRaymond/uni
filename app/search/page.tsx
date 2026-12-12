import type { CSSProperties } from 'react';
import type { Metadata } from 'next';
import Link from 'next/link';
import { search, type SearchHit } from '@/lib/db';
import SearchForm from '@/components/SearchForm';
import SiteFooter from '@/components/SiteFooter';

export const dynamic = 'force-dynamic';

export const metadata: Metadata = { title: 'Tìm kiếm' };

type SearchParams = Promise<{ q?: string; kind?: string }>;

function hrefFor(hit: SearchHit) {
  return `/docs/${hit.subject_slug}#${hit.slug}`;
}

export default async function SearchPage({ searchParams }: { searchParams: SearchParams }) {
  const params = await searchParams;
  const q = (params.q ?? '').trim();
  const kind = 'doc' as const;
  const results = q ? await search(q, kind, 60) : [];

  return (
    <>
      <header className="site-header">
        <span className="eyebrow">Tra cứu toàn văn</span>
        <h1>🔍 Tìm kiếm tài liệu</h1>
        <p>
          Tìm theo tiêu đề, nội dung, công thức hoặc từ khóa. Không phân biệt chữ hoa/thường và có thể
          gõ không dấu.
        </p>
      </header>

      <SearchForm defaultValue={q} />

      <div className="toolbar" style={{ marginTop: -6 }}>
        <span className="spacer" />
        <span style={{ fontSize: '0.82rem', color: 'var(--text-muted)' }}>
          {q ? `${results.length} kết quả` : 'Nhập từ khóa để bắt đầu'}
        </span>
      </div>

      {!q ? (
        <div className="empty-state">
          <strong>Bạn muốn tìm gì?</strong>
          Thử <Link href="/search?q=nhiệt+hóa+học">nhiệt hóa học</Link>,{' '}
          <Link href="/search?q=Poiseuille">Poiseuille</Link>,{' '}
          <Link href="/search?q=huyết+áp">huyết áp</Link> hoặc{' '}
          <Link href="/search?q=polymorph">polymorph</Link>.
        </div>
      ) : results.length === 0 ? (
        <div className="empty-state">
          <strong>Không tìm thấy kết quả cho “{q}”</strong>
          Thử từ khóa ngắn hơn hoặc gõ không dấu.
        </div>
      ) : (
        <>
          {results.map((hit) => (
            <Link
              key={`${hit.kind}-${hit.slug}`}
              href={hrefFor(hit)}
              className="search-result"
              style={
                {
                  '--accent': hit.accent,
                  '--accent-soft': `${hit.accent}1a`,
                } as CSSProperties
              }
            >
              <div className="result-meta">
                <span className="result-kind">TÀI LIỆU</span>
                <span>
                  {hit.subject_emoji} {hit.subject_name}
                </span>
                <span>#{hit.slug}</span>
              </div>
              <h3>{hit.title}</h3>
              <p dangerouslySetInnerHTML={{ __html: hit.snippet || '' }} />
            </Link>
          ))}
        </>
      )}

      <SiteFooter />
    </>
  );
}
