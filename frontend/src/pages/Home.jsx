import React from 'react';
import { ShieldCheck, Zap, BarChart3, ArrowRight } from 'lucide-react';

const Home = ({ onStart }) => {
    return (
        <div className="pt-32 pb-20 px-6">
            <div className="max-w-7xl mx-auto">
                <div className="text-center mb-16">
                    <h1 className="text-6xl font-extrabold text-white mb-6 leading-tight">
                        Verify the <span className="text-gradient">Truth</span> in <br />
                        an Era of Information.
                    </h1>
                    <p className="text-xl text-gray-400 max-w-2xl mx-auto mb-10">
                        Advanced AI-powered fake news detection system. Verify any news content with
                        high confidence and stop the spread of misinformation.
                    </p>
                    <button
                        onClick={onStart}
                        className="group flex items-center gap-3 bg-primary-600 hover:bg-primary-500 text-white px-8 py-4 rounded-2xl text-lg font-semibold transition-all hover:scale-105"
                    >
                        Start Verifying Now
                        <ArrowRight className="w-5 h-5 group-hover:translate-x-1 transition-transform" />
                    </button>
                </div>

                <div className="grid grid-cols-1 md:grid-cols-3 gap-8 mt-20">
                    {[
                        {
                            icon: ShieldCheck,
                            title: "AI Powered",
                            desc: "State-of-the-art machine learning models trained on millions of data points."
                        },
                        {
                            icon: Zap,
                            title: "Real-time Analysis",
                            desc: "Get instant results with detailed confidence scores and reasoning."
                        },
                        {
                            icon: BarChart3,
                            title: "History tracking",
                            desc: "Keep track of all your verifications and monitor trends over time."
                        }
                    ].map((feature, i) => (
                        <div key={i} className="glass-card p-8 hover:bg-white/5 transition-colors group">
                            <div className="bg-primary-900/30 w-12 h-12 rounded-xl flex items-center justify-center mb-6 group-hover:scale-110 transition-transform">
                                <feature.icon className="w-6 h-6 text-primary-400" />
                            </div>
                            <h3 className="text-xl font-bold text-white mb-3">{feature.title}</h3>
                            <p className="text-gray-400 leading-relaxed">{feature.desc}</p>
                        </div>
                    ))}
                </div>
            </div>
        </div>
    );
};

export default Home;
