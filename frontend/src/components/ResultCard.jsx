import React from 'react';
import { motion } from 'framer-motion';
import { ShieldCheck, ShieldAlert, ShieldQuestion, Info, BarChart4 } from 'lucide-react';
import AnalysisGrid from './AnalysisGrid';

const ResultCard = ({ result, error }) => {
    if (error) {
        return (
            <motion.div 
                initial={{ opacity: 0, y: 10 }}
                animate={{ opacity: 1, y: 0 }}
                className="w-full p-6 mt-12 rounded-3xl border border-red-500/20 bg-red-500/5 text-center animate-pulse-slow"
            >
                <div className="flex items-center justify-center gap-2 text-red-400 font-bold mb-1">
                    <ShieldAlert size={20} />
                    <span>Analysis Interrupted</span>
                </div>
                <p className="text-red-300/70 text-sm">{error}</p>
            </motion.div>
        );
    }

    if (!result) return null;

    const labelLower = result.label.toLowerCase();
    const isReal = labelLower.includes('real');
    const isFake = labelLower.includes('fake');
    const isSatire = labelLower.includes('satire');
    const isOpinion = labelLower.includes('opinion');
    
    // Default Suspicious
    let statusLabel = result.label.toUpperCase();
    let Icon = ShieldQuestion;
    let colorClass = "text-blue-400";
    let bgColor = "bg-blue-500/10";
    let barColor = "bg-blue-500";
    let borderColor = "border-blue-500/20";
    let glowColor = "shadow-[0_0_30px_rgba(59,130,246,0.2)]";

    if (isReal) {
        Icon = ShieldCheck;
        colorClass = "text-green-400";
        bgColor = "bg-green-500/10";
        barColor = "bg-green-500";
        borderColor = "border-green-500/20";
        glowColor = "shadow-[0_0_30px_rgba(34,197,94,0.2)]";
    } else if (isFake) {
        Icon = ShieldAlert;
        colorClass = "text-red-400";
        bgColor = "bg-red-500/10";
        barColor = "bg-red-500";
        borderColor = "border-red-500/20";
        glowColor = "shadow-[0_0_30px_rgba(239,68,68,0.2)]";
    } else if (isSatire || isOpinion) {
        Icon = ShieldQuestion;
        colorClass = "text-blue-400";
        bgColor = "bg-blue-500/10";
        barColor = "bg-blue-500";
        borderColor = "border-blue-500/20";
        glowColor = "shadow-[0_0_30px_rgba(37,99,235,0.2)]";
    }

    const confidencePercent = Math.round(result.confidence * 100);

    return (
        <motion.div 
            initial={{ opacity: 0, y: 30 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ type: 'spring', damping: 25, stiffness: 200 }}
            className={`w-full max-w-4xl mx-auto mt-20 p-8 md:p-12 rounded-[3.5rem] glass-morphism border ${borderColor} ${glowColor} relative overflow-hidden`}
        >
            {/* Background Accent */}
            <div className={`absolute top-0 right-0 w-64 h-64 ${bgColor} blur-[120px] -z-10`}></div>

            <div className="flex flex-col items-center gap-10">
                {/* Verdict Badge */}
                <div className="flex flex-col items-center gap-4">
                    <motion.div 
                        initial={{ scale: 0.5, opacity: 0 }}
                        animate={{ scale: 1, opacity: 1 }}
                        transition={{ delay: 0.2, type: 'spring' }}
                        className={`p-6 rounded-[2rem] ${bgColor} border ${borderColor} mb-2 shadow-2xl`}
                    >
                        <Icon size={56} className={colorClass} strokeWidth={2.5} />
                    </motion.div>
                    <div className="text-center">
                        <h2 className={`text-4xl md:text-5xl font-black tracking-tighter mb-1 ${colorClass}`}>
                            {statusLabel}
                        </h2>
                        <p className="text-slate-500 text-xs font-bold uppercase tracking-[0.3em]">Analysis Result</p>
                    </div>
                </div>

                {/* Score Bar Section */}
                <div className="w-full max-w-2xl space-y-6">
                    <div className="flex justify-between items-end px-2">
                        <div className="space-y-1">
                            <span className="text-[10px] font-black text-slate-500 uppercase tracking-widest block">Credibility Scale</span>
                            <div className="flex items-center gap-4 font-black text-xs uppercase tracking-tighter">
                                <span className="text-red-500">Fake</span>
                                <div className="h-px w-24 bg-slate-800"></div>
                                <span className="text-green-500">Real</span>
                            </div>
                        </div>
                        <div className="text-right">
                            <span className="text-4xl font-black text-white tracking-tighter">{confidencePercent}%</span>
                            <span className="text-[10px] font-bold text-slate-500 uppercase tracking-widest block">Confidence Score</span>
                        </div>
                    </div>
                    
                    <div className="relative h-6 w-full bg-slate-900/50 rounded-full border border-white/5 p-1.5 shadow-inner">
                        <motion.div 
                            initial={{ width: 0 }}
                            animate={{ width: `${confidencePercent}%` }}
                            transition={{ duration: 1.5, ease: "easeOut" }}
                            className={`h-full rounded-full ${barColor} shadow-[0_0_15px_rgba(0,0,0,0.3)] relative group`}
                        >
                            <div className="absolute top-0 right-0 h-full w-4 flex items-center justify-end pr-1 opacity-0 group-hover:opacity-100 transition-opacity">
                                <span className="w-1.5 h-1.5 rounded-full bg-white animate-pulse"></span>
                            </div>
                        </motion.div>
                    </div>
                </div>

                {/* AI Explanation / Reasons */}
                {result.reasons && result.reasons.length > 0 && (
                    <div className="w-full space-y-6 border-t border-white/5 pt-10">
                        <div className="flex items-center gap-3 mb-4">
                            <div className={`p-2 rounded-lg ${bgColor}`}>
                                <Info size={16} className={colorClass} />
                            </div>
                            <h4 className="text-xs font-black text-white uppercase tracking-[0.2em]">Intelligence Summary</h4>
                        </div>
                        
                        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                            {result.reasons.map((reason, index) => (
                                <motion.div 
                                    key={index}
                                    initial={{ opacity: 0, x: -10 }}
                                    animate={{ opacity: 1, x: 0 }}
                                    transition={{ delay: 0.4 + index * 0.1 }}
                                    className="flex items-center gap-4 p-5 rounded-2xl bg-white/5 border border-white/5 hover:bg-white/10 transition-colors"
                                >
                                    <div className={`w-2 h-2 rounded-full ${barColor} shadow-[0_0_10px_currentColor]`}></div>
                                    <span className="text-sm font-semibold text-slate-300 leading-snug">{reason}</span>
                                </motion.div>
                            ))}
                        </div>
                    </div>
                )}

                {/* Analysis Cards Grid */}
                <div className="w-full border-t border-white/5 pt-10">
                    <div className="flex items-center gap-3 mb-6">
                        <div className="p-2 rounded-lg bg-white/5">
                            <BarChart4 size={16} className="text-cyan-400" />
                        </div>
                        <h4 className="text-xs font-black text-white uppercase tracking-[0.2em]">Analytical Attributes</h4>
                    </div>
                    <AnalysisGrid analysis={result.analysis} />
                </div>
            </div>
        </motion.div>
    );
};

export default ResultCard;
