'use client';

import React, { useState } from 'react';
import { motion } from 'framer-motion';
import {
  TrendingUp,
  Cpu,
  BarChart3,
  Layers,
  CheckCircle,
  Sparkles
} from 'lucide-react';
import SectionHeading from '@/components/ui/SectionHeading';
import profileData from '@/data/profile.json';

const iconMap: Record<string, React.ReactNode> = {
  TrendingUp: <TrendingUp className="w-5 h-5 text-emerald-400" />,
  Cpu: <Cpu className="w-5 h-5 text-teal-400" />,
  BarChart3: <BarChart3 className="w-5 h-5 text-cyan-400" />,
  Layers: <Layers className="w-5 h-5 text-purple-400" />,
};

export default function Competencies() {
  const [activeTab, setActiveTab] = useState<number | 'all'>('all');

  const filteredCategories =
    activeTab === 'all'
      ? profileData.competencies
      : [profileData.competencies[activeTab as number]];

  return (
    <section id="competencies" className="py-24 relative bg-zinc-950/60 border-y border-white/[0.05]">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <SectionHeading
          badge="Core Competencies"
          title="Key Skills & MarTech Toolkit"
          subtitle="A comprehensive blend of commercial lifecycle marketing, advanced campaign automation, and data analytics."
        />

        {/* Filter Tabs */}
        <div className="flex flex-wrap items-center justify-center gap-2 mb-12">
          <button
            onClick={() => setActiveTab('all')}
            className={`px-4 py-2 rounded-full text-xs font-semibold transition-all ${
              activeTab === 'all'
                ? 'bg-emerald-400 text-zinc-950 shadow-glow-sm'
                : 'bg-zinc-900 text-zinc-400 hover:text-zinc-200 border border-white/10'
            }`}
          >
            All Competencies
          </button>
          {profileData.competencies.map((cat, idx) => (
            <button
              key={cat.category}
              onClick={() => setActiveTab(idx)}
              className={`px-4 py-2 rounded-full text-xs font-semibold transition-all ${
                activeTab === idx
                  ? 'bg-emerald-400 text-zinc-950 shadow-glow-sm'
                  : 'bg-zinc-900 text-zinc-400 hover:text-zinc-200 border border-white/10'
              }`}
            >
              {cat.category}
            </button>
          ))}
        </div>

        {/* Category Cards Grid */}
        <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
          {filteredCategories.map((category, index) => (
            <motion.div
              key={category.category}
              initial={{ opacity: 0, y: 20 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true }}
              transition={{ duration: 0.5, delay: index * 0.1 }}
              className="glass-panel p-6 sm:p-8 rounded-2xl border border-white/[0.08] relative overflow-hidden"
            >
              <div className="flex items-center gap-3 mb-4">
                <div className="p-3 rounded-xl bg-zinc-900 border border-white/10">
                  {iconMap[category.icon]}
                </div>
                <div>
                  <h3 className="text-lg sm:text-xl font-bold text-zinc-100">
                    {category.category}
                  </h3>
                  <p className="text-xs text-zinc-400 mt-0.5">
                    {category.description}
                  </p>
                </div>
              </div>

              {/* Skill Pills */}
              <div className="flex flex-wrap gap-2.5 mt-6">
                {category.skills.map((skill, sIdx) => (
                  <motion.span
                    key={sIdx}
                    whileHover={{ scale: 1.03 }}
                    className="inline-flex items-center gap-1.5 px-3.5 py-1.5 rounded-lg text-xs font-medium bg-zinc-900/80 border border-white/[0.08] text-zinc-200 hover:border-emerald-500/40 hover:text-emerald-300 transition-all"
                  >
                    <span className="w-1.5 h-1.5 rounded-full bg-emerald-400" />
                    {skill}
                  </motion.span>
                ))}
              </div>
            </motion.div>
          ))}
        </div>
      </div>
    </section>
  );
}
