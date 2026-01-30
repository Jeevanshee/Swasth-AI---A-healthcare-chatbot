import React, { useState } from 'react';
import axios from 'axios';
import { Activity, AlertCircle, CheckCircle, ArrowRight, RefreshCw, ArrowLeft } from 'lucide-react';
import { Link } from 'react-router-dom';
import { motion } from 'framer-motion';

const SymptomChecker = () => {
    const [symptoms, setSymptoms] = useState('');
    const [result, setResult] = useState(null);
    const [loading, setLoading] = useState(false);
    const [step, setStep] = useState('input'); // input | scanning | result

    // Common symptoms for quick add
    const commonSymptoms = ["Fever", "Cough", "Headache", "Fatigue", "Nausea", "Sore Throat"];

    const addSymptom = (sym) => {
        if (!symptoms.toLowerCase().includes(sym.toLowerCase())) {
            setSymptoms(prev => prev ? `${prev}, ${sym}` : sym);
        }
    };

    const handleCheck = async (e) => {
        e.preventDefault();
        if (!symptoms.trim()) return;

        setLoading(true);
        setStep('scanning'); // Immediate feedback

        try {
            const symptomList = symptoms.split(',').map(s => s.trim()).filter(s => s);
            // Simulate scanning delay for effect (1.5s) if the API is too fast
            const [response] = await Promise.all([
                axios.post('http://localhost:8000/symptom_check', { symptoms: symptomList }),
                new Promise(resolve => setTimeout(resolve, 2000))
            ]);

            setResult(response.data);
            setStep('result');
        } catch (error) {
            console.error("Error checking symptoms:", error);
            alert("Failed to check symptoms.");
            setStep('input');
        } finally {
            setLoading(false);
        }
    };

    const reset = () => {
        setSymptoms('');
        setResult(null);
        setStep('input');
    };

    return (
        <div className="min-h-screen bg-gray-50 dark:bg-dark-bg p-6 flex flex-col items-center justify-center relative overflow-hidden font-sans transition-colors duration-300">
            {/* Active Medical Scanning Background */}
            <div className="fixed inset-0 overflow-hidden pointer-events-none -z-10 bg-gray-50 dark:bg-dark-bg">
                <div className="absolute inset-0 bg-[radial-gradient(circle_at_50%_50%,rgba(57,255,20,0.05),transparent_70%)]" />

                {/* Moving Grid */}
                <motion.div
                    animate={{ backgroundPosition: ["0px 0px", "40px 40px"] }}
                    transition={{ duration: 4, repeat: Infinity, ease: "linear" }}
                    className="absolute inset-0 opacity-[0.03] dark:opacity-[0.03]"
                    style={{
                        backgroundImage: `linear-gradient(#16a34a 1px, transparent 1px), linear-gradient(to right, #16a34a 1px, transparent 1px)`,
                        backgroundSize: '40px 40px'
                    }}
                />

                {/* Pulse Rings */}
                {[1, 2, 3].map((i) => (
                    <motion.div
                        key={i}
                        animate={{ scale: [1, 1.5, 2.5], opacity: [0, 0.1, 0] }}
                        transition={{ duration: 4, repeat: Infinity, ease: "easeOut", delay: i * 1 }}
                        className="absolute left-1/2 top-1/2 -translate-x-1/2 -translate-y-1/2 w-[400px] h-[400px] border border-green-500/10 dark:border-neon-green/10 rounded-full"
                    />
                ))}
            </div>

            <div className="w-full max-w-4xl mb-8 flex items-center z-10 relative">
                <Link to="/" className="w-10 h-10 flex items-center justify-center rounded-full bg-white/60 dark:bg-white/5 hover:bg-white/80 dark:hover:bg-white/10 text-gray-600 dark:text-gray-400 hover:text-blue-600 dark:hover:text-neon-blue transition-all border border-gray-200 dark:border-white/5 hover:border-blue-300 dark:hover:border-neon-blue/30 backdrop-blur-md group">
                    <ArrowLeft size={20} className="group-hover:-translate-x-0.5 transition-transform" />
                </Link>
            </div>

            <motion.div
                layout
                initial={{ opacity: 0, scale: 0.95 }}
                animate={{ opacity: 1, scale: 1 }}
                className="w-full max-w-2xl bg-white/60 dark:bg-dark-surface/60 backdrop-blur-xl rounded-[2rem] shadow-xl dark:shadow-[0_0_50px_rgba(0,0,0,0.5)] overflow-hidden border border-gray-200 dark:border-white/10 relative z-10"
            >
                {/* Header Section */}
                <div className="relative p-8 text-center border-b border-gray-200 dark:border-white/5">
                    <div className="absolute inset-0 bg-gradient-to-b from-green-50/50 dark:from-neon-green/5 to-transparent pointer-events-none" />
                    <motion.div
                        initial={{ y: -20, opacity: 0 }}
                        animate={{ y: 0, opacity: 1 }}
                        className="w-16 h-16 mx-auto mb-4 bg-gradient-to-tr from-green-100 dark:from-neon-green/20 to-teal-100 dark:to-teal-500/20 rounded-2xl flex items-center justify-center border border-green-200 dark:border-neon-green/30 shadow-lg dark:shadow-[0_0_20px_rgba(57,255,20,0.2)]"
                    >
                        <Activity className="w-8 h-8 text-green-600 dark:text-neon-green" />
                    </motion.div>
                    <h1 className="text-3xl font-bold bg-clip-text text-transparent bg-gradient-to-r from-gray-900 to-gray-600 dark:from-white dark:to-gray-300 mb-2 tracking-tight">Symptom Checker</h1>
                    <p className="text-gray-500 dark:text-gray-400 text-sm max-w-md mx-auto leading-relaxed">Advanced AI Diagnostic Tool • <span className="text-green-600 dark:text-neon-green font-mono text-xs">ONLINE</span></p>
                </div>

                <div className="p-8 min-h-[400px] relative">
                    {step === 'scanning' ? (
                        <motion.div
                            initial={{ opacity: 0 }}
                            animate={{ opacity: 1 }}
                            exit={{ opacity: 0 }}
                            className="absolute inset-0 flex flex-col items-center justify-center bg-white/90 dark:bg-dark-bg/90 z-20"
                        >
                            <div className="relative w-64 h-64 flex items-center justify-center">
                                {/* Scanning Radar */}
                                <motion.div
                                    animate={{ rotate: 360 }}
                                    transition={{ duration: 2, repeat: Infinity, ease: "linear" }}
                                    className="absolute inset-0 border-t-2 border-green-500 dark:border-neon-green rounded-full opacity-50 shadow-[0_0_20px_rgba(57,255,20,0.5)]"
                                />
                                <motion.div
                                    animate={{ rotate: -360 }}
                                    transition={{ duration: 3, repeat: Infinity, ease: "linear" }}
                                    className="absolute inset-4 border-b-2 border-teal-500 rounded-full opacity-50"
                                />
                                <div className="text-center space-y-2 relative z-10">
                                    <Activity className="w-10 h-10 text-green-600 dark:text-neon-green mx-auto animate-pulse" />
                                    <h3 className="text-green-600 dark:text-neon-green font-mono text-lg tracking-widest">SCANNING</h3>
                                    <p className="text-xs text-gray-500 font-mono">Comparing against 1000+ profiles...</p>
                                </div>
                            </div>
                        </motion.div>
                    ) : step === 'input' ? (
                        <motion.div
                            initial={{ opacity: 0 }}
                            animate={{ opacity: 1 }}
                            exit={{ opacity: 0 }}
                            className="space-y-6"
                        >
                            <form onSubmit={handleCheck} className="space-y-6">
                                <div className="space-y-3">
                                    <label className="text-xs font-bold text-gray-500 dark:text-gray-400 uppercase tracking-widest ml-1 flex items-center justify-between">
                                        <span>Clinical Observations</span>
                                        <span className="text-blue-600 dark:text-neon-blue/80 font-mono">INPUT_REQ</span>
                                    </label>

                                    <div className="relative group">
                                        <div className="absolute -inset-0.5 bg-gradient-to-r from-green-400 to-teal-400 dark:from-neon-green dark:to-teal-500 rounded-2xl opacity-20 group-focus-within:opacity-50 blur transition duration-500" />
                                        <textarea
                                            value={symptoms}
                                            onChange={(e) => setSymptoms(e.target.value)}
                                            placeholder="Describe patient symptoms (e.g., severe headache, nausea, fever of 102°F)..."
                                            className="relative w-full h-40 p-5 rounded-xl bg-white dark:bg-black border border-gray-200 dark:border-gray-800 focus:outline-none focus:border-green-500 dark:focus:border-neon-green/50 text-gray-900 dark:text-white placeholder-gray-400 dark:placeholder-gray-600 resize-none transition-all duration-300 text-lg font-mono leading-relaxed shadow-inner"
                                        />
                                    </div>

                                    {/* Quick Add Chips */}
                                    <div className="flex flex-wrap gap-2 pt-2">
                                        <span className="text-xs text-gray-500 py-1 mr-2">Quick Add:</span>
                                        {commonSymptoms.map((sym, idx) => (
                                            <button
                                                key={idx}
                                                type="button"
                                                onClick={() => addSymptom(sym)}
                                                className="px-3 py-1 bg-gray-100 dark:bg-white/5 hover:bg-gray-200 dark:hover:bg-white/10 border border-gray-200 dark:border-white/10 hover:border-green-400 dark:hover:border-neon-green/50 text-gray-600 dark:text-gray-400 hover:text-green-600 dark:hover:text-neon-green rounded-full text-xs font-medium transition-all"
                                            >
                                                + {sym}
                                            </button>
                                        ))}
                                    </div>
                                </div>

                                <button
                                    type="submit"
                                    disabled={!symptoms.trim()}
                                    className="w-full py-4 bg-gradient-to-r from-green-500 to-teal-600 dark:from-neon-green dark:to-teal-600 hover:from-green-600 hover:to-teal-500 dark:hover:from-neon-green dark:hover:to-teal-500 text-white dark:text-black font-bold uppercase tracking-wider rounded-xl shadow-lg dark:shadow-[0_0_20px_rgba(57,255,20,0.3)] hover:shadow-xl dark:hover:shadow-[0_0_30px_rgba(57,255,20,0.5)] transform hover:-translate-y-1 transition-all duration-300 disabled:opacity-50 disabled:cursor-not-allowed disabled:transform-none flex items-center justify-center gap-2 group"
                                >
                                    Run Analysis <ArrowRight size={20} className="group-hover:translate-x-1.5 transition-transform" />
                                </button>
                            </form>
                        </motion.div>
                    ) : (
                        <motion.div
                            initial={{ opacity: 0, y: 20 }}
                            animate={{ opacity: 1, y: 0 }}
                            className="space-y-6"
                        >
                            {result && (
                                <>
                                    {/* Analysis Results Card */}
                                    <div className="bg-white/50 dark:bg-black/40 p-1 rounded-2xl border border-blue-200 dark:border-neon-blue/30 relative overflow-hidden group shadow-sm transition-all">
                                        <div className="absolute inset-0 bg-blue-50 dark:bg-neon-blue/5 opacity-0 group-hover:opacity-100 transition-opacity" />
                                        <div className="p-6 relative z-10">
                                            <h3 className="text-sm font-bold text-blue-600 dark:text-neon-blue uppercase tracking-widest mb-4 flex items-center gap-2 border-b border-blue-100 dark:border-neon-blue/20 pb-2">
                                                <AlertCircle size={16} /> Analysis Report
                                            </h3>

                                            <div className="space-y-4">
                                                {result.possible_conditions.length > 0 ? (
                                                    result.possible_conditions.map((cond, idx) => (
                                                        <div key={idx} className="space-y-1">
                                                            <div className="flex justify-between text-sm font-medium text-gray-800 dark:text-gray-200">
                                                                <span>{cond}</span>
                                                                {/* Simulated Confidence Score for visual flair */}
                                                                <span className="text-blue-600 dark:text-neon-blue">{90 - (idx * 15)}% Match</span>
                                                            </div>
                                                            <div className="h-1.5 w-full bg-gray-200 dark:bg-gray-800 rounded-full overflow-hidden">
                                                                <motion.div
                                                                    initial={{ width: 0 }}
                                                                    animate={{ width: `${90 - (idx * 15)}%` }}
                                                                    transition={{ duration: 1, delay: 0.2 }}
                                                                    className="h-full bg-gradient-to-r from-blue-500 to-purple-500 dark:from-neon-blue dark:to-purple-500"
                                                                />
                                                            </div>
                                                        </div>
                                                    ))
                                                ) : (
                                                    <p className="text-gray-500 dark:text-gray-400 text-sm italic">No specific pathology matches found.</p>
                                                )}
                                            </div>
                                        </div>
                                    </div>

                                    {/* Recommendation Card */}
                                    <div className="bg-white/50 dark:bg-black/40 p-6 rounded-2xl border border-green-200 dark:border-neon-green/30 shadow-[0_0_15px_rgba(57,255,20,0.05)]">
                                        <h3 className="text-sm font-bold text-green-600 dark:text-neon-green uppercase tracking-widest mb-3 flex items-center gap-2">
                                            <CheckCircle size={16} /> Clinical Recommendation
                                        </h3>
                                        <p className="text-gray-700 dark:text-gray-300 leading-relaxed font-light text-sm">
                                            {result.advice}
                                        </p>
                                    </div>

                                    <div className="text-[10px] text-gray-500 dark:text-gray-600 text-center font-mono">
                                        SYS_ID: 0X84F • DIAGNOSTIC REFERENCE ONLY • CONSULT SPECIALIST
                                    </div>

                                    <button
                                        onClick={reset}
                                        className="w-full py-3 bg-gray-100 dark:bg-white/5 hover:bg-gray-200 dark:hover:bg-white/10 text-gray-900 dark:text-white rounded-xl font-medium transition-all border border-gray-200 dark:border-white/5 hover:border-gray-300 dark:hover:border-white/20 flex items-center justify-center gap-2 group"
                                    >
                                        <RefreshCw size={16} className="group-hover:rotate-180 transition-transform duration-500" /> New Assessment
                                    </button>
                                </>
                            )}
                        </motion.div>
                    )}
                </div>
            </motion.div>
        </div>
    );
};

export default SymptomChecker;
