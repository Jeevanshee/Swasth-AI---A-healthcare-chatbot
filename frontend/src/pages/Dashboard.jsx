import React, { Suspense, useState, useRef, useEffect } from 'react';
import { Canvas, useFrame } from '@react-three/fiber';
import { OrbitControls, Environment, PerspectiveCamera, Stars, Float, Text, Html } from '@react-three/drei';
import { Link } from 'react-router-dom';
import { ArrowLeft, Send, Home, Activity, MessageSquare } from 'lucide-react';
import axios from 'axios';
import { RobotModel } from '../components/ProceduralRobot';
import { DNAHelix, HeartBeat } from '../components/HealthStats3D';
import ChatMessage from '../components/ChatMessage';

// --- Holographic Chat Interface (Embeds in 3D or Overlay) ---
const HolographicChat = ({ userEmail }) => {
    const [messages, setMessages] = useState([{ role: 'bot', text: 'Systems Online. I am your 3D Health Avatar. How can I assist you?' }]);
    const [input, setInput] = useState('');
    const [loading, setLoading] = useState(false);
    const scrollRef = useRef();

    useEffect(() => {
        if (scrollRef.current) {
            scrollRef.current.scrollTop = scrollRef.current.scrollHeight;
        }
    }, [messages]);

    const sendMessage = async (e) => {
        e.preventDefault();
        if (!input.trim()) return;

        const userMsg = { role: 'user', text: input };
        setMessages(prev => [...prev, userMsg]);
        setInput('');
        setLoading(true);

        try {
            // Reuse the existing backend endpoint
            const response = await axios.post('http://localhost:8000/chat', {
                message: userMsg.text,
                user_email: userEmail || 'guest'
            });
            const botMsg = { role: 'bot', text: response.data.response };
            setMessages(prev => [...prev, botMsg]);
        } catch (error) {
            setMessages(prev => [...prev, { role: 'bot', text: "Error: Connection lost." }]);
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="w-[102%] h-[600px] bg-black/40 backdrop-blur-xl border border-cyan-500/30 rounded-2xl p-4 flex flex-col shadow-[0_0_30px_rgba(0,255,255,0.1)] overflow-hidden">
            {/* Holographic Header */}
            <div className="flex items-center justify-between border-b border-cyan-500/30 pb-2 mb-2">
                <h3 className="text-cyan-400 font-mono text-sm tracking-widest uppercase flex items-center gap-2">
                    <Activity size={16} /> Live Interface
                </h3>
                <div className="flex gap-1">
                    <span className="w-2 h-2 rounded-full bg-cyan-500 animate-pulse" />
                    <span className="w-10 h-2 bg-gradient-to-r from-cyan-900 to-transparent skew-x-12" />
                </div>
            </div>

            {/* Chat Area */}
            <div className="flex-1 overflow-y-auto space-y-4 p-2 custom-scrollbar" ref={scrollRef}>
                {messages.map((msg, idx) => (
                    <div key={idx} className={`flex ${msg.role === 'user' ? 'justify-end' : 'justify-start'}`}>
                        <div className={`max-w-[85%] p-3 rounded-xl backdrop-blur-md ${msg.role === 'user'
                            ? 'bg-blue-600/20 border border-blue-400/30 text-blue-100 rounded-tr-none'
                            : 'bg-cyan-900/20 border border-cyan-400/30 text-cyan-100 rounded-tl-none'
                            }`}>
                            <p className="text-sm shadow-black drop-shadow-md">{msg.text}</p>
                        </div>
                    </div>
                ))}
                {loading && (
                    <div className="text-cyan-400 text-xs animate-pulse">Processing...</div>
                )}
            </div>

            {/* Input */}
            <form onSubmit={sendMessage} className="mt-3 relative">
                <input
                    type="text"
                    value={input}
                    onChange={(e) => setInput(e.target.value)}
                    placeholder="Enter command..."
                    className="w-full bg-black/50 border border-cyan-500/30 rounded-lg px-4 py-3 text-cyan-100 placeholder-cyan-700/50 focus:outline-none focus:border-cyan-400 focus:shadow-[0_0_15px_rgba(0,255,255,0.2)] font-mono"
                />
                <button type="submit" className="absolute right-2 top-2 p-1.5 text-cyan-400 hover:text-white transition-colors">
                    <Send size={18} />
                </button>
            </form>

            <style>{`
                .custom-scrollbar::-webkit-scrollbar { width: 4px; }
                .custom-scrollbar::-webkit-scrollbar-track { bg: transparent; }
                .custom-scrollbar::-webkit-scrollbar-thumb { background: #06b6d4; border-radius: 4px; }
            `}</style>
        </div>
    );
};

// --- Main 3D Scene ---
const DashboardScene = () => {
    return (
        <>
            <PerspectiveCamera makeDefault position={[0, 0, 8]} fov={50} />
            <Environment preset="city" />
            <ambientLight intensity={0.5} color="#001133" />
            <pointLight position={[10, 10, 10]} color="#00ffff" intensity={2} />
            <pointLight position={[-10, -5, -10]} color="#ff00aa" intensity={2} />

            <Stars radius={100} depth={50} count={5000} factor={4} saturation={0} fade speed={1} />

            {/* Center Avatar */}
            <Float speed={2} rotationIntensity={0.1} floatIntensity={0.5}>
                <group position={[0, -1, 0]} scale={1.8}>
                    <RobotModel />
                </group>
            </Float>

            {/* Left Panel - DNA */}
            <Float speed={1.5} rotationIntensity={0.2} floatIntensity={0.5}>
                <group position={[-4, 0, 0]} rotation={[0, 0.5, 0]}>
                    <DNAHelix />
                    <Text position={[0, -2.5, 0]} fontSize={0.2} color="#00ffff" anchorX="center" anchorY="middle" font="/fonts/Inter-Bold.woff">
                        GENOMIC DATA
                    </Text>
                </group>
            </Float>

            {/* Right Panel - Heartbeat */}
            <Float speed={1.8} rotationIntensity={0.2} floatIntensity={0.5}>
                <group position={[4, 0, 0]} rotation={[0, -0.5, 0]}>
                    <HeartBeat scale={1.5} />
                    <Text position={[0, -2.5, 0]} fontSize={0.2} color="#ff0055" anchorX="center" anchorY="middle">
                        VITALS MONITOR
                    </Text>
                </group>
            </Float>
        </>
    );
};


const Dashboard = () => {
    const userEmail = localStorage.getItem('user_email');

    return (
        <div className="h-screen w-full bg-[#050510] relative overflow-hidden flex flex-col">

            {/* Top Navigation Overlay */}
            <div className="absolute top-0 left-0 w-full z-50 p-6 flex justify-between items-center pointer-events-none">
                <div className="pointer-events-auto">
                    <Link to="/" className="flex items-center gap-2 text-cyan-400 hover:text-white transition-colors bg-black/50 backdrop-blur-md px-4 py-2 rounded-full border border-cyan-500/30 hover:border-cyan-400">
                        <ArrowLeft size={18} /> <span className="font-mono text-sm">EXIT MODULE</span>
                    </Link>
                </div>
                <div className="text-right">
                    <h1 className="text-2xl font-bold text-white tracking-widest font-mono">NEURAL HUB</h1>
                    <p className="text-xs text-cyan-500 font-mono">SYSTEM STATUS: OPTIMAL</p>
                </div>
            </div>

            {/* Main Content Layer - Canvas Behind, Chat in front (or mixed) */}
            <div className="relative flex-1 flex items-center justify-center">

                {/* 3D Scene Layer */}
                <div className="absolute inset-0 z-0">
                    <Canvas>
                        <DashboardScene />
                    </Canvas>
                </div>

                {/* React Overlay Layer for Chat */}
                <div className="relative z-10 flex w-full max-w-6xl px-8 items-center h-[80%] gap-8">

                    {/* Empty space for 3D elements */}
                    <div className="flex-1 h-full hidden lg:flex flex-col justify-center pointer-events-none">
                        {/* We use this space to see the 3D content */}
                    </div>

                    {/* Chat Container - Just right of center */}
                    <div className="w-full lg:w-[450px] shrink-0 pointer-events-auto">
                        <HolographicChat userEmail={userEmail} />
                    </div>
                </div>

            </div>
        </div>
    );
};

export default Dashboard;
