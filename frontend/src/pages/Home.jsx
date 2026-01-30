import React, { useRef, useState } from 'react';
import { motion, useMotionTemplate, useMotionValue, useSpring } from 'framer-motion';
import { MessageCircle, Activity, ShieldCheck, Heart, Globe, Stethoscope, Utensils } from 'lucide-react';
import { Link, useNavigate } from 'react-router-dom';
import RobotNeutral from '../assets/robot_neutral.png';
import RobotSmile from '../assets/robot_pink_wave_v2.png';
import NeonMicroscope from '../assets/neon_microscope.jpg';
import NeonCaduceus from '../assets/neon_caduceus.jpg';
import NeonStethoscope from '../assets/neon_stethoscope.jpg';
import NeonCross from '../assets/neon_cross.jpg';
import ConstellationEffect from '../components/ConstellationEffect';


const HALF_ROTATION_RANGE = 15 / 2;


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




const Robot3D = () => {
    const [isHovered, setIsHovered] = useState(false);
    const navigate = useNavigate();

    return (
        <motion.div
            onMouseEnter={() => setIsHovered(true)}
            onMouseLeave={() => setIsHovered(false)}
            onClick={() => navigate('/chat')}
            whileTap={{ scale: 0.95 }}
            className="relative w-full max-w-md mx-auto aspect-square flex items-center justify-center cursor-pointer group"
        >
            <div
                className="relative z-10 w-full h-full flex items-center justify-center p-8"
            >
                {/* Robot Images - Opaque on Black Background */}
                <motion.div
                    className="relative w-full h-full"
                    animate={{ y: [0, -15, 0] }}
                    transition={{
                        duration: 3,
                        repeat: Infinity,
                        ease: "easeInOut"
                    }}
                >
                    <motion.img
                        src={RobotNeutral}
                        alt="Robot Neutral"
                        className="absolute inset-0 w-full h-full object-contain"
                        initial={{ opacity: 1 }}
                        animate={{ opacity: isHovered ? 0 : 1 }}
                        transition={{ duration: 0.2 }}
                    />
                    <motion.img
                        src={RobotSmile}
                        alt="Robot Smile"
                        className="absolute inset-0 w-full h-full object-contain"
                        initial={{ opacity: 0 }}
                        animate={{ opacity: isHovered ? 1 : 0 }}
                        transition={{ duration: 0.2 }}
                    />

                    {/* Namastey Cloud Bubble */}
                    <motion.div
                        className="absolute -top-6 -right-10 bg-white text-black px-8 py-4 rounded-[2.5rem] font-bold text-xl shadow-[0_0_30px_rgba(255,0,255,0.6),0_0_60px_rgba(255,0,255,0.3)] border-4 border-neon-pink z-20 pointer-events-none"
                        style={{
                            borderRadius: "40px 40px 40px 5px", // Larger cloud-like shape
                        }}
                        initial={{ opacity: 0, scale: 0, x: -10, y: 10 }}
                        animate={{
                            opacity: isHovered ? 1 : 0,
                            scale: isHovered ? [1, 1.05, 1] : 0, // Pulsing effect
                            x: isHovered ? 25 : -10,
                            y: isHovered ? -25 : 10,
                            boxShadow: isHovered
                                ? ["0 0 30px rgba(255,0,255,0.6)", "0 0 50px rgba(255,0,255,0.9)", "0 0 30px rgba(255,0,255,0.6)"]
                                : "0 0 30px rgba(255,0,255,0.6)"
                        }}
                        transition={{
                            opacity: { duration: 0.3 },
                            scale: { duration: 0.3 },
                            x: { duration: 0.3 },
                            y: { duration: 0.3 },
                            boxShadow: { duration: 2, repeat: Infinity, ease: "easeInOut" },
                            default: { type: "spring", bounce: 0.6 }
                        }}
                    >
                        Namaste! How can I help you today? 🙏
                    </motion.div>
                </motion.div>
            </div>
        </motion.div>
    );
};



const FeatureCard = ({ icon, title, description, delay, color }) => (
    <motion.div
        initial={{ opacity: 0, y: 20 }}
        whileInView={{ opacity: 1, y: 0 }}
        viewport={{ once: true }}
        whileHover={{
            scale: 1.05,
            boxShadow: `0 0 30px rgba(var(--color-neon-${color}), 0.3)`,
            borderColor: `rgba(var(--color-neon-${color}), 0.8)`
        }}
        animate={{
            y: [0, -10, 0],
        }}
        transition={{
            opacity: { delay, duration: 0.5 },
            y: {
                duration: 2 + Math.random(),
                repeat: Infinity,
                ease: "easeInOut",
                delay: Math.random()
            }
        }}
        className={`card group bg-white/40 dark:bg-dark-surface/40 backdrop-blur-md border border-gray-200 dark:border-gray-800 relative overflow-hidden`}
        style={{
            "--color-neon-blue": "0, 243, 255",
            "--color-neon-green": "57, 255, 20",
            "--color-neon-pink": "255, 0, 255",
        }}
    >
        <div className={`absolute inset-0 opacity-0 group-hover:opacity-10 transition-opacity duration-500 bg-gradient-to-br from-neon-${color} to-transparent`}></div>

        <motion.div
            whileHover={{ rotate: 360, scale: 1.2 }}
            transition={{ duration: 0.5 }}
            className={`w-14 h-14 rounded-full flex items-center justify-center mb-4 bg-gray-50 dark:bg-dark-card border border-gray-200 dark:border-gray-700 group-hover:border-neon-${color} group-hover:shadow-[0_0_15px_rgba(var(--color-neon-${color}),0.5)] transition-all`}
        >
            {icon}
        </motion.div>

        <h3 className={`text-xl font-bold text-gray-900 dark:text-white mb-2 transition-colors group-hover:text-blue-600 dark:group-hover:text-neon-${color} dark:group-hover:drop-shadow-[0_0_8px_rgba(var(--color-neon-${color}),0.5)]`}>
            {title}
        </h3>

        <p className="text-gray-600 dark:text-gray-400 group-hover:text-gray-800 dark:group-hover:text-gray-300 transition-colors relative z-10">
            {description}
        </p>
    </motion.div>
);

const Home = () => {
    const isLoggedIn = !!localStorage.getItem('user_email');
    return (
        <div className="bg-gray-50 dark:bg-dark-bg min-h-screen text-gray-900 dark:text-white overflow-hidden relative selection:bg-neon-pink/30 transition-colors duration-300">
            {/* Background Grid/Glow */}
            <div className="absolute inset-0 bg-[linear-gradient(to_right,#e5e7eb_1px,transparent_1px),linear-gradient(to_bottom,#e5e7eb_1px,transparent_1px)] dark:bg-[linear-gradient(to_right,#4f4f4f2e_1px,transparent_1px),linear-gradient(to_bottom,#4f4f4f2e_1px,transparent_1px)] bg-[size:14px_24px] [mask-image:radial-gradient(ellipse_60%_50%_at_50%_0%,#000_70%,transparent_100%)]"></div>

            {/* Global Background Effects */}
            <BackgroundEffects />

            {/* Medical Particles Animation - Replaced with Wave */}
            {/* <MedicalParticles /> */}
            <ConstellationEffect />

            {/* Navbar - Improved Visibility */}
            <nav className="sticky top-0 z-50 w-full bg-white/80 dark:bg-black/80 backdrop-blur-md border-b border-gray-200 dark:border-white/10 shadow-sm dark:shadow-[0_4px_30px_rgba(0,0,0,0.5)] transition-all duration-300">
                <div className="max-w-7xl mx-auto px-6 py-4 flex justify-between items-center">
                    <div className="flex items-center gap-2 text-blue-600 dark:text-neon-blue font-bold text-2xl tracking-wider">
                        <Heart className="fill-blue-500 text-blue-500 dark:fill-neon-pink dark:text-neon-pink drop-shadow-[0_0_8px_rgba(59,130,246,0.5)] dark:drop-shadow-[0_0_8px_rgba(255,0,255,0.8)]" />
                        <motion.span
                            animate={{ scale: [1, 1.05, 1] }}
                            transition={{ duration: 1.5, repeat: Infinity, ease: "easeInOut" }}
                            className="bg-clip-text text-transparent bg-gradient-to-r from-blue-600 to-purple-600 dark:from-neon-blue dark:to-neon-pink drop-shadow-sm dark:drop-shadow-[0_0_5px_rgba(0,243,255,0.5)] cursor-pointer hover:drop-shadow-md dark:hover:drop-shadow-[0_0_15px_rgba(255,0,255,1)] transition-all"
                        >
                            SWASTH AI
                        </motion.span>
                    </div>
                    {isLoggedIn ? (
                        <Link to="/profile" className="px-6 py-2 border border-blue-200 dark:border-neon-blue/50 text-blue-600 dark:text-neon-blue rounded-full hover:bg-blue-50 dark:hover:bg-neon-blue/10 font-semibold transition-all hover:shadow-[0_0_15px_rgba(59,130,246,0.3)] dark:hover:shadow-[0_0_15px_rgba(0,243,255,0.3)]">
                            My Profile
                        </Link>
                    ) : (
                        <Link to="/login" className="px-6 py-2 border border-blue-200 dark:border-neon-blue/50 text-blue-600 dark:text-neon-blue rounded-full hover:bg-blue-50 dark:hover:bg-neon-blue/10 font-semibold transition-all hover:shadow-[0_0_15px_rgba(59,130,246,0.3)] dark:hover:shadow-[0_0_15px_rgba(0,243,255,0.3)]">
                            Login
                        </Link>
                    )}
                </div>
            </nav>

            {/* Hero Section */}
            <main className="max-w-7xl mx-auto px-6 py-12 md:py-20 flex flex-col md:flex-row items-center gap-12 relative z-10">
                <motion.div
                    initial={{ opacity: 0, x: -50 }}
                    animate={{ opacity: 1, x: 0 }}
                    transition={{ duration: 0.8 }}
                    className="flex-1 space-y-6"
                >

                    <h1 className="text-5xl md:text-7xl font-extrabold text-gray-900 dark:text-white leading-tight">
                        Your <motion.span
                            whileHover={{ scale: 1.1 }}
                            whileTap={{ scale: 0.95 }}
                            className="inline-block text-6xl md:text-8xl transition-colors duration-300 text-blue-600 dark:hover:text-neon-pink dark:hover:drop-shadow-[0_0_15px_rgba(255,0,255,0.8)] cursor-pointer mx-2"
                        >SWASTH</motion.span> AI
                    </h1>
                    <p className="text-lg text-gray-600 dark:text-gray-400 max-w-lg leading-relaxed space-y-1">
                        <motion.span
                            whileHover={{ textShadow: "0 0 8px rgba(0, 243, 255, 0.5)", color: "#00bcd4" }}
                            className="inline-block transition-colors duration-300 cursor-pointer"
                        >
                            Navigate your health journey with <span className="text-blue-500 dark:text-neon-blue font-bold">AI</span>.
                        </motion.span>
                        <br />
                        <motion.span
                            whileHover={{ scale: 1.02, textShadow: "0 0 10px rgba(255, 0, 255, 0.6)", color: "#d946ef" }}
                            className="inline-block transition-all duration-300 cursor-pointer font-medium"
                        >
                            The empathetic intelligence you trust.
                        </motion.span>
                    </p>
                    <div className="flex gap-4 pt-4">
                        <Link to="/chat" className="btn-primary flex items-center gap-2 shadow-lg dark:shadow-[0_0_20px_rgba(0,243,255,0.4)]">
                            <MessageCircle size={20} />
                            Start Chat
                        </Link>
                        <Link to="/symptom-checker" className="px-6 py-3 bg-white dark:bg-dark-card text-gray-800 dark:text-white border border-gray-200 dark:border-gray-700 rounded-full font-semibold shadow-sm hover:border-green-500 dark:hover:border-neon-green hover:text-green-600 dark:hover:text-neon-green hover:shadow-lg dark:hover:shadow-[0_0_15px_rgba(57,255,20,0.3)] transition-all flex items-center gap-2">
                            <Activity size={20} />
                            Check Symptoms
                        </Link>
                        <Link to="/diet-plan" className="px-6 py-3 bg-white dark:bg-dark-card text-gray-800 dark:text-white border border-gray-200 dark:border-gray-700 rounded-full font-semibold shadow-sm hover:border-blue-400 hover:text-blue-500 hover:shadow-lg dark:hover:shadow-[0_0_15px_rgba(59,130,246,0.3)] transition-all flex items-center gap-2">
                            <Utensils size={20} />
                            Diet Plan
                        </Link>

                    </div>
                </motion.div>

                <motion.div
                    initial={{ opacity: 0, scale: 0.9 }}
                    animate={{ opacity: 1, scale: 1 }}
                    transition={{ duration: 0.8, delay: 0.2 }}
                    className="flex-1 relative perspective-[1000px]"
                >
                    {/* Holographic Robot Component */}
                    <Robot3D />
                </motion.div>
            </main>

            {/* Features Section */}
            <section className="py-20 relative">
                <div className="max-w-7xl mx-auto px-6 relative z-10">
                    <div className="grid md:grid-cols-3 gap-8">
                        <FeatureCard
                            icon={<Stethoscope className="text-blue-500 dark:text-neon-blue" size={32} />}
                            title="Reliable Medical Guidance"
                            description="Provides accurate, evidence-based health information to help users make informed decisions with confidence."
                            delay={0.1}
                            color="blue"
                        />
                        <FeatureCard
                            icon={<Globe className="text-green-500 dark:text-neon-green" size={32} />}
                            title="Simple & Accessible Interface"
                            description="Offers a user-friendly design that ensures easy access anytime, anywhere, across all devices."
                            delay={0.2}
                            color="green"
                        />
                        <FeatureCard
                            icon={<Activity className="text-pink-500 dark:text-neon-pink" size={32} />}
                            title="Symptom Awareness & Self-Care Support"
                            description="Helps users understand symptoms early and guides them with basic self-care practices for better health management."
                            delay={0.3}
                            color="pink"
                        />
                    </div>
                </div>
            </section>


        </div>
    );
};

export default Home;
