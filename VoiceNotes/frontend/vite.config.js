import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
  server: {
    port: 3073,
    host: true,
    proxy: {
      '/api': {
        target: 'http://localhost:8044',
        changeOrigin: true,
      }
    }
  }
})
