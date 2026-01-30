import React, { useState, useEffect } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { Utensils, Search, AlertCircle, Check, X, ChefHat, ArrowLeft } from 'lucide-react';
import { Link } from 'react-router-dom';
import axios from 'axios';

const DietPlan = () => {
    const [query, setQuery] = useState('');
    const [isVegetarian, setIsVegetarian] = useState(false);
    const [goalType, setGoalType] = useState('health'); // 'health', 'lose', 'gain'
    const [targetKg, setTargetKg] = useState(0.5);
    const [plan, setPlan] = useState(null);
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState(null);
    const [availableConditions, setAvailableConditions] = useState([]);

    const handleSearch = async (e) => {
        e.preventDefault();
        // Allow search if query is present OR if a specific goal type is selected (not just general health without query)
        if (!query.trim() && goalType === 'health') return;

        setLoading(true);
        setError(null);
        setPlan(null);

        try {
            const response = await axios.post('http://localhost:8000/diet-plan', {
                condition: query || (goalType === 'lose' ? 'weight loss' : goalType === 'gain' ? 'muscle gain' : 'healthy diet'),
                is_vegetarian: isVegetarian,
                goal_type: goalType,
                target_kg: goalType === 'health' ? 0 : targetKg
            });

            if (response.data.found) {
                setPlan(response.data.plan);
            } else {
                setError("I couldn't find a specific diet plan for that condition.");
                setAvailableConditions(response.data.all_conditions || []);
            }
        } catch (err) {
            setError("Something went wrong. Please check your connection.");
            console.error(err);
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="min-h-screen bg-gray-50 dark:bg-dark-bg text-gray-900 dark:text-white p-6 relative overflow-hidden transition-colors duration-300">
            {/* Background Effects */}
            <div className="fixed inset-0 pointer-events-none">
                <div className="absolute top-0 right-0 w-96 h-96 bg-green-200 dark:bg-neon-green rounded-full mix-blend-multiply dark:mix-blend-screen filter blur-[100px] opacity-20" />
                <div className="absolute bottom-0 left-0 w-96 h-96 bg-blue-200 dark:bg-neon-blue rounded-full mix-blend-multiply dark:mix-blend-screen filter blur-[100px] opacity-20" />
            </div>

            <div className="max-w-4xl mx-auto relative z-10">
                <div className="flex items-center gap-4 mb-8">
                    <Link to="/" className="p-2 rounded-full hover:bg-gray-200 dark:hover:bg-white/10 transition-colors">
                        <ArrowLeft size={24} className="text-blue-600 dark:text-neon-blue" />
                    </Link>
                    <h1 className="text-3xl font-bold bg-clip-text text-transparent bg-gradient-to-r from-green-600 to-blue-600 dark:from-neon-green dark:to-neon-blue flex items-center gap-2">
                        <Utensils className="text-green-600 dark:text-neon-green" />
                        Diet Planner
                    </h1>
                </div>

                {/* Search Section */}
                <motion.div
                    initial={{ opacity: 0, y: 20 }}
                    animate={{ opacity: 1, y: 0 }}
                    className="bg-white/50 dark:bg-dark-card/50 backdrop-blur-xl border border-gray-200 dark:border-gray-700 rounded-2xl p-8 mb-8 shadow-lg"
                >
                    <h2 className="text-xl font-semibold mb-4 text-gray-700 dark:text-gray-200">Find a diet plan for your health needs</h2>

                    {/* Preference Toggle */}
                    <div className="flex items-center gap-3 mb-4">
                        <span className={`text-sm font-medium ${!isVegetarian ? 'text-blue-600 dark:text-neon-blue' : 'text-gray-400'}`}>Non-Veg</span>
                        <button
                            onClick={() => setIsVegetarian(!isVegetarian)}
                            className="bg-gray-200 dark:bg-gray-700 w-12 h-6 rounded-full p-1 relative transition-colors duration-300 focus:outline-none"
                            style={{ backgroundColor: isVegetarian ? (document.documentElement.classList.contains('dark') ? '#39ff14' : '#16a34a') : (document.documentElement.classList.contains('dark') ? '#374151' : '#e5e7eb') }}
                        >
                            <div
                                className="bg-white w-4 h-4 rounded-full shadow-md transform transition-transform duration-300"
                                style={{ transform: isVegetarian ? 'translateX(24px)' : 'translateX(0)' }}
                            />
                        </button>
                        <span className={`text-sm font-medium ${isVegetarian ? 'text-green-600 dark:text-neon-green' : 'text-gray-400'}`}>Vegetarian</span>
                    </div>

                    <form onSubmit={handleSearch} className="space-y-6">
                        <div className="flex gap-4">
                            <div className="relative flex-1">
                                <Search className="absolute left-4 top-1/2 -translate-y-1/2 text-gray-400" size={20} />
                                <input
                                    type="text"
                                    value={query}
                                    onChange={(e) => setQuery(e.target.value)}
                                    placeholder="Enter a condition (e.g., Diabetes)... OR select a goal below"
                                    className="w-full bg-white dark:bg-dark-bg/80 border border-gray-200 dark:border-gray-600 rounded-xl py-4 pl-12 pr-4 text-gray-900 dark:text-white focus:outline-none focus:border-green-500 dark:focus:border-neon-green focus:shadow-md dark:focus:shadow-[0_0_15px_rgba(57,255,20,0.3)] transition-all placeholder-gray-400 dark:placeholder-gray-500"
                                />
                            </div>
                            <button
                                type="submit"
                                disabled={loading}
                                className="bg-gradient-to-r from-green-500 to-emerald-600 dark:from-neon-green dark:to-emerald-600 text-white dark:text-black font-bold px-8 rounded-xl hover:shadow-lg dark:hover:shadow-[0_0_20px_rgba(57,255,20,0.5)] transition-all disabled:opacity-50 disabled:cursor-not-allowed"
                            >
                                {loading ? "Searching..." : "Get Plan"}
                            </button>
                        </div>

                        {/* Goal Settings */}
                        <div className="bg-gray-50 dark:bg-dark-bg/40 p-4 rounded-xl border border-gray-200 dark:border-gray-700 space-y-4">
                            <h3 className="text-sm font-semibold text-gray-500 dark:text-gray-400 uppercase tracking-wider">Goal Settings</h3>

                            <div className="flex flex-wrap gap-4">
                                <label className="flex items-center gap-2 px-4 py-2 rounded-lg cursor-pointer border transition-all bg-blue-50 dark:bg-neon-blue/20 border-blue-500 dark:border-neon-blue text-blue-600 dark:text-neon-blue">
                                    <input
                                        type="radio"
                                        name="goalType"
                                        value="health"
                                        checked={true}
                                        readOnly
                                        className="hidden"
                                    />
                                    <span className="capitalize">General Health</span>
                                </label>
                            </div>
                        </div>
                    </form>

                    {/* Suggestions */}
                    {!plan && !error && (
                        <div className="mt-6">
                            <p className="text-sm text-gray-500 dark:text-gray-400 mb-2">Try searching for:</p>
                            <div className="flex flex-wrap gap-2">
                                {["Diabetes", "Hypertension", "Iron Deficiency", "GERD", "High Cholesterol", "Vitamin D Deficiency"].map(tag => (
                                    <button
                                        key={tag}
                                        onClick={() => { setQuery(tag); }}
                                        className="px-3 py-1 bg-white dark:bg-white/5 border border-gray-200 dark:border-gray-700 rounded-full text-xs hover:border-green-500 dark:hover:border-neon-green hover:text-green-600 dark:hover:text-neon-green text-gray-600 dark:text-gray-300 transition-colors"
                                    >
                                        {tag}
                                    </button>
                                ))}
                            </div>
                        </div>
                    )}
                </motion.div>

                {/* Results Section */}
                <AnimatePresence mode="wait">
                    {error && (
                        <motion.div
                            initial={{ opacity: 0, y: 10 }}
                            animate={{ opacity: 1, y: 0 }}
                            exit={{ opacity: 0, y: -10 }}
                            className="bg-red-500/10 border border-red-500/50 rounded-xl p-6 text-red-200 flex items-start gap-3"
                        >
                            <AlertCircle className="shrink-0 mt-1" />
                            <div>
                                <p className="font-semibold">{error}</p>
                                {availableConditions.length > 0 && (
                                    <div className="mt-3">
                                        <p className="text-sm opacity-80 mb-2">Available plans:</p>
                                        <div className="flex flex-wrap gap-2">
                                            {availableConditions.map(c => (
                                                <span key={c} className="px-2 py-1 bg-red-500/20 rounded text-xs">{c}</span>
                                            ))}
                                        </div>
                                    </div>
                                )}
                            </div>
                        </motion.div>
                    )}

                    {plan && (
                        <motion.div
                            initial={{ opacity: 0, scale: 0.95 }}
                            animate={{ opacity: 1, scale: 1 }}
                            exit={{ opacity: 0, scale: 0.95 }}
                            className="space-y-6"
                        >
                            <div className="bg-white/80 dark:bg-dark-card/80 backdrop-blur-xl border border-green-200 dark:border-neon-green/30 rounded-2xl p-8 shadow-lg dark:shadow-[0_0_30px_rgba(57,255,20,0.1)]">
                                <div className="flex items-center gap-3 mb-6 border-b border-gray-200 dark:border-gray-700 pb-4">
                                    <ChefHat className="text-green-600 dark:text-neon-green" size={32} />
                                    <div>
                                        <h2 className="text-2xl font-bold text-gray-900 dark:text-white">{plan.name}</h2>
                                        <p className="text-green-600 dark:text-neon-green font-medium">Focus: {plan.focus}</p>
                                        {plan.weight_guideline && (
                                            <p className="text-blue-600 dark:text-blue-300 text-sm mt-1">
                                                <span className="font-semibold text-blue-700 dark:text-blue-400">Goal:</span> {plan.weight_guideline}
                                            </p>
                                        )}
                                    </div>
                                </div>

                                {plan.warning && (
                                    <div className="bg-red-50 dark:bg-red-500/10 border border-red-200 dark:border-red-500/50 p-4 rounded-xl mb-6 flex items-start gap-3">
                                        <AlertCircle className="text-red-500 dark:text-red-400 shrink-0 mt-1" />
                                        <div>
                                            <h4 className="font-bold text-red-700 dark:text-red-300">Medical Warning</h4>
                                            <p className="text-red-600 dark:text-red-200 text-sm">{plan.warning}</p>
                                        </div>
                                    </div>
                                )}

                                <div className="grid md:grid-cols-2 gap-8">
                                    {/* Allowed Foods */}
                                    <div className="bg-green-50 dark:bg-green-500/5 rounded-xl p-6 border border-green-200 dark:border-green-500/20">
                                        <h3 className="text-lg font-bold text-green-700 dark:text-green-400 mb-4 flex items-center gap-2">
                                            <Check size={20} /> Recommended Foods
                                        </h3>
                                        <ul className="space-y-2">
                                            {plan.allowed_foods.map((food, idx) => (
                                                <li key={idx} className="flex items-start gap-2 text-gray-700 dark:text-gray-300">
                                                    <span className="w-1.5 h-1.5 bg-green-500 rounded-full mt-2 shrink-0" />
                                                    {food}
                                                </li>
                                            ))}
                                        </ul>
                                    </div>

                                    {/* Avoid Foods */}
                                    <div className="bg-red-50 dark:bg-red-500/5 rounded-xl p-6 border border-red-200 dark:border-red-500/20">
                                        <h3 className="text-lg font-bold text-red-600 dark:text-red-400 mb-4 flex items-center gap-2">
                                            <X size={20} /> Foods to Limit/Avoid
                                        </h3>
                                        <ul className="space-y-2">
                                            {plan.avoid_foods.map((food, idx) => (
                                                <li key={idx} className="flex items-start gap-2 text-gray-700 dark:text-gray-300">
                                                    <span className="w-1.5 h-1.5 bg-red-500 rounded-full mt-2 shrink-0" />
                                                    {food}
                                                </li>
                                            ))}
                                        </ul>
                                    </div>
                                </div>

                                {/* Meal Plan */}
                                <div className="mt-8">
                                    <h3 className="text-xl font-bold text-gray-900 dark:text-white mb-4">Sample Meal Plan</h3>
                                    <div className="grid md:grid-cols-3 gap-4">
                                        {Object.entries(plan.meal_plan)
                                            .sort(([a], [b]) => {
                                                const order = ['early_morning', 'breakfast', 'mid_morning', 'lunch', 'evening_snack', 'dinner', 'bedtime'];
                                                const idxA = order.indexOf(a);
                                                const idxB = order.indexOf(b);
                                                return (idxA === -1 ? 99 : idxA) - (idxB === -1 ? 99 : idxB);
                                            })
                                            .map(([meal, desc]) => (
                                                <div key={meal} className="bg-white dark:bg-gray-800/50 p-4 rounded-xl border border-gray-200 dark:border-gray-700 shadow-sm dark:shadow-none">
                                                    <h4 className="text-blue-600 dark:text-neon-blue font-bold capitalize mb-2">{meal.replace(/_/g, ' ')}</h4>
                                                    <p className="text-gray-600 dark:text-gray-300 text-sm">{desc}</p>
                                                </div>
                                            ))}
                                    </div>
                                </div>

                                {/* Tips */}
                                <div className="mt-8 bg-blue-50 dark:bg-blue-500/10 p-6 rounded-xl border border-blue-200 dark:border-blue-500/20">
                                    <h3 className="text-lg font-bold text-blue-700 dark:text-blue-400 mb-3">Dietary Tips</h3>
                                    <ul className="grid md:grid-cols-2 gap-2">
                                        {plan.tips.map((tip, idx) => (
                                            <li key={idx} className="flex items-start gap-2 text-gray-700 dark:text-gray-300 text-sm">
                                                <ArrowLeft size={16} className="rotate-180 text-blue-500 dark:text-blue-400 mt-0.5 shrink-0" />
                                                {tip}
                                            </li>
                                        ))}
                                    </ul>
                                </div>
                            </div>
                        </motion.div>
                    )}
                </AnimatePresence>
            </div>
        </div>
    );
};

export default DietPlan;
