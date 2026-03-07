import React, { useEffect, useState } from 'react';
import { motion } from 'framer-motion';
import { TrendingUp, ExternalLink, ShieldCheck, ShieldAlert, ShieldQuestion } from 'lucide-react';
import { axiosInstance } from '../services/api';

const TrendingNews = () => {
    const [news, setNews] = useState([]);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        const fetchTrending = async () => {
            try {
                const response = await axiosInstance.get('/trending-verification');
                setNews(response.data);
            } catch (err) {
                console.error("Failed to fetch trending news", err);
            } finally {
                setLoading(false);
            }
        };
        fetchTrending();
    }, []);

    if (loading) {
        return (
            <div className="w-full mt-20 px-6">
                <div className="h-4 w-48 bg-slate-800 rounded animate-pulse mb-6"></div>
                <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
                    {[1, 2, 3].map(i => (
                        <div key={i} className="h-48 glass-morphism rounded-2xl animate-pulse"></div>
                    ))}
                </div>
            </div>
        );
    }

    return (
        <div className="w-full mt-20 px-6 pb-20">
            <div className="flex items-center justify-between mb-8">
                <h2 className="flex items-center gap-3 text-2xl font-black text-white tracking-tight">
                    <TrendingUp className="text-cyan-500" /> Trending News <span className="text-slate-600 font-medium">Verification</span>
                </h2>
                <div className="h-px flex-1 bg-white/5 mx-8 hidden lg:block"></div>
                <button className="text-[10px] font-bold text-slate-500 uppercase tracking-widest hover:text-white transition-colors">
                    View Intelligence Feed
                </button>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
                {news.map((item, idx) => (
                    <motion.div
                        key={idx}
                        initial={{ opacity: 0, y: 20 }}
                        whileInView={{ opacity: 1, y: 0 }}
                        viewport={{ once: true }}
                        transition={{ delay: idx * 0.1 }}
                        whileHover={{ y: -8 }}
                        className="group p-6 rounded-[2rem] glass-morphism border-white/5 hover:border-cyan-500/30 transition-all cursor-pointer flex flex-col justify-between overflow-hidden"
                    >
                        <div className="relative mb-4">
                            <div className="flex justify-between items-start mb-3">
                                <span className="px-2 py-0.5 rounded-lg bg-white/5 text-[9px] font-black text-slate-400 uppercase tracking-widest border border-white/5">
                                    {item.source}
                                </span>
                                {item.prediction === 'Real' ? (
                                    <ShieldCheck className="text-green-500" size={18} />
                                ) : item.prediction === 'Fake' ? (
                                    <ShieldAlert className="text-red-500" size={18} />
                                ) : (
                                    <ShieldQuestion className="text-blue-500" size={18} />
                                )}
                            </div>
                            <h3 className="text-lg font-bold text-slate-200 leading-tight group-hover:text-white transition-colors line-clamp-3">
                                {item.title}
                            </h3>
                        </div>

                        <div className="flex items-center justify-between pt-4 border-t border-white/5">
                            <div className="flex flex-col">
                                <span className={`text-[10px] font-black uppercase tracking-widest ${
                                    item.prediction === 'Real' ? 'text-green-400' : 
                                    item.prediction === 'Fake' ? 'text-red-400' : 'text-blue-400'
                                }`}>
                                    {item.prediction} Result
                                </span>
                                <span className="text-xs font-mono text-slate-500">Conf: {Math.round(item.confidence * 100)}%</span>
                            </div>
                            <button className="p-3 rounded-full bg-white/5 hover:bg-cyan-500 text-slate-400 hover:text-white transition-all">
                                <ExternalLink size={14} />
                            </button>
                        </div>
                    </motion.div>
                ))}
            </div>
        </div>
    );
};

export default TrendingNews;
