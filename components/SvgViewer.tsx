'use client';

import { useCallback, useEffect, useRef, useState } from 'react';

type Props = { src: string; markup: string; title: string };

const ZOOM_MIN = 40;
const ZOOM_MAX = 240;

export default function SvgViewer({ src, markup, title }: Props) {
  const [zoom, setZoom] = useState(100);
  const [dark, setDark] = useState(false);
  const [grid, setGrid] = useState(true);
  const [fit, setFit] = useState(true);
  const [copied, setCopied] = useState(false);
  const stageRef = useRef<HTMLDivElement>(null);
  const copyTimer = useRef<ReturnType<typeof setTimeout> | null>(null);

  const reset = useCallback(() => {
    setZoom(100);
    setDark(false);
    setGrid(true);
    setFit(true);
  }, []);

  useEffect(() => () => { if (copyTimer.current) clearTimeout(copyTimer.current); }, []);

  const copy = async () => {
    try {
      await navigator.clipboard.writeText(markup);
    } catch {
      const area = document.createElement('textarea');
      area.value = markup;
      document.body.appendChild(area);
      area.select();
      document.execCommand('copy');
      area.remove();
    }
    setCopied(true);
    if (copyTimer.current) clearTimeout(copyTimer.current);
    copyTimer.current = setTimeout(() => setCopied(false), 1800);
  };

  const step = (delta: number) => setZoom(z => Math.min(ZOOM_MAX, Math.max(ZOOM_MIN, z + delta)));
  const width = 720 * zoom / 100;
  const fileName = src.split('/').pop() ?? 'hinh.svg';

  return (
    <div className={`svg-viewer${dark ? ' is-dark' : ''}`}>
      <div className="svg-toolbar" role="toolbar" aria-label="Điều khiển xem hình">
        <div className="svg-tool-group">
          <button type="button" className="svg-step" onClick={() => step(-10)} aria-label="Thu nhỏ 10%">−</button>
          <input
            className="svg-zoom"
            type="range"
            min={ZOOM_MIN}
            max={ZOOM_MAX}
            step={5}
            value={zoom}
            onChange={e => setZoom(Number(e.target.value))}
            aria-label="Độ phóng đại"
          />
          <button type="button" className="svg-step" onClick={() => step(10)} aria-label="Phóng to 10%">+</button>
          <output className="svg-zoom-out" aria-live="polite">{zoom}%</output>
        </div>
        <div className="svg-tool-group" role="group" aria-label="Nền xem">
          <button type="button" className={`svg-toggle${!dark ? ' is-on' : ''}`} onClick={() => setDark(false)} aria-pressed={!dark}>Sáng</button>
          <button type="button" className={`svg-toggle${dark ? ' is-on' : ''}`} onClick={() => setDark(true)} aria-pressed={dark}>Tối</button>
        </div>
        <button type="button" className={`svg-toggle${grid ? ' is-on' : ''}`} onClick={() => setGrid(g => !g)} aria-pressed={grid}>Lưới</button>
        <button type="button" className={`svg-toggle${fit ? ' is-on' : ''}`} onClick={() => setFit(f => !f)} aria-pressed={fit}>Vừa khổ</button>
        <button type="button" className="svg-toggle" onClick={reset}>Đặt lại</button>
        <div className="svg-tool-actions">
          <button type="button" className={`svg-action${copied ? ' is-done' : ''}`} onClick={copy}>
            {copied ? '✓ Đã sao chép mã' : 'Sao chép SVG'}
          </button>
          <a className="svg-action" href={src} download={fileName}>Tải SVG</a>
          <a className="svg-action is-ghost" href={src} target="_blank" rel="noopener">Mở file gốc</a>
        </div>
      </div>
      <div className={`svg-stage${grid ? ' has-grid' : ''}`} ref={stageRef}>
        <div
          className="svg-frame"
          style={fit ? { width: `min(100%, ${width}px)` } : { width: `${width}px` }}
          dangerouslySetInnerHTML={{ __html: markup }}
        />
      </div>
      <p className="svg-caption">{title} · <code>{fileName}</code> · kéo thanh trượt để phóng to, đổi nền để soi chi tiết.</p>
    </div>
  );
}