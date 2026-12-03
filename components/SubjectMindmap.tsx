'use client';

import Link from 'next/link';
import { useEffect, useRef, useState, type PointerEvent, type WheelEvent } from 'react';
import { mindmaps, type MindmapNode } from '@/lib/mindmaps';

type Point = { x: number; y: number };
type View = { scale: number; x: number; y: number };
const initialView: View = { scale: 1, x: 0, y: 0 };
const bounds = (value: number, min: number, max: number) => Math.min(max, Math.max(min, value));

export default function SubjectMindmap({ slug, name, library = false }: { slug: string; name: string; library?: boolean }) {
  const map = mindmaps[slug];
  const viewport = useRef<HTMLDivElement>(null);
  const pointers = useRef(new Map<number, Point>());
  const gesture = useRef<{ start: Point; view: View; distance?: number; anchor?: Point } | null>(null);
  const [view, setView] = useState(initialView);

  useEffect(() => {
    setView(initialView);
    const move = (event: globalThis.PointerEvent) => {
      if (!pointers.current.has(event.pointerId) || !viewport.current) return;
      const rect = viewport.current.getBoundingClientRect();
      const point = { x: event.clientX - rect.left, y: event.clientY - rect.top };
      pointers.current.set(event.pointerId, point);
      const active = gesture.current;
      if (!active) return;
      if (pointers.current.size === 2 && active.distance && active.anchor) {
        const [a, b] = [...pointers.current.values()];
        const distance = Math.hypot(a.x - b.x, a.y - b.y);
        const focus = { x: (a.x + b.x) / 2, y: (a.y + b.y) / 2 };
        const scale = bounds(active.view.scale * distance / active.distance, .65, 2.5);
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
  }, [slug]);
  if (!map?.nodes.length) return null;

  const nodeMap = new Map(map.nodes.map((node) => [node.id, node]));
  const boundsFor = { width: 860, height: Math.max(520, Math.ceil(map.nodes.length / 4) * 82 + 100) };
  const positions = new Map(map.nodes.map((node, index) => [node.id, {
    x: 24 + (index % 4) * 205,
    y: 36 + Math.floor(index / 4) * 82,
  }]));

  const href = (lesson: string) => library
    ? `/?${new URLSearchParams({ subject: slug, view: 'map', item: `${slug}:doc:${slug}-${lesson}` })}#library-reader`
    : `/docs/${slug}#${slug}-${lesson}`;
  const marker = `mindmap-arrow-${slug}`;
  const zoomAt = (scale: number, point: Point) => setView((current) => {
    const next = bounds(scale, .65, 2.5);
    const ratio = next / current.scale;
    return { scale: next, x: point.x - (point.x - current.x) * ratio, y: point.y - (point.y - current.y) * ratio };
  });
  const local = (event: PointerEvent | WheelEvent) => {
    const rect = viewport.current!.getBoundingClientRect();
    return { x: event.clientX - rect.left, y: event.clientY - rect.top };
  };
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
    <section className={`subject-mindmap${library ? ' subject-mindmap-library' : ''}`} aria-label={`Mindmap môn ${name}`}>
      {!library && <h2>Sơ đồ theo đối tượng</h2>}
      <div className="mindmap-controls">
        <span>Chụm hai ngón để phóng to · Kéo để di chuyển</span>
        <button type="button" aria-label="Thu nhỏ sơ đồ" onClick={() => zoomAt(view.scale / 1.2, { x: (viewport.current?.clientWidth ?? 0) / 2, y: 150 })}>−</button>
        <button type="button" aria-label="Phóng to sơ đồ" onClick={() => zoomAt(view.scale * 1.2, { x: (viewport.current?.clientWidth ?? 0) / 2, y: 150 })}>+</button>
        <button type="button" onClick={() => setView(initialView)}>Đặt lại</button>
      </div>
      <div ref={viewport} className="mindmap-viewport" style={{ aspectRatio: `${boundsFor.width} / ${boundsFor.height}` }} onPointerDown={pointerDown} onWheel={(event) => { if (event.ctrlKey || event.metaKey) { event.preventDefault(); zoomAt(view.scale * Math.exp(-event.deltaY * .002), local(event)); } }}>
        <svg viewBox={`0 0 ${boundsFor.width} ${boundsFor.height}`} role="img" aria-label={`Mindmap môn ${name}. Nút là đối tượng; đường nối có nhãn quan hệ.`}>
          <defs>
            <marker id={marker} viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M1 1L9 5L1 9" className="mindmap-arrowhead" /></marker>
          </defs>
          <g transform={`translate(${view.x} ${view.y}) scale(${view.scale})`}>
            {map.edges.map((edge, index) => {
              const from = positions.get(edge.from)!;
              const to = positions.get(edge.to)!;
              const start = { x: from.x + 77, y: from.y + 28 };
              const end = { x: to.x + 77, y: to.y + 28 };
              const middle = { x: (start.x + end.x) / 2, y: (start.y + end.y) / 2 };
              const offset = 12 + (index % 3) * 12;
              return <g key={`${edge.from}-${edge.to}-${index}`}><path d={`M${start.x},${start.y} L${end.x},${end.y}`} className="mindmap-edge" markerEnd={`url(#${marker})`} /><text className="mindmap-relation" x={middle.x} y={middle.y - offset}>{edge.relation}</text></g>;
            })}
            {map.nodes.map((node) => {
              const point = positions.get(node.id)!;
              return <Link key={node.id} href={href(node.lesson)} aria-label={`Mở bài ${node.lesson}: ${node.label} — ${node.kind}`} prefetch={false}>
                <g className="mindmap-node" transform={`translate(${point.x} ${point.y})`}>
                  <rect width="154" height="56" rx="9" />
                  <text className="mindmap-node-kind" x="10" y="17">{node.kind}</text>
                  <text className="mindmap-node-label" x="77" y="39">{node.label}</text>
                </g>
              </Link>;
            })}
          </g>
        </svg>
      </div>
      <details className="mindmap-relations">
        <summary>Quan hệ dạng văn bản</summary>
        <ul>{map.edges.map((edge, index) => {
          const from = nodeMap.get(edge.from)!;
          const to = nodeMap.get(edge.to)!;
          return <li key={`${edge.from}-${edge.to}-${index}`}><Link href={href(from.lesson)} prefetch={false}>{from.label}</Link> — <span>{edge.relation}</span> → <Link href={href(to.lesson)} prefetch={false}>{to.label}</Link></li>;
        })}</ul>
      </details>
    </section>
  );
}
