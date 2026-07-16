import { defineConfig, loadEnv } from 'vite'
import vue from '@vitejs/plugin-vue'

export default defineConfig(({ mode }) => {
  const env = loadEnv(mode, process.cwd(), '')

  return {
    plugins: [vue()],
    server: {
      port: 3000,
      host: '0.0.0.0',
      proxy: {
        '^/(register|token|api)': {
          target: env.API_TARGET || 'http://localhost:8000',
          changeOrigin: true,
        }
      }
    }
  }
})