import tailwindcss from '@tailwindcss/vite';
import react from '@vitejs/plugin-react';
import path from 'path';
import { readFileSync, mkdirSync, writeFileSync } from 'node:fs';
import { BLOG_POSTS } from './src/data/blog';
import {defineConfig} from 'vite';

export default defineConfig(() => {
  return {
    plugins: [react(), tailwindcss(), {
      name: 'prerender-capacete-blog',
      apply: 'build',
      closeBundle() {
        const article = BLOG_POSTS.find(post => post.slug === 'corte-masculino-capacete-cic');
        if (!article) throw new Error('Missing helmet guide');
        const url = 'https://www.barbeiro.curitiba.br/blog/' + article.slug;
        const html = readFileSync('dist/index.html', 'utf8');
        const safe = (value: string) => value.replace(/[&<>"']/g, char => ({
          '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;',
        }[char] || char));
        const title = safe(article.metaTitle);
        const desc = safe(article.metaDescription);
        const paragraphs = article.content.split(/\n\n+/).map(p => '<p>' + safe(p) + '</p>').join('');
        const body = '<main><p><a href="/blog">Blog do Gustavinho do Corte</a></p><h1>' + safe(article.title) + '</h1><p><time datetime="' + article.publishedISO + '">' + safe(article.date) + '</time></p><article>' + paragraphs + '</article><p><a href="/servicos">Serviços</a> · <a href="/agendar">Agendar horário</a></p></main>';
        if (!html.includes('<div id="root"></div>')) throw new Error('Unexpected blog shell');
        const result = html
          .replace(/<title>[^<]*<\/title>/, '<title>' + title + '</title>')
          .replace(/(<link rel="canonical" href=")[^"]+/, '$1' + url)
          .replace(/(<meta property="og:url" content=")[^"]+/, '$1' + url)
          .replace(/(<meta property="og:type" content=")[^"]+/, '$1article')
          .replace(/(<meta (?:property|name)="(?:og:title|twitter:title)" content=")[^"]+/, '$1' + title)
          .replace(/(<meta (?:property|name)="(?:description|og:description|twitter:description)" content=")[^"]+/g, '$1' + desc)
          .replace('<div id="root"></div>', '<div id="root">' + body + '</div>');
        mkdirSync('dist/assets', { recursive: true });
        writeFileSync('dist/assets/artigo-corte-masculino-capacete-cic.html', result);
      },
    }],
    resolve: {
      alias: {
        '@': path.resolve(__dirname, '.'),
      },
    },
    server: {
      // HMR is disabled in AI Studio via DISABLE_HMR env var.
      // Do not modifyâfile watching is disabled to prevent flickering during agent edits.
      hmr: process.env.DISABLE_HMR !== 'true',
      // Disable file watching when DISABLE_HMR is true to save CPU during agent edits.
      watch: process.env.DISABLE_HMR === 'true' ? null : {},
    },
  };
});
