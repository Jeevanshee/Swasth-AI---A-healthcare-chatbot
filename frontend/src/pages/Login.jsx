import React, { useState } from 'react';
import { motion } from 'framer-motion';
import { useNavigate, Link } from 'react-router-dom';
import { Lock, Mail, ArrowRight, Heart } from 'lucide-react';

const BackgroundEffects = () => (
    <div className="fixed inset-0 overflow-hidden pointer-events-none">
        <motion.div
            animate={{
                scale: [1, 1.2, 1],
                opacity: [0.3, 0.5, 0.3],
            }}
            transition={{ duration: 8, repeat: Infinity, ease: "easeInOut" }}
            className="absolute top-0 right-0 w-96 h-96 bg-neon-blue rounded-full mix-blend-screen filter blur-[100px] opacity-30"
        />
        <motion.div
            animate={{
                scale: [1, 1.3, 1],
                opacity: [0.2, 0.4, 0.2],
            }}
            transition={{ duration: 10, repeat: Infinity, ease: "easeInOut", delay: 1 }}
            className="absolute -bottom-20 -left-20 w-96 h-96 bg-neon-pink rounded-full mix-blend-screen filter blur-[100px] opacity-30"
        />
        <motion.div
            animate={{
                x: [0, 100, 0],
                y: [0, -50, 0],
            }}
            transition={{ duration: 20, repeat: Infinity, ease: "linear" }}
            className="absolute top-1/2 left-1/2 w-64 h-64 bg-purple-500 rounded-full mix-blend-screen filter blur-[120px] opacity-20"
        />
    </div>
);

const Login = () => {
    const navigate = useNavigate();
    const [loading, setLoading] = useState(false);

    const handleLogin = (e) => {
        e.preventDefault();
        setLoading(true);
        // Mock login delay
        setTimeout(() => {
            const email = e.target[0].value;
            localStorage.setItem('user_email', email);
            setLoading(false);
            navigate('/chat');
        }, 1000);
    };

    return (
        <div className="min-h-screen bg-dark-bg text-white overflow-hidden relative selection:bg-neon-pink/30 flex flex-col">
            {/* Background Grid/Glow */}
            <div className="absolute inset-0 bg-[linear-gradient(to_right,#4f4f4f2e_1px,transparent_1px),linear-gradient(to_bottom,#4f4f4f2e_1px,transparent_1px)] bg-[size:14px_24px] [mask-image:radial-gradient(ellipse_60%_50%_at_50%_0%,#000_70%,transparent_100%)]"></div>

            {/* Global Background Effects */}
            <BackgroundEffects />

            {/* Navbar - Copied from Home for Consistency */}
            <nav className="sticky top-0 z-50 w-full bg-black/80 backdrop-blur-md border-b border-white/10 shadow-[0_4px_30px_rgba(0,0,0,0.5)]">
                <div className="max-w-7xl mx-auto px-6 py-4 flex justify-between items-center">
                    <Link to="/" className="flex items-center gap-2 text-neon-blue font-bold text-2xl tracking-wider">
                        <Heart className="fill-neon-pink text-neon-pink drop-shadow-[0_0_8px_rgba(255,0,255,0.8)]" />
                        <motion.span
                            animate={{ scale: [1, 1.05, 1] }}
                            transition={{ duration: 1.5, repeat: Infinity, ease: "easeInOut" }}
                            className="bg-clip-text text-transparent bg-gradient-to-r from-neon-blue to-neon-pink drop-shadow-[0_0_5px_rgba(0,243,255,0.5)] cursor-pointer hover:drop-shadow-[0_0_15px_rgba(255,0,255,1)] transition-all"
                        >
                            SWASTH AI
                        </motion.span>
                    </Link>
                    <Link to="/" className="px-6 py-2 border border-neon-blue/50 text-neon-blue rounded-full hover:bg-neon-blue/10 font-semibold transition-all hover:shadow-[0_0_15px_rgba(0,243,255,0.3)]">
                        Home
                    </Link>
                </div>
            </nav>

            <div className="flex-1 flex items-center justify-center p-6 relative z-10">
                <motion.div
                    initial={{ opacity: 0, scale: 0.95 }}
                    animate={{ opacity: 1, scale: 1 }}
                    className="bg-dark-surface/60 backdrop-blur-xl p-8 md:p-12 rounded-3xl shadow-[0_0_40px_rgba(0,243,255,0.1)] border border-gray-700 w-full max-w-md relative z-10"
                >
                    <div className="text-center mb-10">
                        <h2 className="text-3xl font-bold text-white mb-2">Welcome Back</h2>
                        <p className="text-gray-400">Sign in to <span className="text-neon-blue font-semibold">SWASTH AI</span></p>
                    </div>

                    <form onSubmit={handleLogin} className="space-y-6">
                        <div className="space-y-2">
                            <label className="text-sm font-medium text-gray-300 ml-1">Email Address</label>
                            <div className="relative">
                                <Mail className="absolute left-4 top-3.5 text-gray-500" size={20} />
                                <input
                                    type="email"
                                    placeholder="you@example.com"
                                    className="input-field !pl-14"
                                    required
                                />
                            </div>
                        </div>

                        <div className="space-y-2">
                            <label className="text-sm font-medium text-gray-300 ml-1">Password</label>
                            <div className="relative">
                                <Lock className="absolute left-4 top-3.5 text-gray-500" size={20} />
                                <input
                                    type="password"
                                    placeholder="••••••••"
                                    className="input-field !pl-14"
                                    required
                                />
                            </div>
                        </div>

                        <button
                            type="submit"
                            disabled={loading}
                            className="w-full btn-primary flex items-center justify-center gap-2 mt-8 hover:shadow-[0_0_20px_rgba(0,243,255,0.4)]"
                        >
                            {loading ? 'Signing in...' : (
                                <>
                                    Sign In <ArrowRight size={20} />
                                </>
                            )}
                        </button>
                    </form>

                    <p className="text-center mt-6 text-gray-500 text-sm">
                        Don't have an account? <span className="text-neon-pink font-semibold cursor-pointer hover:underline hover:text-neon-blue transition-colors">Create one</span>
                    </p>
                </motion.div>
            </div>
        </div>
    );
};

export default Login;
