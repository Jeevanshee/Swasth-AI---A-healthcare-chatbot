import React from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { X, MessageSquare, Clock, ChevronRight } from 'lucide-react';

const Sidebar = ({ isOpen, onClose, history, onSelectChat }) => {
    // Group history by date (mock implementation for single-stream history)
    // Since the backend currently returns a flat list of messages for one user,
    // we will just show the last few messages as "Recent Activity" or similar.
    // Ideally, we'd group them by "Sessions" if the backend supported it.
    // For now, we'll list individual messages as "interactions".

    return (
        <AnimatePresence>
            {isOpen && (
                <>
                    {/* Backdrop */}
                    <motion.div
                        initial={{ opacity: 0 }}
                        animate={{ opacity: 1 }}
                        exit={{ opacity: 0 }}
                        onClick={onClose}
                        className="fixed inset-0 bg-black/50 backdrop-blur-sm z-40 md:hidden"
                    />

                    {/* Sidebar Panel */}
                    <motion.div
                        initial={{ x: -300 }}
                        animate={{ x: 0 }}
                        exit={{ x: -300 }}
                        transition={{ type: "spring", damping: 25, stiffness: 200 }}
                        className="fixed inset-y-0 left-0 w-80 bg-gray-900/95 border-r border-white/10 backdrop-blur-xl z-[60] shadow-2xl flex flex-col"
                    >
                        <div className="p-5 border-b border-white/10 flex items-center justify-between">
                            <h2 className="text-xl font-bold bg-clip-text text-transparent bg-gradient-to-r from-neon-blue to-purple-400">
                                History
                            </h2>
                            <button
                                onClick={onClose}
                                className="p-2 hover:bg-white/10 rounded-lg transition-colors text-gray-400 hover:text-white"
                            >
                                <X size={20} />
                            </button>
                        </div>

                        <div className="flex-1 overflow-y-auto p-4 space-y-4">
                            {!history || history.length === 0 ? (
                                <div className="text-center text-gray-500 py-10">
                                    <Clock size={40} className="mx-auto mb-3 opacity-20" />
                                    <p className="text-sm">No chat history found.</p>
                                </div>
                            ) : (
                                <div className="space-y-2">
                                    <p className="text-xs font-bold text-gray-500 uppercase tracking-wider mb-3 px-2">Recent Interactions</p>
                                    {[...history].reverse().map((msg, idx) => (
                                        <div
                                            key={idx}
                                            className="group p-3 rounded-xl bg-white/5 hover:bg-white/10 border border-white/5 hover:border-neon-blue/30 transition-all cursor-pointer"
                                            onClick={() => onSelectChat(msg)}
                                        >
                                            <div className="flex items-start gap-3">
                                                <div className={`mt-1 w-2 h-2 rounded-full ${msg.role === 'user' ? 'bg-neon-pink' : 'bg-neon-blue'}`} />
                                                <div className="flex-1 min-w-0">
                                                    <p className="text-xs text-gray-400 mb-1 flex items-center justify-between">
                                                        <span>{msg.role === 'user' ? 'You' : 'AI Assistant'}</span>
                                                        <span className="text-[10px] opacity-50">{new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })}</span>
                                                    </p>
                                                    <p className="text-sm text-gray-200 truncate font-mono">
                                                        {msg.text}
                                                    </p>
                                                </div>
                                            </div>
                                        </div>
                                    ))}
                                </div>
                            )}
                        </div>

                        <div className="p-4 border-t border-white/10 bg-black/20">
                            <div className="flex items-center gap-3 px-3 py-2 rounded-lg bg-white/5 text-xs text-gray-400">
                                <span className="w-2 h-2 bg-green-500 rounded-full animate-pulse" />
                                System Operational
                            </div>
                        </div>
                    </motion.div>
                </>
            )}
        </AnimatePresence>
    );
};

export default Sidebar;
