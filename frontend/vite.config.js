import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";
import { oneDoorway } from "./build-checks/one-doorway.js";

export default defineConfig({
  plugins: [oneDoorway(), react()],
  server: {
    host: "127.0.0.1",
    port: 5173,
    strictPort: true,
    proxy: { "/api": { target: "http://127.0.0.1:8000", changeOrigin: false } },
  },
});
