import React from 'react';
import ReactMarkdown from 'react-markdown';
import remarkGfm from 'remark-gfm';
import { User, Bot } from 'lucide-react';
import { motion } from 'framer-motion';

const ChatMessage = ({ msg }) => {
    const isUser = msg.role === 'user';

    return (
        <motion.div
            initial={{ opacity: 0, y: 20, scale: 0.95 }}
            animate={{ opacity: 1, y: 0, scale: 1 }}
            transition={{ duration: 0.4, ease: "easeOut" }}
            className={`flex gap-4 ${isUser ? 'flex-row-reverse' : ''} group`}
        >
            <div className={`w-10 h-10 rounded-full flex items-center justify-center shrink-0 border border-white/10 shadow-lg ${isUser
                ? 'bg-gradient-to-br from-indigo-500 to-purple-600'
                : 'bg-gradient-to-br from-gray-800 to-black'
                }`}>
                {isUser ? <User size={18} className="text-white" /> : <Bot size={20} className="text-neon-pink" />}
            </div>

            <div className={`max-w-[85%] md:max-w-[75%] p-5 rounded-3xl text-sm md:text-base leading-7 shadow-xl backdrop-blur-md ${isUser
                ? 'bg-gradient-to-br from-neon-blue/90 via-blue-600/90 to-purple-600/90 text-white rounded-tr-sm shadow-[0_4px_20px_rgba(0,100,255,0.3)] border border-white/20'
                : 'bg-dark-surface/60 text-gray-100 rounded-tl-sm border border-white/5 shadow-[0_4px_20px_rgba(0,0,0,0.2)]'
                }`}>

                {isUser ? (
                    <div className="font-medium tracking-wide">{msg.text}</div>
                ) : (
                    <div className="markdown-content">
                        <ReactMarkdown
                            remarkPlugins={[remarkGfm]}
                            components={{
                                strong: ({ node, ...props }) => <span className="font-bold text-neon-blue" {...props} />,
                                ul: ({ node, ...props }) => <ul className="list-disc pl-4 space-y-2 my-3 text-gray-300" {...props} />,
                                li: ({ node, ...props }) => <li className="pl-1" {...props} />,
                                p: ({ node, ...props }) => <p className="mb-3 last:mb-0" {...props} />,
                                h1: ({ node, ...props }) => <h3 className="text-xl font-bold text-transparent bg-clip-text bg-gradient-to-r from-white to-gray-300 mb-4 pb-2 border-b border-white/10" {...props} />,
                                h2: ({ node, ...props }) => <h4 className="text-lg font-bold text-white mb-2 mt-4" {...props} />,
                                h3: ({ node, ...props }) => <h5 className="font-bold text-neon-green mb-2" {...props} />,
                                code: ({ node, inline, ...props }) => (
                                    inline
                                        ? <code className="bg-black/30 px-1.5 py-0.5 rounded text-neon-pink font-mono text-xs" {...props} />
                                        : <code className="block bg-black/30 p-3 rounded-lg text-gray-300 font-mono text-xs overflow-x-auto" {...props} />
                                ),
                            }}
                        >
                            {msg.text}
                        </ReactMarkdown>
                    </div>
                )}

                {/* Suggestions Chips - Enhanced */}
                {!isUser && msg.suggestions && msg.suggestions.length > 0 && (
                    <div className="mt-6 pt-4 border-t border-white/5 flex flex-wrap gap-2.5">
                        <span className="text-xs text-gray-500 w-full mb-1 font-medium uppercase tracking-wider">Suggested Actions</span>
                        {msg.suggestions.map((suggestion, idx) => (
                            <button
                                key={idx}
                                onClick={() => msg.onSuggestionClick && msg.onSuggestionClick(suggestion)}
                                className="px-4 py-2 bg-white/5 hover:bg-neon-blue/10 border border-white/10 hover:border-neon-blue/40 text-gray-300 hover:text-neon-blue rounded-xl text-sm font-medium transition-all duration-300 hover:shadow-[0_0_15px_rgba(0,243,255,0.1)] active:scale-95 flex items-center gap-2 group/chip"
                            >
                                <span className="w-1.5 h-1.5 rounded-full bg-neon-blue/50 group-hover/chip:bg-neon-blue transition-colors"></span>
                                {suggestion}
                            </button>
                        ))}
                    </div>
                )}
            </div>
        </motion.div>
    );
};

export default ChatMessage;
