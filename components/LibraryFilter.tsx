'use client';

import { useEffect, useRef, useState } from 'react';
import { useRouter } from 'next/navigation';

export default function LibraryFilter({ query, subject, kind, item }: { query: string; subject: string; kind: string; item: string }) {
  const [value, setValue] = useState(query);
  const timer = useRef<ReturnType<typeof setTimeout> | undefined>(undefined);
  const router = useRouter();

  useEffect(() => {
    const sync = () => {
      clearTimeout(timer.current);
      setValue(new URLSearchParams(window.location.search).get('q') ?? '');
    };
    window.addEventListener('popstate', sync);
    return () => {
      window.removeEventListener('popstate', sync);
      clearTimeout(timer.current);
    };
  }, [subject, kind]);

  function search(next: string, submit: boolean) {
    clearTimeout(timer.current);
    const term = next.trim();
    if (term === query) return;
    const params = new URLSearchParams();
    if (subject) params.set('subject', subject);
    if (kind !== 'all') params.set('kind', kind);
    if (item) params.set('item', item);
    if (term) params.set('q', term);
    const navigate = () => router[submit ? 'push' : 'replace'](`/${params.size ? `?${params}` : ''}`, { scroll: false });
    if (submit) navigate();
    else timer.current = setTimeout(navigate, 220);
  }

  return (
    <form action="/" className="library-search" onSubmit={(event) => { event.preventDefault(); search(value, true); }}>
      <input name="q" type="search" aria-label="Lọc tiêu đề" maxLength={160} placeholder={subject === 'all' ? 'Tìm trong thư viện…' : 'Tìm trong môn…'} value={value} onChange={(event) => { setValue(event.target.value); search(event.target.value, false); }} />
    </form>
  );
}
