import { redirect } from 'next/navigation';
import { getSubject } from '@/lib/db';
type Params = { params: Promise<{ subject: string }> };
export default async function SubjectHomeworkPage({ params }: Params) {
  const { subject } = await params;
  const found = await getSubject(subject);
  redirect(found ? `/docs/${found.slug}` : '/docs');
}
