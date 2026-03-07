import React from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { History, TrendingUp, X, Clock, AlertCircle, CheckCircle, ShieldCheck } from 'lucide-react';

const Sidebar = ({ isOpen, setToggle, history = [], onSelectHistory }) => {
    return (
        <AnimatePresence>
            {isOpen && (
                <>
                    {/* Backdrop */}
                    <motion.div
                        initial={{ opacity: 0 }}
                        animate={{ opacity: 1 }}
                        exit={{ opacity: 0 }}
                        onClick={() => setToggle(false)}
                        className="fixed inset-0 bg-black/60 backdrop-blur-sm z-40 lg:hidden"
                    />

                    {/* Sidebar Panel */}
                    <motion.aside
                        initial={{ x: '-100%' }}
                        animate={{ x: 0 }}
                        exit={{ x: '-100%' }}
                        transition={{ type: 'spring', damping: 20, stiffness: 100 }}
                        className="fixed left-0 top-0 h-full w-80 glass-morphism z-50 p-6 flex flex-col gap-8"
                    >
                        <div className="flex justify-between items-center">
                            <div className="flex items-center gap-2">
                                <ShieldCheck className="text-cyan-400" size={24} />
                                <span className="text-xl font-bold text-white uppercase tracking-wider">TruthLens</span>
                            </div>
                            <button onClick={() => setToggle(false)} className="lg:hidden text-slate-400 hover:text-white">
                                <X size={20} />
                            </button>
                        </div>

                        {/* History Section */}
                        <div className="flex-1 overflow-y-auto space-y-6">
                            <div>
                                <h4 className="flex items-center gap-2 text-xs font-bold text-slate-500 uppercase tracking-[0.2em] mb-4">
                                    <History size={14} /> Analysis History
                                </h4>
                                <div className="space-y-3">
                                    {history.length > 0 ? (
                                        history.map((item, idx) => (
                                            <motion.div
                                                key={idx}
                                                whileHover={{ x: 5 }}
                                                onClick={() => onSelectHistory(item)}
                                                className="p-3 rounded-xl bg-white/5 border border-white/5 hover:bg-white/10 cursor-pointer transition-all group"
                                            >
                                                <div className="flex justify-between items-start mb-1">
                                                    <span className="text-sm font-medium text-slate-200 line-clamp-1 group-hover:text-cyan-400 transition-colors">
                                                        {item.title || item.text.substring(0, 30)}
                                                    </span>
                                                </div>
                                                <div className="flex justify-between items-center text-[10px]">
                                                    <div className="flex items-center gap-1 text-slate-500 uppercase">
                                                        <Clock size={10} /> {new Date(item.timestamp).toLocaleDateString()}
                                                    </div>
                                                    <span className={`px-1.5 py-0.5 rounded text-[8px] font-bold ${
                                                        item.label.toLowerCase().includes('real') ? 'bg-green-500/20 text-green-400' : 
                                                        item.label.toLowerCase().includes('fake') ? 'bg-red-500/20 text-red-400' : 'bg-blue-500/20 text-blue-400'
                                                    }`}>
                                                        {item.label}
                                                    </span>
                                                </div>
                                            </motion.div>
                                        ))
                                    ) : (
                                        <p className="text-xs text-slate-600 text-center py-4 italic">No previous analyses.</p>
                                    )}
                                </div>
                            </div>
                        </div>

                        {/* Credits / Stats */}
                        <div className="pt-6 border-t border-white/5">
                            <div className="flex items-center justify-between text-xs text-slate-500">
                                <span>Powered by TruthLens ML</span>
                                <TrendingUp size={14} />
                            </div>
                        </div>
                    </motion.aside>
                </>
            )}
        </AnimatePresence>
    );
};

export default Sidebar;
