'use client';

import Link from 'next/link';
import { useEffect, useRef, useState, type PointerEvent, type MouseEvent } from 'react';
import { mindmaps, mindmapNodeSize, type Mindmap } from '@/lib/mindmaps';
import { mindmapNodeKnowledge } from '@/lib/mindmap-node-knowledge';
import { mindmapEdgeKnowledge } from '@/lib/mindmap-edge-knowledge';

type Point = { x: number; y: number };
type View = { scale: number; x: number; y: number };
type Selection = { title: string; knowledge: string; source: string };
const initialView: View = { scale: 1, x: 0, y: 0 };
const clamp = (value: number, min: number, max: number) => Math.min(max, Math.max(min, value));

type MindmapProps = { slug: string; name: string; libraryHref?: string };

export default function SubjectMindmap(props: MindmapProps) {
  const map = mindmaps[props.slug];
  return map?.nodes.length ? <MindmapChart key={props.slug} {...props} map={map} /> : null;
}

function MindmapChart({ slug, name, libraryHref, map }: MindmapProps & { map: Mindmap }) {
  const maxScale = map.nodes.some(({ kind }) => kind === 'Chủ đề cấp 3') ? 10 : map.nodes.some(({ hub, cluster }) => hub && cluster) ? 7 : map.canvas ? 4 : 2.5;
  const viewport = useRef<HTMLDivElement>(null);
  const svg = useRef<SVGSVGElement>(null);
  const transform = useRef<SVGGElement>(null);
  const zoomOutput = useRef<HTMLOutputElement>(null);
  const pointers = useRef(new Map<number, Point>());
  const viewRef = useRef(initialView);
  const gesture = useRef<{ start: Point; view: View; distance?: number; anchor?: Point; moved: boolean } | null>(null);
  const frame = useRef<number | null>(null);
  const suppressClick = useRef(false);
  const restoreFocus = useRef<HTMLElement | SVGElement | null>(null);
  const fullscreenButton = useRef<HTMLButtonElement>(null);
  const closeButton = useRef<HTMLButtonElement>(null);
  const sourceLink = useRef<HTMLAnchorElement>(null);
  const [fullscreen, setFullscreen] = useState(false);
  const [selection, setSelection] = useState<Selection | null>(null);

  const boundsFor = map.canvas ?? { width: 860, height: Math.max(520, Math.ceil(map.nodes.length / 4) * 82 + 100) };
  const nodeMap = new Map(map.nodes.map((node) => [node.id, node]));
  const concept = Boolean(map.canvas);
  const nodeKnowledge = mindmapNodeKnowledge[slug] ?? {};
  const positions = new Map(map.nodes.map((node, index) => [node.id, {
    x: node.position?.[0] ?? 101 + (index % 4) * 205,
    y: node.position?.[1] ?? 64 + Math.floor(index / 4) * 82,
    ...mindmapNodeSize(node, concept),
  }]));
  const clusterColor = (node: (typeof map.nodes)[number]) => {
    while (node.cluster) node = nodeMap.get(node.cluster)!;
    return node.hub ? node.id : undefined;
  };
  const mapPoint = (event: { clientX: number; clientY: number }, matrix = svg.current?.getScreenCTM()): Point | null => {
    if (!matrix) return null;
    const point = new DOMPoint(event.clientX, event.clientY).matrixTransform(matrix.inverse());
    return Number.isFinite(point.x) && Number.isFinite(point.y) ? point : null;
  };
  const applyView = (next: View) => {
    viewRef.current = next;
    if (frame.current === null) {
      frame.current = requestAnimationFrame(() => {
        const current = viewRef.current;
        transform.current?.setAttribute('transform', `translate(${current.x} ${current.y}) scale(${current.scale})`);
         const zoomText = `${Math.round(current.scale * 100)}%`;
         if (zoomOutput.current && zoomOutput.current.value !== zoomText) zoomOutput.current.value = zoomText;
        frame.current = null;
      });
    }
  };
  const sourceHref = (lesson: string) => libraryHref
    ? `${libraryHref}&${new URLSearchParams({ item: `${slug}:doc:${slug}-${lesson}` })}#library-reader`
    : `#${slug}-${lesson}`;
  const openNode = (node: (typeof map.nodes)[number], trigger: Element, title = node.label, knowledge = nodeKnowledge[node.id]) => {
    if (!knowledge) return;
    restoreFocus.current = trigger instanceof HTMLElement || trigger instanceof SVGElement ? trigger : null;
    setSelection({ title, knowledge, source: sourceHref(node.lesson) });
  };
  const closeSelection = () => {
    setSelection(null);
    restoreFocus.current?.focus({ preventScroll: true });
  };
  const exitFullscreen = (focusMap: boolean) => {
    setFullscreen(false);
    setSelection(null);
    if (focusMap) fullscreenButton.current?.focus({ preventScroll: true });
  };
  const zoomAt = (scale: number, point: Point) => {
    const current = viewRef.current;
    const next = clamp(scale, .65, maxScale);
    const ratio = next / current.scale;
    const nextView = { scale: next, x: point.x - (point.x - current.x) * ratio, y: point.y - (point.y - current.y) * ratio };
    applyView(nextView);
  };
  const center = { x: boundsFor.width / 2, y: boundsFor.height / 2 };
  const branches = map.nodes.filter((node) => node.cluster).map((node) => ({
    from: node.cluster!, to: node.id, kind: 'branch' as const, relation: 'gồm', route: undefined,
  }));
  const marker = `mindmap-arrow-${slug}`;
  const LessonLink = libraryHref ? Link : 'a';
  const linkOptions = libraryHref ? { prefetch: false as const } : {};
  const borderPoint = (from: { x: number; y: number; w: number; h: number }, toward: Point) => {
    if (!concept) return from;
    const dx = toward.x - from.x;
    const dy = toward.y - from.y;
    const ratio = 1 / Math.max(Math.abs(dx) / (from.w / 2 + 3), Math.abs(dy) / (from.h / 2 + 3));
    return { x: from.x + dx * ratio, y: from.y + dy * ratio };
  };
  const pointerDown = (event: PointerEvent<HTMLDivElement>) => {
    if (event.button !== 0) return;
    if (!pointers.current.size) suppressClick.current = false;
    const matrix = svg.current?.getScreenCTM();
    const point = mapPoint(event, matrix);
    if (!point) return;
    pointers.current.set(event.pointerId, point);
    const active = gesture.current;
    if (pointers.current.size === 2) {
      const [a, b] = [...pointers.current.values()];
      const anchor = { x: (a.x + b.x) / 2, y: (a.y + b.y) / 2 };
      gesture.current = { start: anchor, view: viewRef.current, distance: Math.hypot(a.x - b.x, a.y - b.y), anchor, moved: true };
    } else if (!active || pointers.current.size === 1) {
      gesture.current = { start: point, view: viewRef.current, moved: false };
    }
  };
  const pointerMove = (event: globalThis.PointerEvent) => {
    if (!pointers.current.has(event.pointerId) || !viewport.current) return;
    const matrix = svg.current?.getScreenCTM();
    const point = mapPoint(event, matrix);
    if (!point) return;
    pointers.current.set(event.pointerId, point);
    const active = gesture.current;
    if (!active) return;
    if (pointers.current.size === 2 && active.distance && active.anchor) {
      active.moved = true;
      const [a, b] = [...pointers.current.values()];
      const distance = Math.hypot(a.x - b.x, a.y - b.y);
      const focus = { x: (a.x + b.x) / 2, y: (a.y + b.y) / 2 };
      const scale = clamp(active.view.scale * distance / active.distance, .65, maxScale);
      const ratio = scale / active.view.scale;
      applyView({ scale, x: focus.x - (active.anchor.x - active.view.x) * ratio, y: focus.y - (active.anchor.y - active.view.y) * ratio });
    } else if (pointers.current.size === 1 && !active.distance) {
      const screenScale = matrix?.a ?? 1;
      if (Math.hypot(point.x - active.start.x, point.y - active.start.y) * screenScale > 5) active.moved = true;
      if (active.moved) applyView({ ...active.view, x: active.view.x + point.x - active.start.x, y: active.view.y + point.y - active.start.y });
    }
  };
  const pointerUp = (event: globalThis.PointerEvent) => {
    if (!pointers.current.has(event.pointerId)) return;
    if (gesture.current?.moved) suppressClick.current = true;
    pointers.current.delete(event.pointerId);
    const remaining = pointers.current.values().next().value;
    gesture.current = remaining ? { start: remaining, view: viewRef.current, moved: suppressClick.current } : null;
  };
  const cancelDragClick = (event: MouseEvent<HTMLDivElement>) => {
    if (!suppressClick.current || event.detail === 0) return;
    event.preventDefault();
    event.stopPropagation();
  };

  useEffect(() => {
    const cleanup = () => { pointers.current.clear(); gesture.current = null; };
    window.addEventListener('pointermove', pointerMove);
    window.addEventListener('pointerup', pointerUp);
    window.addEventListener('pointercancel', pointerUp);
    return () => {
      window.removeEventListener('pointermove', pointerMove);
      window.removeEventListener('pointerup', pointerUp);
      window.removeEventListener('pointercancel', pointerUp);
      cleanup();
      if (frame.current !== null) cancelAnimationFrame(frame.current);
      frame.current = null;
    };
  }, [slug, maxScale]);
  useEffect(() => {
    const element = viewport.current;
    if (!element) return;
    const wheel = (event: globalThis.WheelEvent) => {
      if (!event.ctrlKey && !event.metaKey) return;
      event.preventDefault();
      const point = mapPoint(event);
      if (point) zoomAt(viewRef.current.scale * Math.exp(-event.deltaY * .002), point);
    };
    element.addEventListener('wheel', wheel, { passive: false });
    return () => element.removeEventListener('wheel', wheel);
  }, [maxScale]);
  useEffect(() => {
    if (!fullscreen) return;
    const previous = document.body.style.overflow;
    document.body.style.overflow = 'hidden';
    return () => { document.body.style.overflow = previous; };
  }, [fullscreen]);
  useEffect(() => {
    if (!fullscreen) return;
    if (selection) closeButton.current?.focus({ preventScroll: true });
    const keydown = (event: globalThis.KeyboardEvent) => {
      if (event.key === 'Escape') {
        event.preventDefault();
        if (selection) closeSelection();
        else exitFullscreen(true);
      }
      if (selection && event.key === 'Tab') {
        event.preventDefault();
        (document.activeElement === closeButton.current ? sourceLink.current : closeButton.current)?.focus();
      }
    };
    window.addEventListener('keydown', keydown);
    return () => window.removeEventListener('keydown', keydown);
  }, [fullscreen, selection]);

  return (
    <section className={`subject-mindmap${concept ? ' concept-map' : ''}${fullscreen ? ' mindmap-fullscreen' : ''}`} aria-label={`${concept ? 'Bản đồ khái niệm' : 'Mindmap'} môn ${name}`}>
      {!libraryHref && <h2>{concept ? 'Bản đồ khái niệm' : 'Sơ đồ theo đối tượng'}</h2>}
      {concept && <div className="mindmap-fullscreen-controls">
        <button ref={fullscreenButton} type="button" aria-label={fullscreen ? 'Thoát toàn màn hình' : 'Mở chế độ toàn màn hình'} onClick={() => fullscreen ? exitFullscreen(true) : setFullscreen(true)}>
          {fullscreen ? <>Thoát toàn màn hình <span aria-hidden="true">×</span></> : 'Toàn màn hình'}
        </button>
      </div>}
      {concept && <ul className="concept-legend" aria-label="Chú giải đường nối"><li><i className="legend-branch" aria-hidden="true" />Nhánh trong cụm</li>{map.edges.some(({ kind }) => kind === 'trend') && <li><i className="legend-trend" aria-hidden="true" />Xu hướng tuần hoàn</li>}{map.edges.some(({ kind }) => kind === 'reaction') && <li><i className="legend-reaction" aria-hidden="true" />Chuyển hóa</li>}<li><i className="legend-relation" aria-hidden="true" />Quan hệ có hướng</li></ul>}
      <div className="mindmap-controls">
        <span>Kéo để di chuyển · Chụm hai ngón để thu phóng</span>
        <button type="button" aria-label="Thu nhỏ sơ đồ" onClick={() => zoomAt(viewRef.current.scale / 1.2, center)}>−</button>
        {concept && <output ref={zoomOutput} className="concept-zoom" aria-label="Mức thu phóng">100%</output>}
        <button type="button" aria-label="Phóng to sơ đồ" onClick={() => zoomAt(viewRef.current.scale * 1.2, center)}>+</button>
        <button type="button" onClick={() => applyView(initialView)}>Đặt lại</button>
      </div>
      <div ref={viewport} className="mindmap-viewport" style={{ aspectRatio: `${boundsFor.width} / ${boundsFor.height}` }} onPointerDown={pointerDown} onClickCapture={cancelDragClick} onDragStart={(event) => event.preventDefault()}>
        <svg ref={svg} viewBox={`0 0 ${boundsFor.width} ${boundsFor.height}`} role={concept ? 'group' : 'img'} aria-label={`${concept ? 'Bản đồ khái niệm' : 'Mindmap'} môn ${name}`}>
          <defs>
            <marker id={marker} viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M1 1L9 5L1 9Z" className="mindmap-arrowhead" /></marker>
            {concept && <>
              <marker id={`${marker}-trend`} viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="var(--concept-trend)" strokeWidth="1.6" /></marker>
              <marker id={`${marker}-reaction`} viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9Z" fill="var(--concept-reaction)" /></marker>
            </>}
          </defs>
          <g ref={transform} transform="translate(0 0) scale(1)">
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
              const source = nodeMap.get(edge.from)!;
              const target = nodeMap.get(edge.to)!;
              const from = positions.get(edge.from)!;
              const to = positions.get(edge.to)!;
              const route = edge.route && { x: edge.route[0], y: edge.route[1] };
              const start = borderPoint(from, route ?? to);
              const end = borderPoint(to, route ?? from);
              const middle = route ?? { x: (start.x + end.x) / 2, y: (start.y + end.y) / 2 };
              const kind = edge.kind ?? 'relation';
              const branch = kind === 'branch';
              const arrow = branch ? undefined : `url(#${marker}${kind === 'reaction' || kind === 'trend' ? `-${kind}` : ''})`;
              const sideways = branch && target.hub && from.x !== to.x;
              const side = Math.sign(to.x - from.x);
              const thirdLevel = target.kind === 'Chủ đề cấp 3';
              const elbow = thirdLevel ? from.x + side * 16 : from.x + side * (from.w / 2 + 30);
              const direction = Math.sign(to.y - from.y);
              const path = sideways
                ? thirdLevel
                  ? `M${elbow},${from.y + direction * (from.h / 2 + 3)} V${to.y} H${to.x - side * (to.w / 2 + 3)}`
                  : `M${from.x + side * (from.w / 2 + 3)},${from.y} H${elbow} V${to.y} H${to.x - side * (to.w / 2 + 3)}`
                : route ? `M${start.x},${start.y} Q${2 * route.x - (start.x + end.x) / 2},${2 * route.y - (start.y + end.y) / 2} ${end.x},${end.y}` : `M${start.x},${start.y} L${end.x},${end.y}`;
              const title = `${source.label} → ${target.label}`;
              const knowledge = branch ? nodeKnowledge[target.id] : mindmapEdgeKnowledge[slug]?.[`${edge.from}:${edge.to}`];
              const activate = (trigger: Element) => { if (knowledge) openNode(target, trigger, title, knowledge); };
              return <g key={`${edge.from}-${edge.to}-${index}`} data-link={kind} data-cluster={branch ? clusterColor(source) : undefined}
                role={fullscreen ? 'button' : undefined} tabIndex={fullscreen ? 0 : undefined}
                aria-label={fullscreen ? `Mở kiến thức: ${title}` : undefined}
                onClick={fullscreen ? (event) => activate(event.currentTarget) : undefined}
                onKeyDown={fullscreen ? (event) => {
                  if (event.key === 'Enter' || event.key === ' ') {
                    event.preventDefault();
                    activate(event.currentTarget);
                  }
                } : undefined}>
                <path d={path} className="mindmap-edge" markerEnd={arrow} />
                {fullscreen && <path d={path} className="mindmap-edge-hit" />}
                {!branch && <text className="mindmap-relation" x={middle.x} y={middle.y - (concept ? 13 : 12 + (index % 3) * 12)}>{edge.relation}</text>}
              </g>;
            })}
            {map.nodes.map((node) => {
              const { x, y, w, h } = positions.get(node.id)!;
              return <LessonLink key={node.id} href={sourceHref(node.lesson)} aria-label={`Mở bài: ${node.label} — ${node.kind}`} {...linkOptions}
                onClick={fullscreen ? (event) => {
                  if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
                  event.preventDefault();
                  openNode(node, event.currentTarget);
                } : undefined}>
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
      {!fullscreen && <details className="mindmap-relations">
        <summary>Quan hệ dạng văn bản</summary>
        <ul>{[...map.edges, ...branches].map((edge, index) => {
          const from = nodeMap.get(edge.from)!;
          const to = nodeMap.get(edge.to)!;
          const type = edge.kind === 'reaction' ? 'Chuyển hóa: ' : edge.kind === 'trend' ? 'Xu hướng: ' : '';
          return <li key={`${edge.from}-${edge.to}-${index}`}>{type}<LessonLink href={sourceHref(from.lesson)} {...linkOptions}>{from.label}</LessonLink> — <span>{edge.relation}</span> → <LessonLink href={sourceHref(to.lesson)} {...linkOptions}>{to.label}</LessonLink></li>;
        })}</ul>
      </details>}
      {fullscreen && selection && <div className="mindmap-sheet-backdrop">
        <button type="button" tabIndex={-1} className="mindmap-sheet-dismiss" aria-label="Đóng nội dung" onClick={closeSelection} />
        <section className="mindmap-sheet" role="dialog" aria-modal="true" aria-labelledby="mindmap-sheet-title">
          <div className="mindmap-sheet-handle" aria-hidden="true" />
          <div className="mindmap-sheet-header">
            <div><p className="library-kicker">{name}</p><h2 id="mindmap-sheet-title">{selection.title}</h2></div>
            <button ref={closeButton} type="button" aria-label="Đóng nội dung" onClick={closeSelection}>×</button>
          </div>
          <div className="mindmap-sheet-body"><p>{selection.knowledge}</p></div>
          <LessonLink ref={sourceLink} className="btn mindmap-sheet-open" href={selection.source} {...linkOptions} onClick={() => exitFullscreen(false)}>Mở tài liệu nguồn</LessonLink>
        </section>
      </div>}
    </section>
  );
}
