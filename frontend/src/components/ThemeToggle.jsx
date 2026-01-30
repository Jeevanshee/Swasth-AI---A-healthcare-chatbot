import React from 'react';
import { useTheme } from '../context/ThemeContext';
import { Sun, Moon } from 'lucide-react';
import { motion } from 'framer-motion';

const ThemeToggle = () => {
    const { theme, toggleTheme } = useTheme();

    return (
        <motion.button
            onClick={toggleTheme}
            whileHover={{ scale: 1.1 }}
            whileTap={{ scale: 0.9 }}
            className="fixed bottom-6 right-6 z-50 p-3 rounded-full bg-white/10 backdrop-blur-md border border-white/20 shadow-lg text-white hover:bg-white/20 transition-all dark:bg-dark-surface dark:border-gray-700 dark:text-yellow-400 text-gray-800 bg-gray-200 border-gray-300"
            title="Toggle Theme"
        >
            {theme === 'dark' ? (
                <Sun size={24} className="text-yellow-400" />
            ) : (
                <Moon size={24} className="text-blue-600" />
            )}
        </motion.button>
    );
};

export default ThemeToggle;
