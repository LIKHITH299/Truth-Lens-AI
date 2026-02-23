import React, { useState } from 'react';
import { Search, Loader2, AlertCircle, CheckCircle2, TrendingUp } from 'lucide-react';
import { predictNews } from '../services/api';

const Detection = ({ onSaveResult }) => {
    const [text, setText] = useState('');
    const [loading, setLoading] = useState(false);
    const [result, setResult] = useState(null);
    const [error, setError] = useState(null);

    const handlePredict = async () => {
        if (!text.trim()) return;

        setLoading(true);
        setResult(null);
        setError(null);

        try {
            const data = await predictNews(text);
            setResult(data);
            if (onSaveResult) {
                onSaveResult({
                    text: text.substring(0, 100) + (text.length > 100 ? '...' : ''),
                    prediction: data.prediction,
                    confidence: data.confidence,
                    timestamp: new Date().toISOString()
                });
            }
        } catch (err) {
            setError(err.message);
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="pt-32 pb-20 px-6">
            <div className="max-w-4xl mx-auto">
                <div className="glass-card p-8 mb-8">
                    <h2 className="text-2xl font-bold text-white mb-6">Verify News Content</h2>
                    <textarea
                        value={text}
                        onChange={(e) => setText(e.target.value)}
                        placeholder="Paste the news text or headline here..."
                        className="w-full h-64 bg-white/5 border border-white/10 rounded-2xl p-6 text-white placeholder-gray-500 focus:outline-none focus:ring-2 focus:ring-primary-500 transition-all resize-none mb-6"
                    />
                    <div className="flex justify-between items-center">
                        <p className="text-gray-500 text-sm">
                            {text.length} characters entered
                        </p>
                        <button
                            onClick={handlePredict}
                            disabled={loading || !text.trim()}
                            className="flex items-center gap-2 bg-primary-600 hover:bg-primary-500 disabled:opacity-50 disabled:cursor-not-allowed text-white px-8 py-3 rounded-xl font-bold transition-all"
                        >
                            {loading ? <Loader2 className="w-5 h-5 animate-spin" /> : <Search className="w-5 h-5" />}
                            {loading ? 'Analyzing...' : 'Predict News'}
                        </button>
                    </div>
                </div>

                {error && (
                    <div className="bg-red-500/10 border border-red-500/20 text-red-400 p-4 rounded-xl flex items-center gap-3 animate-in fade-in slide-in-from-top-4">
                        <AlertCircle className="w-5 h-5" />
                        <p>{error}</p>
                    </div>
                )}

                {result && (
                    <div className="animate-in zoom-in-95 duration-300">
                        <div className={`glass-card p-8 border-l-8 ${result.prediction === 'Real' ? 'border-l-emerald-500' : 'border-l-red-500'
                            }`}>
                            <div className="flex items-start justify-between mb-8">
                                <div>
                                    <h3 className="text-sm font-medium text-gray-400 uppercase tracking-wider mb-1">
                                        Analysis Result
                                    </h3>
                                    <div className="flex items-center gap-3">
                                        <span className={`text-4xl font-black ${result.prediction === 'Real' ? 'text-emerald-400' : 'text-red-400'
                                            }`}>
                                            {result.prediction.toUpperCase()}
                                        </span>
                                        {result.prediction === 'Real' ? (
                                            <CheckCircle2 className="w-8 h-8 text-emerald-500" />
                                        ) : (
                                            <AlertCircle className="w-8 h-8 text-red-500" />
                                        )}
                                    </div>
                                </div>
                                <div className="text-right">
                                    <h3 className="text-sm font-medium text-gray-400 uppercase tracking-wider mb-1">
                                        Confidence
                                    </h3>
                                    <div className="flex items-center gap-2 text-2xl font-bold text-white">
                                        <TrendingUp className="w-6 h-6 text-primary-400" />
                                        {(result.confidence * 100).toFixed(2)}%
                                    </div>
                                </div>
                            </div>

                            <div className="relative h-4 bg-white/5 rounded-full overflow-hidden">
                                <div
                                    className={`absolute top-0 left-0 h-full transition-all duration-1000 ease-out ${result.prediction === 'Real' ? 'bg-emerald-500' : 'bg-red-500'
                                        }`}
                                    style={{ width: `${result.confidence * 100}%` }}
                                />
                            </div>

                            <p className="mt-6 text-gray-400 leading-relaxed italic">
                                {result.prediction === 'Real'
                                    ? "Our AI analysis suggests this content exhibits patterns consistent with verified journalistic standards."
                                    : "Caution: This content shows multiple markers typically associated with fabricated or misleading information."}
                            </p>
                        </div>
                    </div>
                )}
            </div>
        </div>
    );
};

export default Detection;
