'use client';

import Link from 'next/link';
import { useEffect, useRef, useState, type PointerEvent, type WheelEvent } from 'react';
import { mindmaps } from '@/lib/mindmaps';

type Point = { x: number; y: number };
type View = { scale: number; x: number; y: number };
const initialView: View = { scale: 1, x: 0, y: 0 };
const bounds = (value: number, min: number, max: number) => Math.min(max, Math.max(min, value));
const mapPoint = (viewport: HTMLDivElement, x: number, y: number) =>
  new DOMPoint(x, y).matrixTransform(viewport.querySelector('svg')!.getScreenCTM()!.inverse());

export default function SubjectMindmap({ slug, name, libraryHref }: { slug: string; name: string; libraryHref?: string }) {
  const map = mindmaps[slug];
  const maxScale = map?.canvas ? 4 : 2.5;
  const viewport = useRef<HTMLDivElement>(null);
  const pointers = useRef(new Map<number, Point>());
  const gesture = useRef<{ start: Point; view: View; distance?: number; anchor?: Point } | null>(null);
  const [view, setView] = useState(initialView);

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
  if (!map?.nodes.length) return null;

  const nodeMap = new Map(map.nodes.map((node) => [node.id, node]));
  const concept = Boolean(map.canvas);
  const boundsFor = map.canvas ?? { width: 860, height: Math.max(520, Math.ceil(map.nodes.length / 4) * 82 + 100) };
  const positions = new Map(map.nodes.map((node, index) => [node.id, {
    x: node.position?.[0] ?? 101 + (index % 4) * 205,
    y: node.position?.[1] ?? 64 + Math.floor(index / 4) * 82,
    w: node.hub ? 190 : concept ? Math.max(174, node.label.length * 11 + 22) : 154,
    h: node.hub ? 58 : concept ? 42 : 56,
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
    <section className={`subject-mindmap${concept ? ' concept-map' : ''}`} aria-label={`${mapLabel} môn ${name}`}>
      {!libraryHref && <h2>{concept ? mapLabel : 'Sơ đồ theo đối tượng'}</h2>}
      {concept && <ul className="concept-legend" aria-label="Chú giải đường nối"><li><i className="legend-branch" aria-hidden="true" />Nhánh trong cụm</li><li><i className="legend-trend" aria-hidden="true" />Xu hướng tuần hoàn</li><li><i className="legend-reaction" aria-hidden="true" />Chuyển hóa</li><li><i className="legend-relation" aria-hidden="true" />Quan hệ khái niệm</li></ul>}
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
              return <g key={node.id} className="concept-halo" data-cluster={node.id} aria-hidden="true">
                <ellipse className="concept-halo-fill" cx={x} cy={y} rx="185" ry="142" />
                <ellipse className="concept-halo-orbit" cx={x} cy={y} rx="172" ry="128" />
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
              const path = route ? `M${start.x},${start.y} Q${2 * route.x - (start.x + end.x) / 2},${2 * route.y - (start.y + end.y) / 2} ${end.x},${end.y}` : `M${start.x},${start.y} L${end.x},${end.y}`;
              return <g key={`${edge.from}-${edge.to}-${index}`} data-link={kind} data-cluster={kind === 'branch' ? edge.from : undefined}>
                <path d={path} className="mindmap-edge" markerEnd={arrow} />
                {kind !== 'branch' && <text className="mindmap-relation" x={middle.x} y={middle.y - (concept ? 13 : 12 + (index % 3) * 12)}>{edge.relation}</text>}
              </g>;
            })}
            {map.nodes.map((node) => {
              const { x, y, w, h } = positions.get(node.id)!;
              return <LessonLink key={node.id} href={href(node.lesson)} aria-label={`Mở bài: ${node.label} — ${node.kind}`} {...linkOptions}>
                <g className={`mindmap-node${node.hub ? ' concept-hub' : ''}`} data-cluster={node.hub ? node.id : node.cluster} transform={`translate(${x} ${y})`}>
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
    </section>
  );
}
