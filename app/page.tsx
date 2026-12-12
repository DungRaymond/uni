import Link from 'next/link';
import { getDocs, getDocTitles, getSubjects } from '@/lib/db';
import { LibraryBody } from '@/components/CardReader';
import LibraryFilter from '@/components/LibraryFilter';
import SubjectMindmap from '@/components/SubjectMindmap';

export const dynamic = 'force-dynamic';

type Kind = 'doc';
const fold = (value: string) => value.toLowerCase().normalize('NFD').replace(/\p{M}/gu, '').replace(/đ/g, 'd');
const single = (value: string | string[] | undefined) => typeof value === 'string' ? value : '';

export default async function HomePage({ searchParams }: { searchParams: Promise<Record<string, string | string[] | undefined>> }) {
  const [params, subjects] = await Promise.all([searchParams, getSubjects()]);
  const scope = single(params.subject) || (Object.keys(params).length === 0 ? subjects[0]?.slug ?? '' : '');
  const subject = subjects.find(({ slug }) => slug === scope);
  const course = subject?.slug ?? 'all';
  const query = single(params.q).slice(0, 160).trim();
  const queryWords = fold(query).split(/\s+/).filter(Boolean);
  const groups = await Promise.all(subjects.map(async (course) => {
    const docs = await getDocTitles(course.slug);
    return docs.map(({ slug, title }) => ({ slug, title, kind: 'doc' as Kind, course, key: `${course.slug}:doc:${slug}` }));
  }));
  const entries = groups.flat();
  const natural = entries.filter((entry) => !subject || entry.course === subject);
  const visible = natural.filter(({ title }) => queryWords.every((word) => fold(title).includes(word)));
  const requested = single(params.item);
  const active = entries.find((entry) => (!subject || entry.course === subject) && entry.key === requested)
    ?? (requested.includes(':question:') ? undefined : subject ? undefined : visible[0]);
  const docs = active ? await getDocs(active.course.slug) : [];
  const reading = active ? docs.find((entry) => entry.slug === active.slug) : undefined;
  const glossary = docs.find((doc) => doc.is_glossary && doc.slug !== active?.slug)?.body_html;

  function href({ scope = course, term = query, item = requested, hash = '' } = {}) {
    const next = new URLSearchParams({ subject: scope });
    if (term) next.set('q', term);
    if (item && !item.includes(':question:')) next.set('item', item);
    return `/?${next}${hash ? `#${hash}` : ''}`;
  }
  const search = new URLSearchParams();
  if (query) search.set('q', query);

  return (
    <main className="library">
      <header className="library-header">
        <Link className="library-brand" href="/">
          <svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" fill="none" stroke="currentColor" strokeWidth="1.5"><path d="M12 6v14M3 5h5c2 0 4 1 4 2 0-1 2-2 4-2h5v13h-5c-2 0-4 1-4 2 0-1-2-2-4-2H3z" /></svg>
          Almanach <span>Học Dược</span>
        </Link>
        <Link className="library-full-search" href={`/search${search.size ? `?${search}` : ''}`}>Tìm toàn văn</Link>
      </header>
      <div className="library-layout">
        <aside className="library-side">
          <p className="library-kicker">01 · Môn học</p>
          <nav aria-label="Môn học">
            {subjects.map(({ slug, name }) => <Link key={slug} href={href({ scope: slug, term: '', item: '', hash: 'library-reader' })} aria-current={course === slug ? 'page' : undefined}>{name}<span>Xem sơ đồ và bài học</span></Link>)}
            <Link href={href({ scope: 'all', term: '', item: '' })} aria-current={!subject ? 'page' : undefined} scroll={false}>Tất cả các môn</Link>
          </nav>
        </aside>
        <section id="library-list" className="library-collection" aria-labelledby="library-title" tabIndex={-1}>
          <h1 id="library-title" className="library-kicker">02 · Thư viện tài liệu</h1>
          <LibraryFilter key={course} query={query} subject={course} kind="doc" item={requested} />
          <p className="library-muted" aria-live="polite">{visible.length ? `${visible.length} mục` : natural.length ? 'Không có mục khớp từ khóa.' : 'Chưa có nội dung.'}</p>
          <ul className="library-results">
            {visible.map((entry) => <li key={entry.key}><Link href={href({ item: entry.key, hash: 'library-reader' })} aria-current={entry === active ? 'true' : undefined} prefetch={false}><span>Tài liệu{!subject && ` · ${entry.course.name}`}</span>{entry.title}</Link></li>)}
          </ul>
        </section>
        <article id="library-reader" className="library-reader" aria-labelledby="library-reading-title" tabIndex={-1}>
          <div className="library-reader-top"><p className="library-kicker">03 · Khung đọc</p><a className="library-back" href="#library-list">Về danh sách</a>{subject && reading && <Link className="library-map-link" href={href({ item: '', hash: 'library-reader' })}>Bản đồ khái niệm</Link>}</div>
          {active && reading ? <><p className="library-kicker">{active.course.name} / Tài liệu</p><h2 id="library-reading-title">{reading.title}</h2><LibraryBody key={active.key} html={reading.body_html.replace(/<p><small><strong>Nguồn:<\/strong>[^<]*<\/small><\/p>\s*$/, '').replace(/(<small>[^<]*?) Nguồn: [^<]*(<\/small>)/g, '$1$2')} glossary={glossary} subject={active.course.slug} /></> : subject ? <><h2 id="library-reading-title">Bản đồ khái niệm</h2><p className="library-muted">{subject.name} · Mở toàn màn hình rồi chọn một nút hoặc đường nối để xem giải thích.</p><SubjectMindmap slug={subject.slug} name={subject.name} libraryHref={href({ item: '' })} /></> : <><h2 id="library-reading-title">Chọn môn học</h2><p className="library-muted">Chọn một môn để xem sơ đồ hoặc mở bài từ danh sách.</p></>}
        </article>
      </div>
      <footer className="library-footer"><Link href="/docs">Kho tài liệu</Link></footer>
    </main>
  );
}
