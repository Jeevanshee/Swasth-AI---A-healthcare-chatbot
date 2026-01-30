import React, { useState, useRef, useEffect } from 'react';
import axios from 'axios';
import ReactMarkdown from 'react-markdown';
import { Send, ArrowLeft, Trash2, Cpu, Sparkles, Mic, Activity, AlertCircle, Bot } from 'lucide-react';
import { Link } from 'react-router-dom';
import { motion, AnimatePresence } from 'framer-motion';
import Sidebar from '../components/Sidebar';
import { Menu } from 'lucide-react';

// --- Components ---

const TypewriterText = ({ text }) => {
    const [displayedText, setDisplayedText] = useState('');

    useEffect(() => {
        let index = 0;
        setDisplayedText('');
        const interval = setInterval(() => {
            if (index <= text.length) {
                setDisplayedText(text.slice(0, index));
                index++;
            } else {
                clearInterval(interval);
            }
        }, 15); // Adjusted speed for better readability
        return () => clearInterval(interval);
    }, [text]);

    return (
        <div className="markdown-content">
            <ReactMarkdown
                components={{
                    p: ({ node, ...props }) => <p className="mb-2 last:mb-0" {...props} />,
                    h1: ({ node, ...props }) => <h1 className="text-xl font-bold text-blue-600 dark:text-neon-blue mb-3 mt-2 border-b border-blue-200 dark:border-neon-blue/20 pb-1" {...props} />,
                    h2: ({ node, ...props }) => <h2 className="text-lg font-bold text-purple-600 dark:text-neon-purple mb-2 mt-3" {...props} />,
                    h3: ({ node, ...props }) => <h3 className="text-md font-bold text-green-600 dark:text-neon-green mb-2 mt-2" {...props} />,
                    ul: ({ node, ...props }) => <ul className="list-disc list-inside space-y-1 mb-3 ml-2 marker:text-pink-500 dark:marker:text-neon-pink" {...props} />,
                    li: ({ node, ...props }) => <li className="text-gray-700 dark:text-gray-200" {...props} />,
                    strong: ({ node, ...props }) => <strong className="text-gray-900 dark:text-white font-bold" {...props} />,
                    em: ({ node, ...props }) => <em className="text-gray-600 dark:text-gray-300 italic" {...props} />,
                }}
            >
                {displayedText}
            </ReactMarkdown>
        </div>
    );
};

const ChatMessage = ({ msg }) => {
    const isBot = msg.role === 'bot';

    return (
        <motion.div
            initial={{ opacity: 0, y: 20, scale: 0.95 }}
            animate={{ opacity: 1, y: 0, scale: 1 }}
            className={`flex gap-4 ${isBot ? 'items-start' : 'items-end flex-row-reverse'} group`}
        >
            {/* Avatar */}
            <div className={`w-10 h-10 rounded-xl flex items-center justify-center shrink-0 shadow-[0_0_15px_rgba(0,243,255,0.15)] border border-white/10 border-t-white/20 relative overflow-hidden backdrop-blur-xl bg-transparent`}>
                {isBot ? (
                    <>
                        <div className="absolute inset-0 bg-neon-blue/5 animate-pulse" />
                        <Cpu size={20} className="text-neon-blue relative z-10 drop-shadow-[0_0_5px_rgba(0,243,255,0.8)]" />
                    </>
                ) : (
                    <div className="w-full h-full flex items-center justify-center backdrop-blur-md">
                        <span className="text-xs font-bold text-white/90 drop-shadow-[0_0_5px_rgba(255,255,255,0.5)]">YOU</span>
                    </div>
                )}
            </div>

            {/* Bubble */}
            <div className={`max-w-[80%] relative`}>
                <div
                    className={`px-6 py-4 rounded-2xl border backdrop-blur-md text-md leading-relaxed ${isBot
                        ? 'bg-white/80 dark:bg-transparent border-gray-200 dark:border-white/10 dark:border-t-white/20 shadow-sm dark:shadow-[0_0_15px_rgba(255,255,255,0.05)] text-gray-800 dark:text-gray-100 rounded-tl-none hover:shadow-md dark:hover:shadow-[0_0_20px_rgba(255,255,255,0.1)] transition-all duration-300'
                        : 'bg-blue-500/10 dark:bg-transparent border-blue-200 dark:border-neon-blue/30 dark:border-t-neon-blue/50 shadow-sm dark:shadow-[0_0_20px_rgba(0,243,255,0.15)] text-gray-900 dark:text-white rounded-tr-none hover:shadow-md dark:hover:shadow-[0_0_30px_rgba(0,243,255,0.25)] transition-all duration-300'
                        }`}
                >
                    {isBot ? (
                        <TypewriterText text={msg.text} />
                    ) : (
                        msg.text
                    )}
                </div>

                {/* Suggestions Chips (Bot only) */}
                {isBot && msg.suggestions && msg.suggestions.length > 0 && (
                    <div className="flex flex-wrap gap-2 mt-3 ml-1">
                        {msg.suggestions.map((suggestion, idx) => (
                            <motion.button
                                key={idx}
                                initial={{ opacity: 0, x: -10 }}
                                animate={{ opacity: 1, x: 0 }}
                                transition={{ delay: idx * 0.1 }}
                                onClick={() => msg.onSuggestionClick(suggestion)}
                                className="px-3 py-1.5 bg-neon-blue/10 hover:bg-neon-blue/20 border border-neon-blue/30 text-neon-blue text-xs rounded-lg transition-all hover:scale-105 active:scale-95 flex items-center gap-1.5"
                            >
                                <Sparkles size={10} /> {suggestion}
                            </motion.button>
                        ))}
                    </div>
                )}

                <div className={`text-[10px] text-gray-500 mt-1 flex items-center gap-1 ${isBot ? 'justify-start' : 'justify-end'}`}>
                    {isBot ? '' : 'Sent via Neural Link'}
                </div>
            </div>
        </motion.div>
    );
};

const Chat = () => {
    const [messages, setMessages] = useState([]);
    const [input, setInput] = useState('');
    const [loading, setLoading] = useState(false);
    const [history, setHistory] = useState([]); // Separate history state
    const [isSidebarOpen, setIsSidebarOpen] = useState(false);
    const messagesEndRef = useRef(null);
    const userEmail = localStorage.getItem('user_email');
    const [showConfirmModal, setShowConfirmModal] = useState(false);

    const scrollToBottom = () => {
        messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
    };

    useEffect(() => {
        scrollToBottom();
    }, [messages, loading]);

    // Fetch History for Sidebar ONLY
    useEffect(() => {
        const fetchHistory = async () => {
            try {
                const response = await axios.get(`http://localhost:8000/history/${userEmail}`);
                const historyData = response.data;

                if (historyData && historyData.length > 0) {
                    const formattedHistory = historyData.map(msg => ({
                        role: msg.role,
                        text: msg.message
                    }));
                    setHistory(formattedHistory);
                }
            } catch (error) {
                console.error("Failed to fetch history:", error);
            }
        };

        if (userEmail) fetchHistory();
    }, [userEmail]);

    // Initialize Chat with Greeting (Clean State)
    useEffect(() => {
        const greetings = [
            "How can I assist you today?",
            "Hello! How can I help you with your health today?",
            "Welcome. What medical information are you looking for?",
            "I'm here to help. What would you like to know?",
            "System initialized. Ready for medical queries."
        ];
        const randomGreeting = greetings[Math.floor(Math.random() * greetings.length)];
        setMessages([{ role: 'bot', text: randomGreeting }]);
    }, []);

    const sendMessage = async (e, textOverride = null) => {
        if (e) e.preventDefault();
        const textToSend = textOverride || input;
        if (!textToSend.trim()) return;

        if (!userEmail) {
            setMessages(prev => [...prev, { role: 'bot', text: "Error: User identity not found. Please re-login." }]);
            return;
        }

        const userMsg = { role: 'user', text: textToSend };
        setMessages(prev => [...prev, userMsg]);
        setInput('');
        setLoading(true);

        console.log("Attempting to send message:", textToSend);
        console.log("User Email:", userEmail);

        try {
            console.log("Sending Axios request...");
            const response = await axios.post('http://localhost:8000/chat', {
                message: userMsg.text,
                user_email: userEmail
            });
            console.log("Axios response received:", response.status, response.data);

            // Delay purely for the "thinking" effect visuals
            setTimeout(() => {
                console.log("Processing response...");
                const botMsg = {
                    role: 'bot',
                    text: response.data.response,
                    suggestions: response.data.suggestions,
                    onSuggestionClick: (text) => sendMessage(null, text)
                };
                setMessages(prev => [...prev, botMsg]);
                setLoading(false);
            }, 800);

        } catch (error) {
            console.error("Error sending message:", error);
            setMessages(prev => [...prev, { role: 'bot', text: "Connection error: Neural link unstable. Please retry." }]);
            setLoading(false);
        }
    };

    const clearChat = async () => {
        try {
            await axios.delete(`http://localhost:8000/history/${userEmail}`);
            setMessages([{ role: 'bot', text: 'Memory buffer purged. Ready for new input.' }]);
            setShowConfirmModal(false);
        } catch (error) {
            console.error("Failed to clear history:", error);
            setShowConfirmModal(false);
        }
    };

    return (
        <div className="flex flex-col h-screen bg-gray-50 dark:bg-black text-gray-900 dark:text-white relative overflow-hidden font-sans selection:bg-neon-blue/30 transition-colors duration-300">
            {/* Sidebar Integration */}
            <Sidebar
                isOpen={isSidebarOpen}
                onClose={() => setIsSidebarOpen(false)}
                history={history}
                onSelectChat={(msg) => console.log("Selected:", msg)}
            />

            {/* Ambient Background - Enhanced for Glass Effect */}
            <div className="fixed inset-0 pointer-events-none">
                <div className="absolute top-[-20%] right-[-10%] w-[800px] h-[800px] bg-blue-400/20 dark:bg-neon-blue/20 rounded-full blur-[150px] mix-blend-multiply dark:mix-blend-screen animate-pulse duration-[4000ms]" />
                <div className="absolute bottom-[-20%] left-[-10%] w-[600px] h-[600px] bg-purple-400/20 dark:bg-purple-600/20 rounded-full blur-[150px] mix-blend-multiply dark:mix-blend-screen" />
                <div className="absolute top-[40%] left-[30%] w-[400px] h-[400px] bg-pink-400/10 dark:bg-neon-pink/10 rounded-full blur-[120px] mix-blend-multiply dark:mix-blend-screen animate-pulse duration-[6000ms]" />
                {/* Digital Noise/Grid Overlay */}
                <div className="absolute inset-0 bg-[url('https://grainy-gradients.vercel.app/noise.svg')] opacity-[0.05]"></div>
            </div>

            {/* Cinematic Header - Fully Transparent */}
            <header className="fixed top-0 left-0 right-0 z-50 px-6 py-4 bg-white/60 dark:bg-transparent backdrop-blur-sm border-b border-gray-200 dark:border-white/5 flex items-center justify-between shadow-sm dark:shadow-none transition-all duration-300">
                <div className="flex items-center gap-4">
                    <button
                        onClick={() => setIsSidebarOpen(true)}
                        className="w-10 h-10 flex items-center justify-center rounded-xl bg-gray-100 dark:bg-white/5 hover:bg-blue-50 dark:hover:bg-neon-blue/10 text-gray-600 dark:text-gray-400 hover:text-blue-600 dark:hover:text-neon-blue transition-all border border-gray-200 dark:border-white/5 hover:border-blue-200 dark:hover:border-neon-blue/30 group"
                    >
                        <Menu size={18} />
                    </button>
                    <Link to="/" className="w-10 h-10 flex items-center justify-center rounded-xl bg-gray-100 dark:bg-white/5 hover:bg-blue-50 dark:hover:bg-neon-blue/10 text-gray-600 dark:text-gray-400 hover:text-blue-600 dark:hover:text-neon-blue transition-all border border-gray-200 dark:border-white/5 hover:border-blue-200 dark:hover:border-neon-blue/30 group">
                        <ArrowLeft size={18} className="group-hover:-translate-x-1 transition-transform" />
                    </Link>
                    <div className="flex items-center gap-3">
                        <div className="relative w-10 h-10 flex items-center justify-center">
                            <motion.div
                                animate={{ rotate: 360 }}
                                transition={{ duration: 10, repeat: Infinity, ease: "linear" }}
                                className="absolute inset-0 border border-dashed border-blue-400/30 dark:border-neon-blue/30 rounded-full"
                            />
                            <div className="w-2 h-2 bg-blue-500 dark:bg-neon-blue rounded-full shadow-[0_0_10px_rgba(59,130,246,0.6)] dark:shadow-[0_0_10px_#00f3ff]" />
                        </div>
                        <div>
                            <h1 className="text-xl font-bold bg-clip-text text-transparent bg-gradient-to-r from-blue-600 to-purple-600 dark:from-neon-blue dark:to-neon-pink tracking-wider">SWASTH AI</h1>
                            <div className="flex items-center gap-1.5 opacity-50">
                                <Activity size={10} className="text-green-600 dark:text-neon-green" />
                                <span className="text-[10px] font-mono tracking-wider text-green-600 dark:text-neon-green">ONLINE</span>
                            </div>
                        </div>
                    </div>
                </div>
                <button
                    onClick={() => setShowConfirmModal(true)}
                    className="p-3 text-gray-400 hover:text-red-500 hover:bg-red-500/10 rounded-xl transition-all border border-transparent hover:border-red-500/20"
                    title="Purge Memory"
                >
                    <Trash2 size={18} />
                </button>
            </header>

            {/* Chat Area */}
            <div className="flex-1 overflow-y-auto pt-28 pb-72 px-4 scrollbar-hide">
                <div className="max-w-4xl mx-auto space-y-6">
                    <AnimatePresence>
                        {messages.map((msg, idx) => (
                            <ChatMessage key={idx} msg={msg} />
                        ))}
                    </AnimatePresence>

                    {loading && (
                        <motion.div
                            initial={{ opacity: 0, y: 10 }}
                            animate={{ opacity: 1, y: 0 }}
                            className="flex items-center gap-3 text-neon-blue/50 text-xs font-mono pl-14"
                        >
                            <span className="animate-pulse">PROCESSING NEURAL NET...</span>
                            <div className="flex gap-0.5">
                                <motion.div animate={{ height: [4, 12, 4] }} transition={{ repeat: Infinity, duration: 0.5 }} className="w-0.5 bg-neon-blue" />
                                <motion.div animate={{ height: [4, 16, 4] }} transition={{ repeat: Infinity, duration: 0.5, delay: 0.1 }} className="w-0.5 bg-neon-blue" />
                                <motion.div animate={{ height: [4, 10, 4] }} transition={{ repeat: Infinity, duration: 0.5, delay: 0.2 }} className="w-0.5 bg-neon-blue" />
                            </div>
                        </motion.div>
                    )}
                    <div className="h-64" /> {/* Explicit Spacer for Input Bar */}
                    <div ref={messagesEndRef} />
                </div>
            </div>

            {/* Neural Input Interface */}
            <div className="absolute bottom-6 left-0 right-0 z-40 px-4 pointer-events-none">
                <div className="max-w-3xl mx-auto pointer-events-auto">
                    <motion.div
                        initial={{ y: 50, opacity: 0 }}
                        animate={{ y: 0, opacity: 1 }}
                        className="bg-white/90 dark:bg-black/90 backdrop-blur-xl border border-gray-200 dark:border-white/10 border-t-white/20 rounded-3xl p-2 shadow-lg dark:shadow-[0_0_30px_rgba(0,243,255,0.1)] relative group overflow-hidden hover:shadow-xl dark:hover:shadow-[0_0_50px_rgba(0,243,255,0.2)] transition-shadow duration-500"
                    >
                        {/* Powerful Glow Animation */}
                        <div className="absolute top-0 -left-[100%] w-full h-full bg-gradient-to-r from-transparent via-white/40 dark:via-white/5 to-transparent skew-x-12 group-hover:animate-shine pointer-events-none" />
                        {/* Animated Border Glow */}
                        <div className="absolute inset-0 bg-gradient-to-r from-blue-400/20 via-purple-400/20 to-blue-400/20 dark:from-neon-blue/20 dark:via-purple-500/20 dark:to-neon-blue/20 opacity-0 group-focus-within:opacity-100 transition-opacity duration-700 pointer-events-none -z-10" />

                        <form onSubmit={sendMessage} className="flex gap-4 items-end relative z-10">
                            <button
                                type="button"
                                className="p-4 text-gray-500 hover:text-gray-800 dark:hover:text-white transition-colors hover:bg-gray-100 dark:hover:bg-white/5 rounded-2xl"
                                title="Voice Input (Simulation)"
                            >
                                <Mic size={20} />
                            </button>

                            <input
                                type="text"
                                value={input}
                                onChange={(e) => setInput(e.target.value)}
                                placeholder="Initialize query..."
                                className="flex-1 bg-transparent text-gray-900 dark:text-white py-4 focus:outline-none placeholder-gray-500 dark:placeholder-gray-600 font-mono text-sm h-full"
                                autoFocus
                            />

                            <button
                                type="submit"
                                disabled={!input.trim() || loading}
                                className="p-4 bg-transparent text-blue-600 dark:text-white border border-gray-200 dark:border-white/20 rounded-2xl hover:bg-gray-100 dark:hover:bg-white/10 hover:shadow-md dark:hover:shadow-[0_0_15px_rgba(255,255,255,0.3)] hover:scale-105 active:scale-95 transition-all disabled:opacity-50 disabled:scale-100 disabled:border-transparent dark:disabled:border-white/5 shadow-sm dark:shadow-[0_0_10px_rgba(255,255,255,0.05)] relative overflow-hidden"
                            >
                                {loading ? (
                                    <Bot size={20} className="animate-pulse" />
                                ) : (
                                    <Send size={20} className={!input.trim() ? "opacity-50" : ""} />
                                )}
                            </button>
                        </form>
                    </motion.div>
                </div>
            </div>

            {/* Confirmation Modal */}
            {showConfirmModal && (
                <div className="fixed inset-0 bg-black/90 backdrop-blur-md flex items-center justify-center z-50 p-4">
                    <motion.div
                        initial={{ scale: 0.9, opacity: 0 }}
                        animate={{ scale: 1, opacity: 1 }}
                        className="bg-dark-surface border border-red-500/30 rounded-2xl p-8 max-w-sm w-full shadow-[0_0_50px_rgba(239,68,68,0.2)] text-center"
                    >
                        <AlertCircle size={48} className="text-red-500 mx-auto mb-4" />
                        <h3 className="text-xl font-bold text-white mb-2">Clear Chat History?</h3>
                        <p className="text-gray-400 mb-8 text-sm">Are you sure you want to delete all messages? This conversation cannot be recovered.</p>
                        <div className="flex gap-3 justify-center">
                            <button
                                onClick={() => setShowConfirmModal(false)}
                                className="px-6 py-3 border border-white/10 hover:bg-white/5 text-white rounded-xl text-sm font-bold tracking-wide transition-all"
                            >
                                Cancel
                            </button>
                            <button
                                onClick={clearChat}
                                className="px-6 py-3 bg-red-600 hover:bg-red-500 text-white rounded-xl text-sm font-bold tracking-wide shadow-lg shadow-red-600/20 transition-all"
                            >
                                Clear Chat
                            </button>
                        </div>
                    </motion.div>
                </div>
            )}
        </div>
    );
};

export default Chat;
