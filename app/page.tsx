import Link from 'next/link';
import { getDocs, getDocTitles, getQuestions, getQuestionTitles, getSubjects } from '@/lib/db';
import { LibraryBody } from '@/components/CardReader';
import LibraryFilter from '@/components/LibraryFilter';
import SubjectMindmap from '@/components/SubjectMindmap';

export const dynamic = 'force-dynamic';

type Kind = 'doc' | 'question';
const types = [['all', 'Tất cả'], ['doc', 'Tài liệu'], ['question', 'Bài tập']] as const;
const labels = { doc: 'Tài liệu', question: 'Bài tập' };
const fold = (value: string) => value.toLowerCase().normalize('NFD').replace(/\p{M}/gu, '').replace(/đ/g, 'd');
const single = (value: string | string[] | undefined) => typeof value === 'string' ? value : '';

export default async function HomePage({ searchParams }: { searchParams: Promise<Record<string, string | string[] | undefined>> }) {
  const [params, subjects] = await Promise.all([searchParams, getSubjects()]);
  const subject = subjects.find(({ slug }) => slug === single(params.subject));
  const kind = types.find(([key]) => key === single(params.kind))?.[0] ?? 'all';
  const view = subject && single(params.view) === 'map' ? 'map' : 'list';
  const query = single(params.q).slice(0, 160).trim();
  const queryWords = fold(query).split(/\s+/).filter(Boolean);
  const groups = await Promise.all(subjects.map(async (course) => {
    const docs = await getDocTitles(course.slug);
    return [
      ...docs.map(({ slug, title }) => ({ slug, title, kind: 'doc' as Kind, course })),
      ...getQuestionTitles(course.slug).map(({ slug, title }) => ({ slug, title, kind: 'question' as Kind, course })),
    ].map((entry) => ({ ...entry, key: `${entry.course.slug}:${entry.kind}:${entry.slug}` }));
  }));
  const entries = groups.flat();
  const natural = entries.filter((entry) => (!subject || entry.course === subject) && (kind === 'all' || kind === entry.kind));
  const visible = natural.filter(({ title }) => queryWords.every((word) => fold(title).includes(word)));
  const requested = single(params.item);
  const active = view === 'map'
    ? entries.find((entry) => entry.course === subject && entry.key === requested)
    : visible.find((entry) => entry.key === requested) ?? visible[0];
  const docs = active?.kind === 'doc' ? await getDocs(active.course.slug) : [];
  const reading = !active ? undefined : active.kind === 'doc'
    ? docs.find((entry) => entry.slug === active.slug)
    : (await getQuestions(active.course.slug)).find((entry) => entry.slug === active.slug);
  const glossary = docs.find((doc) => doc.is_glossary && doc.slug !== active?.slug)?.body_html;

  function href({ course = subject?.slug ?? '', filter = kind, mode = view, term = query, item = active?.key ?? '', hash = '' } = {}) {
    const next = new URLSearchParams();
    if (course) next.set('subject', course);
    if (filter !== 'all') next.set('kind', filter);
    if (mode === 'map' && course) next.set('view', 'map');
    if (term) next.set('q', term);
    if (item) next.set('item', item);
    return `/${next.size ? `?${next}` : ''}${hash ? `#${hash}` : ''}`;
  }
  const search = new URLSearchParams();
  if (kind !== 'all') search.set('kind', kind);
  if (query) search.set('q', query);

  return (
    <main className="library">
      <header className="library-header">
        <Link className="library-brand" href="/">
          <svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" fill="none" stroke="currentColor" strokeWidth="1.5"><path d="M12 6v14M3 5h5c2 0 4 1 4 2 0-1 2-2 4-2h5v13h-5c-2 0-4 1-4 2 0-1-2-2-4-2H3z" /></svg>
          Almanach <span>Học Dược</span>
        </Link>
        <div className="library-tools">
          <LibraryFilter key={`${subject?.slug ?? ''}:${kind}:${view}`} query={query} subject={subject?.slug ?? ''} kind={kind} item={active?.key ?? ''} />
          <Link href={`/search${search.size ? `?${search}` : ''}`}>Tìm toàn văn</Link>
        </div>
      </header>
      <div className={`library-layout${view === 'map' ? ' library-map-layout' : ''}`}>
        <aside className="library-side">
          <p className="library-kicker">Môn học</p>
          <nav aria-label="Môn học">
            <Link href={href({ course: '', mode: 'list' })} aria-current={!subject ? 'page' : undefined} scroll={false}>Tất cả các môn</Link>
            {subjects.map((course) => <Link key={course.slug} href={href({ course: course.slug })} aria-current={subject === course ? 'page' : undefined} scroll={false}>{course.name}</Link>)}
          </nav>
        </aside>
        <section id="library-list" className="library-collection" aria-labelledby="library-title" tabIndex={-1}>
          <p className="library-kicker">{subject?.name ?? 'Ba môn học'}</p>
          <h1 id="library-title">Thư viện</h1>
          <nav className="library-tabs" aria-label="Loại nội dung">
            {types.map(([key, label]) => <Link key={key} href={href({ filter: key, mode: 'list' })} aria-current={view === 'list' && kind === key ? 'page' : undefined} scroll={false}>{label}</Link>)}
            {subject && <Link href={href({ mode: 'map' })} aria-current={view === 'map' ? 'page' : undefined} scroll={false}>Sơ đồ môn</Link>}
          </nav>
          {view === 'map' && subject ? <SubjectMindmap slug={subject.slug} name={subject.name} library /> : <>
            <p className="library-muted" aria-live="polite">{visible.length} mục</p>
            <ul className="library-results">
              {visible.map((entry) => <li key={entry.key}>
                <Link href={href({ item: entry.key, hash: 'library-reader' })} aria-current={entry === active ? 'true' : undefined} prefetch={false}>
                  <span>{labels[entry.kind]}{!subject && ` · ${entry.course.name}`}</span>
                  {entry.title}
                </Link>
              </li>)}
            </ul>
          </>}
        </section>
        <article id="library-reader" className="library-reader" aria-labelledby="library-reading-title" tabIndex={-1}>
          {active && reading ? <>
            <a className="library-back" href="#library-list">{view === 'map' ? 'Về sơ đồ' : 'Về danh sách'}</a>
            <p className="library-kicker">{active.course.name} / {labels[active.kind]}</p>
            <h2 id="library-reading-title">{reading.title}</h2>
            <LibraryBody key={active.key} html={reading.body_html} glossary={glossary} subject={active.course.slug} />
          </> : <>
            <h2 id="library-reading-title">{view === 'map' ? 'Chọn một đối tượng trên sơ đồ' : !natural.length && kind === 'question' ? 'Môn này chưa có bài tập' : 'Không có bài khớp từ khóa'}</h2>
            <p className="library-muted">{view === 'map' ? 'Chọn nút hoặc mở danh sách quan hệ để đọc bài liên quan.' : natural.length ? 'Thử từ khóa ngắn hơn hoặc bỏ bộ lọc.' : 'Chuyển sang Tài liệu để tiếp tục học.'}</p>
          </>}
        </article>
      </div>
      <footer className="library-footer"><Link href="/docs">Kho tài liệu</Link><Link href="/homework">Kho bài tập</Link></footer>
    </main>
  );
}
