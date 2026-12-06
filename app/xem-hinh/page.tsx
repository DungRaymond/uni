import fs from 'node:fs';
import path from 'node:path';
import Link from 'next/link';
import { notFound } from 'next/navigation';
import SvgViewer from '@/components/SvgViewer';

export const dynamic = 'force-dynamic';

export async function generateMetadata({ searchParams }: { searchParams: Promise<Record<string, string | string[] | undefined>> }) {
  const src = single((await searchParams).src);
  return { title: src ? `Xem hình: ${path.basename(src, '.svg')}` : 'Xem hình minh họa' };
}

const single = (value: string | string[] | undefined) => (typeof value === 'string' ? value : '');
const SAFE = /^\/images\/(lesson-visuals|course-source)\/[a-z0-9-]+\.svg$/;

export default async function XemHinhPage({ searchParams }: { searchParams: Promise<Record<string, string | string[] | undefined>> }) {
  const src = single((await searchParams).src);
  if (!SAFE.test(src)) notFound();
  const file = path.join(process.cwd(), 'public', src);
  if (!fs.existsSync(file)) notFound();
  const markup = fs.readFileSync(file, 'utf8');
  const title = markup.match(/<title id="title">([^<]*)<\/title>/)?.[1] ?? path.basename(src, '.svg');
  const back = `/?subject=${path.basename(src).split('-').slice(0, 2).join('-')}`;
  return (
    <main className="svg-page">
      <nav className="svg-page-nav">
        <Link href={back} className="svg-back">← Về thư viện</Link>
        <span className="svg-page-kicker">HÌNH MINH HỌA · XEM LỚN</span>
      </nav>
      <h1 className="svg-page-title">{title}</h1>
      <SvgViewer src={src} markup={markup} title={title} />
    </main>
  );
}