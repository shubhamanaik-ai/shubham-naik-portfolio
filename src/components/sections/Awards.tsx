'use client';

import React from 'react';
import { motion } from 'framer-motion';
import { Award, Star, Zap, CheckCircle } from 'lucide-react';
import SectionHeading from '@/components/ui/SectionHeading';
import profileData from '@/data/profile.json';

export default function Awards() {
  return (
    <section id="awards" className="py-24 relative bg-zinc-950/60 border-y border-white/[0.05]">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <SectionHeading
          badge="Honors & Recognition"
          title="Awards & Performance Ratings"
          subtitle="Top appraisal ratings, business impact awards, and channel accountability recognitions."
        />

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {profileData.awards.map((award, index) => (
            <motion.div
              key={award.id}
              initial={{ opacity: 0, y: 20 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true }}
              transition={{ duration: 0.5, delay: index * 0.08 }}
              className="glass-panel p-6 rounded-2xl border border-white/[0.08] relative group hover:border-emerald-500/30 transition-all flex flex-col justify-between"
            >
              <div>
                <div className="flex items-center justify-between mb-4">
                  <div className="p-2.5 rounded-xl bg-zinc-900 border border-white/10 text-emerald-400">
                    <Award className="w-5 h-5" />
                  </div>
                  <span className="text-xs font-mono font-medium px-2.5 py-1 rounded-full bg-emerald-500/10 border border-emerald-500/20 text-emerald-400">
                    {award.year}
                  </span>
                </div>

                <h3 className="text-lg font-bold text-zinc-100 group-hover:text-emerald-300 transition-colors mb-1">
                  {award.title}
                </h3>
                <p className="text-xs font-semibold text-emerald-400 mb-3">
                  {award.organization}
                </p>

                <p className="text-xs sm:text-sm text-zinc-400 leading-relaxed font-normal mb-4">
                  {award.description}
                </p>
              </div>

              {award.metricHighlight && (
                <div className="pt-4 border-t border-white/[0.06] flex items-center justify-between">
                  <span className="text-xs text-zinc-500 font-mono">Highlight:</span>
                  <span className="text-xs font-mono font-semibold text-zinc-200">
                    {award.metricHighlight}
                  </span>
                </div>
              )}
            </motion.div>
          ))}
        </div>
      </div>
    </section>
  );
}
