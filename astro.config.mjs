// @ts-check
import { defineConfig } from 'astro/config';
import tailwindcss from '@tailwindcss/vite';
import sitemap from '@astrojs/sitemap';

export default defineConfig({
  site: 'https://litrpgcritic.com',
  // Older articles include site paths relative to the post or wrapped in parentheses.
  markdown: {
    rehypePlugins: [() => function repairLinks(node) {
      if (node.tagName === 'a') {
        const match = node.properties.href?.match(/^(?:\(\/)?((?:blog|lists)\/[\w-]+)\/?\)?$/);
        if (match) node.properties.href = '/' + match[1] + '/';
      }
      node.children?.forEach(repairLinks);
    }]
  },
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
          item.changefreq = 'monthly';
          item.lastmod = buildDate;
        } else if (item.url.includes('/tags/')) {
          item.priority = 0.6;
          item.changefreq = 'weekly';
          item.lastmod = buildDate;
        } else if (item.url.includes('/editorial')) {
          item.priority = 0.5;
          item.changefreq = 'yearly';
          item.lastmod = buildDate;
        } else if (item.url === 'https://litrpgcritic.com/') {
          item.priority = 1.0;
          item.changefreq = 'daily';
          item.lastmod = buildDate;
        } else if (item.url.includes('/lists/')) {
          item.priority = 0.9;
          item.changefreq = 'weekly';
          item.lastmod = buildDate;
        } else if (item.url.includes('/blog/what-is-')) {
          item.priority = 0.95;
          item.changefreq = 'monthly';
          item.lastmod = dateMatch ? new Date(dateMatch[1]).toISOString() : buildDate;
        } else if (item.url.includes('/blog/')) {
          item.priority = 0.8;
          item.changefreq = 'monthly';
          item.lastmod = dateMatch ? new Date(dateMatch[1]).toISOString() : buildDate;
        } else if (item.url.includes('/new-releases')) {
          item.priority = 0.9;
          item.changefreq = 'daily';
          item.lastmod = buildDate;
        } else {
          item.priority = 0.3;
          item.changefreq = 'yearly';
          item.lastmod = buildDate;
        }
        return item;
      }
    })
  ]
});
