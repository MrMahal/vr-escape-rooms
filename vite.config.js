import { defineConfig } from 'vite';
// Art lives in docs/a and is packed by tools/pack.mjs, so the build only rewrites code.
export default defineConfig({
  base: './', publicDir: false,
  define: { __BUILD__: JSON.stringify(Math.floor(Date.now() / 60000)) }, // two people must be on the same build, so each carries its number
  build: {
    outDir: 'docs', emptyOutDir: false, assetsInlineLimit: 0, chunkSizeWarningLimit: 2000, target: 'es2022', modulePreload: false,
    rollupOptions: { output: { entryFileNames: 'js/[name]-[hash].js', chunkFileNames: 'js/[name]-[hash].js', assetFileNames: 'js/[name]-[hash][extname]' } },
  },
});
