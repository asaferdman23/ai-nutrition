/** @type {import('tailwindcss').Config} */
module.exports = {
  content: ["./App.{js,jsx,ts,tsx}", "./src/**/*.{js,jsx,ts,tsx}"],
  theme: {
    extend: {
      colors: {
        primary: "#10b981",
        secondary: "#6366f1",
        accent: "#f59e0b",
        success: "#22c55e",
        warning: "#eab308",
        error: "#ef4444",
      },
    },
  },
  plugins: [],
};
