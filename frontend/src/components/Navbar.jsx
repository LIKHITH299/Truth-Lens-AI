import React from 'react';
import { Shield, Home, Search, History } from 'lucide-react';

const Navbar = ({ activePage, setActivePage }) => {
    const navItems = [
        { id: 'home', icon: Home, label: 'Home' },
        { id: 'detect', icon: Search, label: 'Detection' },
        { id: 'history', icon: History, label: 'History' },
    ];

    return (
        <nav className="fixed top-0 left-0 right-0 z-50 px-6 py-4">
            <div className="max-w-7xl mx-auto flex items-center justify-between glass px-6 py-3 rounded-2xl">
                <div
                    className="flex items-center gap-2 cursor-pointer"
                    onClick={() => setActivePage('home')}
                >
                    <div className="bg-primary-600 p-2 rounded-lg">
                        <Shield className="w-6 h-6 text-white" />
                    </div>
                    <span className="text-xl font-bold text-white tracking-tight">
                        Veri<span className="text-primary-500">News</span>
                    </span>
                </div>

                <div className="flex items-center gap-4">
                    {navItems.map((item) => (
                        <button
                            key={item.id}
                            onClick={() => setActivePage(item.id)}
                            className={`flex items-center gap-2 px-4 py-2 rounded-xl transition-all ${activePage === item.id
                                    ? 'bg-primary-600 text-white shadow-lg shadow-primary-900/20'
                                    : 'text-gray-400 hover:text-white hover:bg-white/5'
                                }`}
                        >
                            <item.icon className="w-4 h-4" />
                            <span className="text-sm font-medium">{item.label}</span>
                        </button>
                    ))}
                </div>
            </div>
        </nav>
    );
};

export default Navbar;
