import React from 'react';
import { motion } from 'framer-motion';
import { Brain, Cpu, Database, Network } from 'lucide-react';

const About = () => {
    const techItems = [
        { icon: <Brain size={20} className="text-cyan-400" />, title: "Neural Logic", desc: "Machine learning built on Scikit-Learn logic." },
        { icon: <Cpu size={20} className="text-purple-400" />, title: "Pattern Inference", desc: "Tf-Idf Vectorization for linguistic analysis." },
        { icon: <Database size={20} className="text-blue-400" />, title: "Credibility Data", desc: "Hybrid rule-engine with verified heuristics." },
        { icon: <Network size={20} className="text-orange-400" />, title: "Real-time Verification", desc: "FastAPI powered low-latency prediction." }
    ];

    return (
        <div className="w-full flex flex-col items-center">
            <motion.div 
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                className="text-center mb-16"
            >
                <h1 className="text-4xl md:text-5xl font-black text-white mb-6 uppercase tracking-tight">
                    Artificial <span className="text-gradient">Intelligence</span> Intelligence
                </h1>
                <p className="text-slate-400 text-lg max-w-xl mx-auto">
                    TruthLens AI represents a next-gen approach to news verification, combining modular machine learning with rule-based heuristics to identify misinformation.
                </p>
            </motion.div>

            <div className="grid grid-cols-1 md:grid-cols-2 gap-6 w-full">
                {techItems.map((item, idx) => (
                    <motion.div 
                        key={idx}
                        initial={{ opacity: 0, scale: 0.95 }}
                        animate={{ opacity: 1, scale: 1 }}
                        transition={{ delay: idx * 0.1 }}
                        className="p-8 rounded-[2.5rem] glass-morphism flex items-start gap-6 hover:border-cyan-500/30 transition-all border border-white/5"
                    >
                        <div className="p-4 rounded-2xl bg-white/5">
                            {item.icon}
                        </div>
                        <div>
                            <h3 className="text-lg font-bold text-white mb-2">{item.title}</h3>
                            <p className="text-sm text-slate-500 leading-relaxed font-medium">{item.desc}</p>
                        </div>
                    </motion.div>
                ))}
            </div>

            <motion.div 
                initial={{ opacity: 0 }}
                animate={{ opacity: 1 }}
                transition={{ delay: 0.5 }}
                className="mt-16 p-8 rounded-[2rem] bg-cyan-500/5 border border-cyan-500/20 max-w-2xl text-center"
            >
                <p className="text-slate-400 text-sm font-medium leading-relaxed italic">
                    "TruthLens is built to provide transparency in an era of digital noise. Every article analyzed contributes to our understanding of information integrity."
                </p>
            </motion.div>
        </div>
    );
};

export default About;
