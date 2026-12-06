import type { Metadata } from 'next';
import Script from 'next/script';
import './globals.css';

export const metadata: Metadata = {
  title: {
    default: 'Cổng Y Dược — Tài liệu & Bài tập',
    template: '%s · Cổng Y Dược',
  },
  description:
    'Cổng quản lý và tra cứu giáo trình, chuyên đề, từ khóa và lời giải bài tập các môn Lý - Dược, Modul Y - Dược và Hóa Vô cơ - Dược.',
};

const mathjaxConfig = `
window.MathJax = {
  startup: { typeset: false },
  tex: { inlineMath: [['$', '$'], ['\\\\(', '\\\\)']], displayMath: [['$$', '$$'], ['\\\\[', '\\\\]']] },
  chtml: { displayAlign: 'left', displayIndent: '0' },
  svg: { fontCache: 'global', displayAlign: 'left', displayIndent: '0' },
  options: { skipHtmlTags: ['script', 'noscript', 'style', 'textarea', 'pre', 'code'] }
};
`;

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="vi">
      <head>
        <script dangerouslySetInnerHTML={{ __html: mathjaxConfig }} />
      </head>
      <body>
        <div className="container">{children}</div>
        <Script
          id="MathJax-script"
          async
          src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js"
          strategy="afterInteractive"
        />
      </body>
    </html>
  );
}
