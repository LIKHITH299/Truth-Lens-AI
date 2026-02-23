import React from 'react';
import { Clock, ExternalLink, Trash2 } from 'lucide-react';

const History = ({ history, onClear }) => {
    if (history.length === 0) {
        return (
            <div className="pt-32 pb-20 px-6 text-center">
                <div className="max-w-2xl mx-auto glass-card p-12">
                    <Clock className="w-16 h-16 text-gray-600 mx-auto mb-6" />
                    <h2 className="text-2xl font-bold text-white mb-2">No History Yet</h2>
                    <p className="text-gray-400">Your news verifications will appear here once you start analyzing.</p>
                </div>
            </div>
        );
    }

    return (
        <div className="pt-32 pb-20 px-6">
            <div className="max-w-7xl mx-auto">
                <div className="flex items-center justify-between mb-8">
                    <h2 className="text-3xl font-bold text-white">Analysis History</h2>
                    <button
                        onClick={onClear}
                        className="flex items-center gap-2 text-red-500 hover:text-red-400 transition-colors"
                    >
                        <Trash2 className="w-4 h-4" />
                        Clear All
                    </button>
                </div>

                <div className="glass-card overflow-hidden">
                    <table className="w-full text-left">
                        <thead>
                            <tr className="border-b border-white/10 bg-white/5">
                                <th className="px-6 py-4 text-sm font-semibold text-gray-400">Content Preview</th>
                                <th className="px-6 py-4 text-sm font-semibold text-gray-400">Prediction</th>
                                <th className="px-6 py-4 text-sm font-semibold text-gray-400">Confidence</th>
                                <th className="px-6 py-4 text-sm font-semibold text-gray-400">Date</th>
                            </tr>
                        </thead>
                        <tbody className="divide-y divide-white/5">
                            {history.map((item, i) => (
                                <tr key={i} className="hover:bg-white/5 transition-colors group">
                                    <td className="px-6 py-4">
                                        <p className="text-white font-medium line-clamp-1">{item.text}</p>
                                    </td>
                                    <td className="px-6 py-4">
                                        <span className={`px-3 py-1 rounded-full text-xs font-bold uppercase ${item.prediction === 'Real'
                                                ? 'bg-emerald-500/20 text-emerald-400'
                                                : 'bg-red-500/20 text-red-400'
                                            }`}>
                                            {item.prediction}
                                        </span>
                                    </td>
                                    <td className="px-6 py-4 text-white font-mono">
                                        {(item.confidence * 100).toFixed(1)}%
                                    </td>
                                    <td className="px-6 py-4 text-gray-400 text-sm">
                                        {new Date(item.timestamp).toLocaleDateString()}
                                    </td>
                                </tr>
                            ))}
                        </tbody>
                    </table>
                </div>
            </div>
        </div>
    );
};

export default History;
