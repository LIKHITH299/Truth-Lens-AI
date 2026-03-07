import React, { useState } from 'react';
import NewsInput from '../components/NewsInput';
import ResultCard from '../components/ResultCard';
import Loader from '../components/Loader';
import { predictNews } from '../services/api';

const Home = () => {
    const [isLoading, setIsLoading] = useState(false);
    const [result, setResult] = useState(null);
    const [error, setError] = useState(null);

    const handleVerify = async (text) => {
        setIsLoading(true);
        setError(null);
        setResult(null);

        try {
            const data = await predictNews(text);
            setResult(data);
        } catch (err) {
            setError(err.message || 'Verification failed. Please try again.');
        } finally {
            setIsLoading(false);
        }
    };

    return (
        <div className="w-full max-w-3xl mx-auto px-6 py-16 flex flex-col items-center">
            <div className="text-center mb-12">
                <h1 className="text-4xl md:text-5xl font-extrabold text-white mb-4 tracking-tight">
                    Verify the <span className="text-gradient">Truth</span>
                </h1>
                <p className="text-slate-400 text-lg max-w-xl mx-auto">
                    Paste any news article or claim below to instantly detect whether it is Real or Fake using our advanced ML engine.
                </p>
            </div>

            <div className="w-full glass p-8 rounded-2xl shadow-2xl">
                <NewsInput onSubmit={handleVerify} isLoading={isLoading} />
                
                {isLoading && <Loader />}
                
                {(result || error) && !isLoading && (
                    <ResultCard result={result} error={error} />
                )}
            </div>
        </div>
    );
};

export default Home;
