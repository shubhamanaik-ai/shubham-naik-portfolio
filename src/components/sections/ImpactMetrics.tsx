'use client';

import React from 'react';
import { motion } from 'framer-motion';
import {
  TrendingUp,
  Zap,
  Award,
  Users,
  Star,
  ShieldCheck
} from 'lucide-react';
import SectionHeading from '@/components/ui/SectionHeading';
import profileData from '@/data/profile.json';

const iconMap: Record<string, React.ReactNode> = {
  Award: <Award className="w-5 h-5 text-emerald-400" />,
  TrendingUp: <TrendingUp className="w-5 h-5 text-teal-400" />,
  Zap: <Zap className="w-5 h-5 text-amber-400" />,
  Users: <Users className="w-5 h-5 text-cyan-400" />,
  Star: <Star className="w-5 h-5 text-purple-400" />,
  ShieldCheck: <ShieldCheck className="w-5 h-5 text-blue-400" />,
};

export default function ImpactMetrics() {
  return (
    <section id="impact" className="py-20 relative bg-zinc-950/60 border-y border-white/[0.05]">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <SectionHeading
          badge="Quantifiable Impact"
          title="Proven Revenue & Retention Metrics"
          subtitle="A track record of engineering measurable business upside, higher order value, and industry-leading campaign performance."
        />

        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">
          {profileData.metrics.map((metric, index) => (
            <motion.div
              key={metric.id}
              initial={{ opacity: 0, y: 25 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true, margin: '-40px' }}
              transition={{ duration: 0.5, delay: index * 0.08 }}
              whileHover={{ y: -4, transition: { duration: 0.2 } }}
              className="glass-panel p-6 sm:p-7 rounded-2xl relative overflow-hidden group shadow-glow-card"
            >
              {/* Corner ambient glow */}
              <div className="absolute -top-12 -right-12 w-28 h-28 bg-emerald-500/10 rounded-full blur-2xl group-hover:bg-emerald-500/20 transition-all" />

              <div className="flex items-center justify-between mb-4">
                <div className="p-2.5 rounded-xl bg-zinc-900/90 border border-white/10 group-hover:border-emerald-500/30 transition-colors">
                  {iconMap[metric.icon || 'Award']}
                </div>
                {metric.trend && (
                  <span className="text-[11px] font-mono font-medium px-2.5 py-1 rounded-full bg-emerald-500/10 border border-emerald-500/20 text-emerald-400">
                    {metric.trend}
                  </span>
                )}
              </div>

              <div className="mb-2">
                <span className="text-3xl sm:text-4xl lg:text-5xl font-extrabold text-zinc-100 tracking-tight font-mono">
                  {metric.value}
                </span>
              </div>

              <h3 className="text-base sm:text-lg font-semibold text-zinc-200 mb-1">
                {metric.label}
              </h3>

              <p className="text-xs sm:text-sm text-zinc-400 font-normal">
                {metric.sublabel}
              </p>
            </motion.div>
          ))}
        </div>
      </div>
    </section>
  );
}
