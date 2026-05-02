import { defineConfig } from 'vite';

export default defineConfig({
  server: {
    proxy: {
      '/projects': {
        target: 'http://localhost:5000', // Assuming backend runs on 5000
        changeOrigin: true,
      },
    },
  },
});
