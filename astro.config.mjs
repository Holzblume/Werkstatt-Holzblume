import { defineConfig } from 'astro/config';

// SITE und BASE setzt der GitHub-Workflow automatisch.
// Mit eigener Domain (werkstatt-holzblume.de): BASE leer lassen und public/CNAME anlegen.
export default defineConfig({
  site: process.env.SITE || 'https://example.github.io',
  base: process.env.BASE || '/',
  trailingSlash: 'ignore',
});
