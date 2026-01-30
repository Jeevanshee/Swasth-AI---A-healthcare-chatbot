/** @type {import('tailwindcss').Config} */
export default {
    darkMode: 'class',
    content: [
        "./index.html",
        "./src/**/*.{js,ts,jsx,tsx}",
    ],
    theme: {
        extend: {
            colors: {
                primary: {
                    50: '#e0ffff',
                    100: '#b3ffff',
                    200: '#80ffff',
                    300: '#4dffff',
                    400: '#26ffff',
                    500: '#00ffff', // Neon Cyan
                    600: '#00cccc',
                    700: '#009999',
                    800: '#006666',
                    900: '#003333',
                },
                neon: {
                    blue: '#00f3ff',
                    pink: '#ff00ff',
                    green: '#39ff14',
                    purple: '#9d00ff',
                    yellow: '#f7f700',
                },
                dark: {
                    bg: '#050505',
                    card: '#121212',
                    surface: '#1E1E1E',
                },
                warm: {
                    50: '#fff3e0',
                    500: '#ff9800',
                },
                calm: {
                    50: '#e0f7fa',
                    500: '#00bcd4',
                }
            },
        },
        fontFamily: {
            sans: ['Nunito', 'ui-sans-serif', 'system-ui'],
        },
    },
    plugins: [],
}
