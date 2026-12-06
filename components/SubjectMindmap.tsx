'use client';

import Link from 'next/link';
import { useEffect, useRef, useState, type PointerEvent, type WheelEvent } from 'react';
import { mindmaps, mindmapNodeSize } from '@/lib/mindmaps';
import { LibraryBody } from '@/components/CardReader';

type Lesson = { slug: string; title: string; body_html: string };

type Point = { x: number; y: number };
type View = { scale: number; x: number; y: number };
const initialView: View = { scale: 1, x: 0, y: 0 };
const bounds = (value: number, min: number, max: number) => Math.min(max, Math.max(min, value));
const mapPoint = (viewport: HTMLDivElement, x: number, y: number) =>
  new DOMPoint(x, y).matrixTransform(viewport.querySelector('svg')!.getScreenCTM()!.inverse());

export default function SubjectMindmap({ slug, name, libraryHref, lessons = [], glossary }: { slug: string; name: string; libraryHref?: string; lessons?: Lesson[]; glossary?: string }) {
  const map = mindmaps[slug];
  const maxScale = map?.nodes.some(({ kind }) => kind === 'Chủ đề cấp 3') ? 10 : map?.nodes.some(({ hub, cluster }) => hub && cluster) ? 7 : map?.canvas ? 4 : 2.5;
  const viewport = useRef<HTMLDivElement>(null);
  const pointers = useRef(new Map<number, Point>());
  const gesture = useRef<{ start: Point; view: View; distance?: number; anchor?: Point } | null>(null);
  const [view, setView] = useState(initialView);
  const [fullscreen, setFullscreen] = useState(false);
  const [selectedLesson, setSelectedLesson] = useState<Lesson | null>(null);

  useEffect(() => {
    setView(initialView);
    const move = (event: globalThis.PointerEvent) => {
      if (!pointers.current.has(event.pointerId) || !viewport.current) return;
      const point = mapPoint(viewport.current, event.clientX, event.clientY);
      pointers.current.set(event.pointerId, point);
      const active = gesture.current;
      if (!active) return;
      if (pointers.current.size === 2 && active.distance && active.anchor) {
        const [a, b] = [...pointers.current.values()];
        const distance = Math.hypot(a.x - b.x, a.y - b.y);
        const focus = { x: (a.x + b.x) / 2, y: (a.y + b.y) / 2 };
        const scale = bounds(active.view.scale * distance / active.distance, .65, maxScale);
        const ratio = scale / active.view.scale;
        setView({ scale, x: focus.x - (active.anchor.x - active.view.x) * ratio, y: focus.y - (active.anchor.y - active.view.y) * ratio });
      } else if (pointers.current.size === 1 && !active.distance) {
        setView({ ...active.view, x: active.view.x + point.x - active.start.x, y: active.view.y + point.y - active.start.y });
      }
    };
    const end = (event: globalThis.PointerEvent) => {
      if (!pointers.current.has(event.pointerId)) return;
      pointers.current.delete(event.pointerId);
      gesture.current = null;
    };
    window.addEventListener('pointermove', move);
    window.addEventListener('pointerup', end);
    window.addEventListener('pointercancel', end);
    return () => {
      window.removeEventListener('pointermove', move);
      window.removeEventListener('pointerup', end);
      window.removeEventListener('pointercancel', end);
      pointers.current.clear();
      gesture.current = null;
    };
  }, [slug, maxScale]);
  useEffect(() => {
    if (!fullscreen) return;
    const previous = document.body.style.overflow;
    const keydown = (event: globalThis.KeyboardEvent) => { if (event.key === 'Escape') setFullscreen(false); };
    document.body.style.overflow = 'hidden';
    window.addEventListener('keydown', keydown);
    return () => {
      document.body.style.overflow = previous;
      window.removeEventListener('keydown', keydown);
    };
  }, [fullscreen]);
  if (!map?.nodes.length) return null;

  const nodeMap = new Map(map.nodes.map((node) => [node.id, node]));
  const concept = Boolean(map.canvas);
  const boundsFor = map.canvas ?? { width: 860, height: Math.max(520, Math.ceil(map.nodes.length / 4) * 82 + 100) };
  const clusterColor = (node: (typeof map.nodes)[number]) => {
    while (node.cluster) node = nodeMap.get(node.cluster)!;
    return node.hub ? node.id : undefined;
  };
  const positions = new Map(map.nodes.map((node, index) => [node.id, {
    x: node.position?.[0] ?? 101 + (index % 4) * 205,
    y: node.position?.[1] ?? 64 + Math.floor(index / 4) * 82,
    ...mindmapNodeSize(node, concept),
  }]));
  const borderPoint = (from: { x: number; y: number; w: number; h: number }, toward: Point) => {
    if (!concept) return from;
    const dx = toward.x - from.x;
    const dy = toward.y - from.y;
    const ratio = 1 / Math.max(Math.abs(dx) / (from.w / 2 + 3), Math.abs(dy) / (from.h / 2 + 3));
    return { x: from.x + dx * ratio, y: from.y + dy * ratio };
  };
  const mapLabel = concept ? 'Bản đồ khái niệm' : 'Mindmap';

  const href = (lesson: string) => libraryHref
    ? `${libraryHref}&${new URLSearchParams({ item: `${slug}:doc:${slug}-${lesson}` })}#library-reader`
    : `#${slug}-${lesson}`;
  const LessonLink = libraryHref ? Link : 'a';
  const linkOptions = libraryHref ? { prefetch: false as const } : {};
  const marker = `mindmap-arrow-${slug}`;
  const zoomAt = (scale: number, point: Point) => setView((current) => {
    const next = bounds(scale, .65, maxScale);
    const ratio = next / current.scale;
    return { scale: next, x: point.x - (point.x - current.x) * ratio, y: point.y - (point.y - current.y) * ratio };
  });
  const local = (event: PointerEvent | WheelEvent) => mapPoint(viewport.current!, event.clientX, event.clientY);
  const center = { x: boundsFor.width / 2, y: boundsFor.height / 2 };
  const branches = map.nodes.filter((node) => node.cluster).map((node) => ({
    from: node.cluster!, to: node.id, kind: 'branch' as const, relation: 'gồm', route: undefined,
  }));
  const pointerDown = (event: PointerEvent<HTMLDivElement>) => {
    if ((event.target as Element).closest('a')) return;
    event.preventDefault();
    const point = local(event);
    pointers.current.set(event.pointerId, point);
    if (pointers.current.size === 2) {
      const [a, b] = [...pointers.current.values()];
      const distance = Math.hypot(a.x - b.x, a.y - b.y);
      const anchor = { x: (a.x + b.x) / 2, y: (a.y + b.y) / 2 };
      gesture.current = { start: anchor, view, distance, anchor };
    } else gesture.current = { start: point, view };
  };
  return (
    <section className={`subject-mindmap${concept ? ' concept-map' : ''}${fullscreen ? ' mindmap-fullscreen' : ''}`} aria-label={`${mapLabel} môn ${name}`}>
      {!libraryHref && <h2>{concept ? mapLabel : 'Sơ đồ theo đối tượng'}</h2>}
      {concept && <div className="mindmap-fullscreen-controls">
        {!fullscreen ? <button type="button" aria-label="Mở chế độ toàn màn hình" onClick={() => { setSelectedLesson(null); setFullscreen(true); }}>Toàn màn hình</button> : <button type="button" aria-label="Thoát toàn màn hình" onClick={() => { setFullscreen(false); setSelectedLesson(null); }}>Thoát toàn màn hình <span aria-hidden="true">×</span></button>}
      </div>}
      {concept && <ul className="concept-legend" aria-label="Chú giải đường nối"><li><i className="legend-branch" aria-hidden="true" />Nhánh trong cụm</li>{map.edges.some(({ kind }) => kind === 'trend') && <li><i className="legend-trend" aria-hidden="true" />Xu hướng tuần hoàn</li>}{map.edges.some(({ kind }) => kind === 'reaction') && <li><i className="legend-reaction" aria-hidden="true" />Chuyển hóa</li>}<li><i className="legend-relation" aria-hidden="true" />Quan hệ có hướng</li></ul>}
      <div className="mindmap-controls">
        <span>Kéo để di chuyển · Chụm hai ngón để thu phóng</span>
        <button type="button" aria-label="Thu nhỏ sơ đồ" onClick={() => zoomAt(view.scale / 1.2, center)}>−</button>
        {concept && <output className="concept-zoom" aria-label="Mức thu phóng">{`${Math.round(view.scale * 100)}%`}</output>}
        <button type="button" aria-label="Phóng to sơ đồ" onClick={() => zoomAt(view.scale * 1.2, center)}>+</button>
        <button type="button" onClick={() => setView(initialView)}>Đặt lại</button>
      </div>
      <div ref={viewport} className="mindmap-viewport" style={{ aspectRatio: `${boundsFor.width} / ${boundsFor.height}` }} onPointerDown={pointerDown} onWheel={(event) => { if (event.ctrlKey || event.metaKey) { event.preventDefault(); zoomAt(view.scale * Math.exp(-event.deltaY * .002), local(event)); } }}>
        <svg viewBox={`0 0 ${boundsFor.width} ${boundsFor.height}`} role={concept ? 'group' : 'img'} aria-label={`${mapLabel} môn ${name}. Bấm nút để mở bài.`}>
          <defs>
            <marker id={marker} viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M1 1L9 5L1 9Z" className="mindmap-arrowhead" /></marker>
            {concept && <>
              <marker id={`${marker}-trend`} viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="var(--concept-trend)" strokeWidth="1.6" /></marker>
              <marker id={`${marker}-reaction`} viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9Z" fill="var(--concept-reaction)" /></marker>
            </>}
          </defs>
          <g transform={`translate(${view.x} ${view.y}) scale(${view.scale})`}>
            {concept && map.nodes.filter((node) => node.hub).map((node) => {
              const { x, y } = positions.get(node.id)!;
              const rx = node.kind === 'Chủ đề cấp 3' ? 142 : node.cluster ? 158 : 185;
              const ry = node.kind === 'Chủ đề cấp 3' ? 76 : node.cluster ? 108 : 142;
              return <g key={node.id} className="concept-halo" data-cluster={clusterColor(node)} aria-hidden="true">
                <ellipse className="concept-halo-fill" cx={x} cy={y} rx={rx} ry={ry} />
                <ellipse className="concept-halo-orbit" cx={x} cy={y} rx={rx - 13} ry={ry - 13} />
              </g>;
            })}
            {[...branches, ...map.edges].map((edge, index) => {
              const from = positions.get(edge.from)!;
              const to = positions.get(edge.to)!;
              const route = edge.route && { x: edge.route[0], y: edge.route[1] };
              const start = borderPoint(from, route ?? to);
              const end = borderPoint(to, route ?? from);
              const middle = route ?? { x: (start.x + end.x) / 2, y: (start.y + end.y) / 2 };
              const kind = edge.kind ?? 'relation';
              const arrow = kind === 'branch' ? undefined : `url(#${marker}${kind === 'reaction' || kind === 'trend' ? `-${kind}` : ''})`;
              const sidewaysSubhub = kind === 'branch' && nodeMap.get(edge.to)?.hub && from.x !== to.x;
              const side = Math.sign(to.x - from.x);
              const thirdLevel = nodeMap.get(edge.to)?.kind === 'Chủ đề cấp 3';
              const elbow = thirdLevel ? from.x + side * 16 : from.x + side * (from.w / 2 + 30);
              const direction = Math.sign(to.y - from.y);
              const path = sidewaysSubhub
                ? thirdLevel
                  ? `M${elbow},${from.y + direction * (from.h / 2 + 3)} V${to.y} H${to.x - side * (to.w / 2 + 3)}`
                  : `M${from.x + side * (from.w / 2 + 3)},${from.y} H${elbow} V${to.y} H${to.x - side * (to.w / 2 + 3)}`
                : route ? `M${start.x},${start.y} Q${2 * route.x - (start.x + end.x) / 2},${2 * route.y - (start.y + end.y) / 2} ${end.x},${end.y}` : `M${start.x},${start.y} L${end.x},${end.y}`;
              return <g key={`${edge.from}-${edge.to}-${index}`} data-link={kind} data-cluster={kind === 'branch' ? clusterColor(nodeMap.get(edge.from)!) : undefined}>
                <path d={path} className="mindmap-edge" markerEnd={arrow} />
                {kind !== 'branch' && <text className="mindmap-relation" x={middle.x} y={middle.y - (concept ? 13 : 12 + (index % 3) * 12)}>{edge.relation}</text>}
              </g>;
            })}
            {map.nodes.map((node) => {
              const { x, y, w, h } = positions.get(node.id)!;
              const lesson = fullscreen ? lessons.find(({ slug: lessonSlug }) => lessonSlug === `${slug}-${node.lesson}`) : undefined;
              const select = () => { if (lesson) setSelectedLesson(lesson); };
              return <LessonLink key={node.id} href={fullscreen && lesson ? '#library-reader' : href(node.lesson)} aria-label={`Mở bài: ${node.label} — ${node.kind}`} onClick={fullscreen ? (event) => { if (lesson) { event.preventDefault(); select(); } } : undefined} {...linkOptions}>
                <g className={`mindmap-node${node.kind === 'Chủ đề cấp 3' ? ' concept-thirdhub' : node.hub ? node.cluster ? ' concept-subhub' : ' concept-hub' : ''}`} data-cluster={clusterColor(node)} transform={`translate(${x} ${y})`}>
                  <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={concept ? h / 2 : 9} />
                  {!concept && <text className="mindmap-node-kind" x={-67} y={-11}>{node.kind}</text>}
                  <text className="mindmap-node-label" y={concept ? 0 : 11}>{node.label}</text>
                </g>
              </LessonLink>;
            })}
          </g>
        </svg>
      </div>
      <details className="mindmap-relations">
        <summary>Quan hệ dạng văn bản</summary>
        <ul>{[...map.edges, ...branches].map((edge, index) => {
          const from = nodeMap.get(edge.from)!;
          const to = nodeMap.get(edge.to)!;
          const type = edge.kind === 'reaction' ? 'Chuyển hóa: ' : edge.kind === 'trend' ? 'Xu hướng: ' : '';
          return <li key={`${edge.from}-${edge.to}-${index}`}>{type}<LessonLink href={href(from.lesson)} {...linkOptions}>{from.label}</LessonLink> — <span>{edge.relation}</span> → <LessonLink href={href(to.lesson)} {...linkOptions}>{to.label}</LessonLink></li>;
        })}</ul>
      </details>
      {fullscreen && selectedLesson && <div className="mindmap-sheet-backdrop">
        <button type="button" className="mindmap-sheet-dismiss" aria-label="Đóng nội dung" onClick={() => setSelectedLesson(null)} />
        <section className="mindmap-sheet" role="dialog" aria-modal="true" aria-labelledby="mindmap-sheet-title">
          <div className="mindmap-sheet-handle" aria-hidden="true" />
          <div className="mindmap-sheet-header"><div><p className="library-kicker">{name}</p><h2 id="mindmap-sheet-title">{selectedLesson.title}</h2></div><button type="button" aria-label="Đóng nội dung" onClick={() => setSelectedLesson(null)}>×</button></div>
          <div className="mindmap-sheet-body"><LibraryBody html={selectedLesson.body_html.replace(/<p><small><strong>Nguồn:<\/strong>[^<]*<\/small><\/p>\s*$/, '').replace(/(<small>[^<]*?) Nguồn: [^<]*(<\/small>)/g, '$1$2')} glossary={glossary} subject={slug} /></div>
          {libraryHref && <Link className="btn mindmap-sheet-open" href={`${libraryHref}&${new URLSearchParams({ item: `${slug}:doc:${selectedLesson.slug}` })}#library-reader`}>Mở toàn bài</Link>}
        </section>
      </div>}
    </section>
  );
}
