import React, { useState } from 'react';
import { motion } from 'framer-motion';
import { Send, Sparkling, FileText, LayoutList } from 'lucide-react';

const HeroSection = ({ onSubmit, isLoading }) => {
    const [text, setText] = useState('');

    const handleSubmit = (e) => {
        e.preventDefault();
        if (text.trim() && !isLoading) {
            onSubmit(text);
        }
    };

    return (
        <div className="w-full flex flex-col items-center py-12 md:py-20 relative px-4">
            {/* Background Glow */}
            <div className="absolute top-0 left-1/2 -translate-x-1/2 w-full max-w-4xl h-96 bg-cyan-500/10 blur-[120px] rounded-full -z-10 animate-pulse-slow"></div>
            
            <motion.div 
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                className="text-center mb-12 space-y-4"
            >
                <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-cyan-500/10 border border-cyan-500/20 text-cyan-500 text-[10px] font-black uppercase tracking-widest mb-2 animate-bounce-slow">
                    <Sparkling size={12} /> Next-Gen Verification
                </div>
                <h1 className="text-5xl md:text-7xl font-black text-white tracking-tighter leading-none">
                    Truth<span className="text-gradient">Lens</span> AI
                </h1>
                <p className="text-slate-400 text-lg md:text-xl max-w-2xl mx-auto font-medium leading-relaxed">
                    Unmask misinformation with high-precision neural analysis. Verify claims, detect satire, and analyze sentiment in seconds.
                </p>
            </motion.div>

            <motion.div 
                initial={{ opacity: 0, scale: 0.95 }}
                animate={{ opacity: 1, scale: 1 }}
                transition={{ delay: 0.2 }}
                className="w-full max-w-3xl glass-morphism rounded-[2.5rem] p-4 shadow-2xl relative overflow-hidden group"
            >
                {/* Glow Border Effect */}
                <div className="absolute inset-0 bg-gradient-to-r from-cyan-500/10 via-purple-500/10 to-blue-500/10 opacity-0 group-hover:opacity-100 transition-opacity duration-1000 -z-10"></div>
                
                <form onSubmit={handleSubmit} className="relative flex flex-col gap-3">
                    <div className="relative">
                        <div className="absolute top-4 left-5 text-slate-500 group-focus-within:text-cyan-400 transition-colors">
                            <FileText size={24} />
                        </div>
                        <textarea
                            value={text}
                            onChange={(e) => setText(e.target.value)}
                            placeholder="Paste a news article or claim to verify..."
                            className="w-full bg-transparent border-none focus:ring-0 text-slate-100 placeholder:text-slate-600 text-lg md:text-xl min-h-[160px] max-h-[400px] pl-16 pr-6 pt-4 pb-12 resize-none scrollbar-hide"
                        />
                    </div>

                    <div className="flex items-center justify-between px-4 pb-2">
                        <div className="flex gap-2">
                            <div className="p-2 rounded-xl bg-slate-800/40 text-slate-500 hover:text-slate-300 transition-colors cursor-pointer">
                                <LayoutList size={20} />
                            </div>
                        </div>
                        <button
                            type="submit"
                            disabled={isLoading || !text.trim()}
                            className={`btn-primary flex items-center gap-3 px-8 py-4 disabled:opacity-50 disabled:scale-100 ${isLoading ? 'animate-pulse' : ''}`}
                        >
                            {isLoading ? (
                                <>Analysing article with AI...</>
                            ) : (
                                <>
                                    <span className="text-sm font-black uppercase tracking-widest">Analyze Article</span>
                                    <Send size={18} className="translate-y-[-1px]" />
                                </>
                            )}
                        </button>
                    </div>
                </form>
            </motion.div>
            
            {/* Quick Suggestions / Info */}
            <motion.div 
                initial={{ opacity: 0 }}
                animate={{ opacity: 1 }}
                transition={{ delay: 0.4 }}
                className="mt-8 flex gap-3 flex-wrap justify-center text-[10px] uppercase font-bold text-slate-500 tracking-widest"
            >
                <span>No history stored on server</span>
                <span className="w-1 h-1 rounded-full bg-slate-700 mt-1.5 px-0.5"></span>
                <span>Language Aware</span>
                <span className="w-1 h-1 rounded-full bg-slate-700 mt-1.5 px-0.5"></span>
                <span>Real-time Sentiment</span>
            </motion.div>
        </div>
    );
};

export default HeroSection;
