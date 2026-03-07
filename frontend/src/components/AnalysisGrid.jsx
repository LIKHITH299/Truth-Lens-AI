import React from 'react';
import { motion } from 'framer-motion';
import { Globe, Scale, MessageSquare, BarChart3, Fingerprint } from 'lucide-react';

const AnalysisGrid = ({ analysis }) => {
    if (!analysis) return null;

    const cards = [
        {
            title: 'Language',
            value: analysis.language || 'English',
            icon: <Globe size={18} className="text-cyan-400" />,
            desc: 'Source region detection'
        },
        {
            title: 'Sentiment',
            value: 'Neutral-Pos',
            icon: <MessageSquare size={18} className="text-purple-400" />,
            desc: 'Tone analysis result'
        },
        {
            title: 'Word Count',
            value: analysis.word_count || 0,
            icon: <BarChart3 size={18} className="text-blue-400" />,
            desc: 'Article density score'
        },
        {
            title: 'Claim Density',
            value: 'Medium',
            icon: <Fingerprint size={18} className="text-orange-400" />,
            desc: 'Verifiable statements'
        }
    ];

    return (
        <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mt-8">
            {cards.map((card, idx) => (
                <motion.div
                    key={idx}
                    initial={{ opacity: 0, scale: 0.9 }}
                    animate={{ opacity: 1, scale: 1 }}
                    transition={{ delay: 0.5 + idx * 0.1 }}
                    whileHover={{ y: -5 }}
                    className="p-5 rounded-2xl glass-card flex flex-col gap-3"
                >
                    <div className="p-2 w-fit rounded-lg bg-white/5 border border-white/5">
                        {card.icon}
                    </div>
                    <div>
                        <h4 className="text-[10px] font-black text-slate-500 uppercase tracking-widest">{card.title}</h4>
                        <p className="text-lg font-bold text-white tracking-tight">{card.value}</p>
                        <p className="text-[10px] text-slate-500 mt-1">{card.desc}</p>
                    </div>
                </motion.div>
            ))}
        </div>
    );
};

export default AnalysisGrid;
