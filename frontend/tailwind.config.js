/** @type {import('tailwindcss').Config} */
export default {
    content: [
        "./index.html",
        "./src/**/*.{js,ts,jsx,tsx}",
    ],
    theme: {
        extend: {
            colors: {
                "soc-bg": "#0f172a",
                "soc-panel": "#1e293b",
                "soc-accent": "#3b82f6",
                "soc-alert": "#ef4444",
                "soc-success": "#22c55e",
                "soc-text": "#e2e8f0"
            }
        },
    },
    plugins: [],
}
