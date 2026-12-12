// @ts-check
import { defineConfig } from 'astro/config';
import tailwindcss from '@tailwindcss/vite';
import sitemap, { ChangeFreqEnum } from '@astrojs/sitemap';

// Older articles include site paths relative to the post or wrapped in parentheses.
/** @param {import('hast').Nodes} node */
function repairLinks(node) {
  if (node.type === 'element' && node.tagName === 'a' && typeof node.properties.href === 'string') {
    const match = node.properties.href.match(/^(?:\(\/)?((?:blog|lists)\/[\w-]+)\/?\)?$/);
    if (match) node.properties.href = '/' + match[1] + '/';
  }
  if ('children' in node) node.children.forEach(repairLinks);
}

export default defineConfig({
  site: 'https://litrpgcritic.com',
  markdown: { rehypePlugins: [() => repairLinks] },
  trailingSlash: 'always',
  vite: {
    plugins: [tailwindcss()]
  },
  integrations: [
    sitemap({
      // /search/ is a noindex utility page; keep it out of the sitemap too.
      filter: (page) => !page.includes('/search/'),
      serialize(item) {
        const buildDate = new Date().toISOString();
        // Try to extract date from blog URL pattern (e.g. /blog/2025-01-15-some-title/)
        const dateMatch = item.url.match(/\/blog\/(\d{4}-\d{2}-\d{2})-/);

        if (item.url.includes('/for-professionals')) {
          // Evergreen hub: the durable ranking target for professional queries.
          item.priority = 0.95;
          item.changefreq = ChangeFreqEnum.MONTHLY;
          item.lastmod = buildDate;
        } else if (item.url.includes('/tags/')) {
          item.priority = 0.6;
          item.changefreq = ChangeFreqEnum.WEEKLY;
          item.lastmod = buildDate;
        } else if (item.url.includes('/editorial')) {
          item.priority = 0.5;
          item.changefreq = ChangeFreqEnum.YEARLY;
          item.lastmod = buildDate;
        } else if (item.url === 'https://litrpgcritic.com/') {
          item.priority = 1.0;
          item.changefreq = ChangeFreqEnum.DAILY;
          item.lastmod = buildDate;
        } else if (item.url.includes('/lists/')) {
          item.priority = 0.9;
          item.changefreq = ChangeFreqEnum.WEEKLY;
          item.lastmod = buildDate;
        } else if (item.url.includes('/blog/what-is-')) {
          item.priority = 0.95;
          item.changefreq = ChangeFreqEnum.MONTHLY;
          item.lastmod = dateMatch ? new Date(dateMatch[1]).toISOString() : buildDate;
        } else if (item.url.includes('/blog/')) {
          item.priority = 0.8;
          item.changefreq = ChangeFreqEnum.MONTHLY;
          item.lastmod = dateMatch ? new Date(dateMatch[1]).toISOString() : buildDate;
        } else if (item.url.includes('/new-releases')) {
          item.priority = 0.9;
          item.changefreq = ChangeFreqEnum.DAILY;
          item.lastmod = buildDate;
        } else {
          item.priority = 0.3;
          item.changefreq = ChangeFreqEnum.YEARLY;
          item.lastmod = buildDate;
        }
        return item;
      }
    })
  ]
});
