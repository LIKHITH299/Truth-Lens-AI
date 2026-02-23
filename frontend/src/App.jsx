import React, { useState, useEffect } from 'react';
import Navbar from './components/Navbar';
import Home from './pages/Home';
import Detection from './pages/Detection';
import History from './pages/History';

function App() {
    const [activePage, setActivePage] = useState('home');
    const [history, setHistory] = useState([]);

    // Load history from localStorage on mount
    useEffect(() => {
        const savedHistory = localStorage.getItem('veri_news_history');
        if (savedHistory) {
            setHistory(JSON.parse(savedHistory));
        }
    }, []);

    // Save history to localStorage whenever it changes
    useEffect(() => {
        localStorage.setItem('veri_news_history', JSON.stringify(history));
    }, [history]);

    const handleSaveResult = (result) => {
        setHistory(prev => [result, ...prev]);
    };

    const handleClearHistory = () => {
        if (window.confirm('Are you sure you want to clear all history?')) {
            setHistory([]);
        }
    };

    return (
        <div className="min-h-screen">
            <Navbar activePage={activePage} setActivePage={setActivePage} />

            <main className="animate-in fade-in duration-500">
                {activePage === 'home' && (
                    <Home onStart={() => setActivePage('detect')} />
                )}

                {activePage === 'detect' && (
                    <Detection onSaveResult={handleSaveResult} />
                )}

                {activePage === 'history' && (
                    <History history={history} onClear={handleClearHistory} />
                )}
            </main>

            {/* Footer */}
            <footer className="py-12 px-6 border-t border-white/10 mt-20">
                <div className="max-w-7xl mx-auto flex flex-col md:flex-row items-center justify-between gap-6">
                    <div className="flex items-center gap-2 grayscale opacity-50">
                        <span className="text-xl font-bold text-white tracking-tight">
                            Veri<span className="text-primary-500">News</span>
                        </span>
                    </div>
                    <p className="text-gray-500 text-sm">
                        © 2024 VeriNews ML Engine. All rights reserved.
                        <span className="mx-2">|</span>
                        Powered by FastAPI & Scikit-Learn
                    </p>
                    <div className="flex gap-6 text-gray-500 text-sm">
                        <a href="#" className="hover:text-white transition-colors">Privacy</a>
                        <a href="#" className="hover:text-white transition-colors">Documentation</a>
                        <a href="#" className="hover:text-white transition-colors">API</a>
                    </div>
                </div>
            </footer>
        </div>
    );
}

export default App;
