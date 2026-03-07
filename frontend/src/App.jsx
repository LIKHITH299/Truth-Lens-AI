import React, { useState, useEffect, Suspense, lazy } from 'react';
import Navbar from './components/Navbar';
import Sidebar from './components/Sidebar';
import HeroSection from './components/HeroSection';
import TrendingNews from './components/TrendingNews';
import Loader from './components/Loader';
import { predictNews } from './services/api';
import { AnimatePresence, motion } from 'framer-motion';

// Lazy load About page
const About = lazy(() => import('./pages/About'));

const App = () => {
  const [sidebarOpen, setSidebarOpen] = useState(false);
  const [activePage, setActivePage] = useState('home');
  const [isLoading, setIsLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);
  const [history, setHistory] = useState(() => {
    const saved = localStorage.getItem('analysis_history');
    return saved ? JSON.parse(saved) : [];
  });

  const ResultCard = lazy(() => import('./components/ResultCard'));

  useEffect(() => {
    localStorage.setItem('analysis_history', JSON.stringify(history));
  }, [history]);

  const handleVerify = async (text) => {
    setIsLoading(true);
    setError(null);
    setResult(null);

    // Scroll to results after a slight delay
    setTimeout(() => {
        window.scrollTo({ top: 400, behavior: 'smooth' });
    }, 100);

    try {
      const data = await predictNews(text);
      setResult(data);
      
      // Update history
      const newEntry = {
        ...data,
        text,
        title: text.length > 50 ? text.substring(0, 50) + "..." : text,
        timestamp: new Date().toISOString()
      };
      setHistory(prev => [newEntry, ...prev.slice(0, 19)]); // Keep last 20
    } catch (err) {
      setError(err.message || 'Intelligence engine encountered an error.');
    } finally {
      setIsLoading(false);
    }
  };

  const selectFromHistory = (item) => {
    setResult(item);
    setActivePage('home');
    setSidebarOpen(false);
    window.scrollTo({ top: 400, behavior: 'smooth' });
  };

  return (
    <div className="min-h-screen relative flex flex-col items-center">
      <div className="mesh-bg"></div>
      
      <Sidebar 
        isOpen={sidebarOpen} 
        setToggle={setSidebarOpen} 
        history={history}
        onSelectHistory={selectFromHistory}
      />
      
      <Navbar 
        toggleSidebar={() => setSidebarOpen(!sidebarOpen)} 
        setActivePage={setActivePage}
        activePage={activePage}
      />

      <main className="w-full flex-1 max-w-7xl mx-auto pb-24">
        <AnimatePresence mode="wait">
          {activePage === 'home' ? (
            <motion.div
              key="home"
              initial={{ opacity: 0 }}
              animate={{ opacity: 1 }}
              exit={{ opacity: 0 }}
              className="flex flex-col items-center"
            >
              <HeroSection onSubmit={handleVerify} isLoading={isLoading} />
              
              <Suspense fallback={<Loader />}>
                   {(result || error || isLoading) && (
                    <div className="w-full max-w-5xl px-4 flex flex-col items-center">
                        {isLoading ? (
                            <div className="mt-20 flex flex-col items-center gap-6">
                                <Loader />
                                <div className="text-slate-500 font-black uppercase tracking-widest text-[10px] animate-pulse">
                                    Analyzing Article Intelligence...
                                </div>
                            </div>
                        ) : (
                            <ResultCard result={result} error={error} />
                        )}
                    </div>
                  )}
              </Suspense>

              <TrendingNews />
            </motion.div>
          ) : (
            <motion.div
              key="about"
              initial={{ opacity: 0, x: 20 }}
              animate={{ opacity: 1, x: 0 }}
              exit={{ opacity: 0, x: -20 }}
              className="w-full max-w-4xl mx-auto px-6 py-20"
            >
              <Suspense fallback={<Loader />}>
                <About />
              </Suspense>
            </motion.div>
          )}
        </AnimatePresence>
      </main>

      <footer className="w-full py-12 border-t border-white/5 flex flex-col items-center gap-6">
        <div className="text-xl font-black text-white/20 tracking-widest uppercase">
            Truth<span className="text-white/10">Lens</span>
        </div>
        <div className="flex gap-8 text-[10px] font-bold text-slate-700 uppercase tracking-widest">
            <span>NextGen AI Engine</span>
            <span>Safety First</span>
            <span>Open Verified</span>
        </div>
      </footer>
    </div>
  );
};

export default App;
