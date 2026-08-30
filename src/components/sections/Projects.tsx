'use client';

import React, { useState } from 'react';
import { motion } from 'framer-motion';
import {
  Sparkles,
  ArrowUpRight,
  TrendingUp,
  CheckCircle2,
  Layers,
  HelpCircle,
  Zap
} from 'lucide-react';
import SectionHeading from '@/components/ui/SectionHeading';
import profileData from '@/data/profile.json';

export default function Projects() {
  const [selectedProject, setSelectedProject] = useState<string | null>(
    profileData.projects[0]?.id || null
  );

  return (
    <section id="projects" className="py-24 relative">
      <div className="ambient-glow w-[500px] h-[500px] bg-purple-500/10 top-1/3 -left-20" />

      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 relative z-10">
        <SectionHeading
          badge="Featured Case Studies"
          title="Strategic CRM & Growth Projects"
          subtitle="Real-world initiatives detailing business problem statements, execution playbooks, and quantifiable revenue results."
        />

        <div className="grid grid-cols-1 lg:grid-cols-12 gap-8 items-start">
          {/* Project List / Selector Tabs */}
          <div className="lg:col-span-5 space-y-4">
            {profileData.projects.map((proj) => {
              const isSelected = selectedProject === proj.id;
              return (
                <div
                  key={proj.id}
                  onClick={() => setSelectedProject(proj.id)}
                  className={`p-5 rounded-2xl border cursor-pointer transition-all ${
                    isSelected
                      ? 'bg-zinc-900/90 border-emerald-500/50 shadow-glow-sm'
                      : 'bg-zinc-950/60 border-white/[0.06] hover:border-white/20'
                  }`}
                >
                  <div className="flex items-center justify-between gap-2 mb-2">
                    <span className="text-xs font-mono font-semibold text-emerald-400">
                      {proj.company}
                    </span>
                    {proj.period && (
                      <span className="text-[11px] text-zinc-500 font-mono">
                        {proj.period}
                      </span>
                    )}
                  </div>
                  <h3 className={`text-base font-bold transition-colors ${
                    isSelected ? 'text-emerald-300' : 'text-zinc-100'
                  }`}>
                    {proj.title}
                  </h3>
                  <p className="text-xs text-zinc-400 mt-1 line-clamp-2">
                    {proj.subtitle}
                  </p>
                </div>
              );
            })}
          </div>

          {/* Active Project Full Showcase */}
          <div className="lg:col-span-7">
            {profileData.projects
              .filter((p) => p.id === selectedProject)
              .map((activeProj) => (
                <motion.div
                  key={activeProj.id}
                  initial={{ opacity: 0, x: 20 }}
                  animate={{ opacity: 1, x: 0 }}
                  transition={{ duration: 0.4 }}
                  className="glass-panel p-6 sm:p-8 rounded-2xl border border-white/[0.08] shadow-glow-card"
                >
                  <div className="flex items-center gap-2 text-xs font-mono font-medium text-emerald-400 mb-2">
                    <Sparkles className="w-3.5 h-3.5" />
                    <span>{activeProj.company} • {activeProj.period || 'Case Study'}</span>
                  </div>

                  <h3 className="text-2xl sm:text-3xl font-extrabold text-zinc-100 mb-3">
                    {activeProj.title}
                  </h3>

                  <p className="text-sm text-zinc-300 mb-6 font-normal leading-relaxed">
                    {activeProj.summary}
                  </p>

                  {/* Impact Stat Badges */}
                  <div className="grid grid-cols-2 sm:grid-cols-3 gap-3 mb-8">
                    {activeProj.impactMetrics.map((metric, mIdx) => (
                      <div
                        key={mIdx}
                        className="p-3.5 rounded-xl bg-zinc-900/90 border border-emerald-500/20 text-center"
                      >
                        <div className="text-xl sm:text-2xl font-bold font-mono text-emerald-400">
                          {metric.value}
                        </div>
                        <div className="text-[11px] text-zinc-400 mt-0.5">
                          {metric.label}
                        </div>
                      </div>
                    ))}
                  </div>

                  {/* Problem & Solution Breakdown */}
                  <div className="space-y-4 mb-8">
                    <div className="p-4 rounded-xl bg-zinc-900/50 border border-white/[0.06]">
                      <div className="flex items-center gap-2 text-xs font-semibold uppercase tracking-wider text-amber-400 mb-1.5">
                        <HelpCircle className="w-4 h-4" />
                        <span>The Challenge</span>
                      </div>
                      <p className="text-xs sm:text-sm text-zinc-300 leading-relaxed">
                        {activeProj.problem}
                      </p>
                    </div>

                    <div className="p-4 rounded-xl bg-zinc-900/50 border border-white/[0.06]">
                      <div className="flex items-center gap-2 text-xs font-semibold uppercase tracking-wider text-emerald-400 mb-1.5">
                        <Zap className="w-4 h-4" />
                        <span>Strategic Solution</span>
                      </div>
                      <p className="text-xs sm:text-sm text-zinc-300 leading-relaxed">
                        {activeProj.solution}
                      </p>
                    </div>
                  </div>

                  {/* Tags */}
                  <div className="flex flex-wrap gap-2 pt-4 border-t border-white/[0.06]">
                    {activeProj.tags.map((tag, tIdx) => (
                      <span
                        key={tIdx}
                        className="text-xs font-mono px-2.5 py-1 rounded-md bg-zinc-900 text-zinc-300 border border-white/10"
                      >
                        #{tag}
                      </span>
                    ))}
                  </div>
                </motion.div>
              ))}
          </div>
        </div>
      </div>
    </section>
  );
}
