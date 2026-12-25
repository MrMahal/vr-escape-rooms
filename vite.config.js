import { defineConfig } from 'vite';
// Art lives in docs/a and is packed by tools/pack.mjs, so the build only rewrites code.
export default defineConfig({
  base: './', publicDir: false,
  build: {
    outDir: 'docs', emptyOutDir: false, assetsInlineLimit: 0, chunkSizeWarningLimit: 2000, target: 'es2022', modulePreload: false,
    rollupOptions: { output: { entryFileNames: 'js/[name]-[hash].js', chunkFileNames: 'js/[name]-[hash].js', assetFileNames: 'js/[name]-[hash][extname]' } },
  },
});
