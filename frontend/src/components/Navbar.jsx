import React from 'react';
import { motion } from 'framer-motion';
import ThemeToggle from './ThemeToggle';
import { Menu, Search, Github } from 'lucide-react';

const Navbar = ({ toggleSidebar, setActivePage, activePage }) => {
    return (
        <motion.nav 
            initial={{ y: -20, opacity: 0 }}
            animate={{ y: 0, opacity: 1 }}
            className="sticky top-0 w-full z-40 bg-slate-950/50 backdrop-blur-2xl border-b border-white/5 px-6 py-4 flex items-center justify-between"
        >
            <div className="flex items-center gap-4">
                <button 
                    onClick={toggleSidebar}
                    className="p-2 rounded-lg bg-white/5 hover:bg-white/10 transition-colors text-slate-400 hover:text-white"
                >
                    <Menu size={20} />
                </button>
                <div 
                    onClick={() => setActivePage('home')}
                    className="group flex items-center gap-2 cursor-pointer transition-all hover:opacity-80"
                >
                    <span className="text-xl font-black text-white tracking-widest uppercase">
                        Truth<span className="text-cyan-500">Lens</span>
                    </span>
                    <span className="hidden md:block px-2 py-0.5 rounded-full bg-cyan-500/10 text-cyan-500 text-[10px] font-bold tracking-widest border border-cyan-500/20">
                        AI ENGINE
                    </span>
                </div>
            </div>

            <div className="flex items-center gap-6">
                <div className="hidden md:flex gap-6 items-center border-r border-white/10 pr-6">
                    <button 
                        onClick={() => setActivePage('home')}
                        className={`text-sm font-semibold tracking-wide transition-all ${activePage === 'home' ? 'text-white' : 'text-slate-500 hover:text-white'}`}
                    >
                        Dashboard
                    </button>
                    <button 
                        onClick={() => setActivePage('about')}
                        className={`text-sm font-semibold tracking-wide transition-all ${activePage === 'about' ? 'text-white' : 'text-slate-500 hover:text-white'}`}
                    >
                        Intelligence
                    </button>
                </div>
                <div className="flex items-center gap-3">
                    <ThemeToggle />
                    <a 
                        href="https://github.com/LIKHITH299/Truth-Lens-AI" 
                        target="_blank" 
                        rel="noreferrer"
                        className="p-2 rounded-full glass-card hover:bg-white/10 text-slate-400 hover:text-white transition-all shadow-sm"
                    >
                        <Github size={20} />
                    </a>
                </div>
            </div>
        </motion.nav>
    );
};

export default Navbar;
