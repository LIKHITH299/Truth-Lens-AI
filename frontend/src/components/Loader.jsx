import React from 'react';
import { motion } from 'framer-motion';

const Loader = () => {
    return (
        <div className="flex flex-col items-center justify-center p-12">
            <div className="relative w-24 h-24">
                {/* Outer Ring */}
                <motion.div
                    animate={{ rotate: 360 }}
                    transition={{ duration: 2, repeat: Infinity, ease: "linear" }}
                    className="absolute inset-0 border-4 border-cyan-500/10 border-t-cyan-500 rounded-full"
                ></motion.div>
                
                {/* Middle Ring */}
                <motion.div
                    animate={{ rotate: -360 }}
                    transition={{ duration: 1.5, repeat: Infinity, ease: "linear" }}
                    className="absolute inset-2 border-2 border-purple-500/10 border-b-purple-500 rounded-full"
                ></motion.div>
                
                {/* Inner Pulse */}
                <motion.div
                    animate={{ scale: [0.8, 1.2, 0.8] }}
                    transition={{ duration: 1, repeat: Infinity, ease: "easeInOut" }}
                    className="absolute inset-8 bg-blue-500/20 rounded-full blur-md"
                ></motion.div>
            </div>
            <motion.p 
                animate={{ opacity: [0.4, 1, 0.4] }}
                transition={{ duration: 2, repeat: Infinity, ease: "easeInOut" }}
                className="mt-8 text-xs font-black text-slate-500 uppercase tracking-[0.4em] mx-auto text-center pl-2"
            >
                AI Inference In Progress
            </motion.p>
        </div>
    );
};

export default Loader;
