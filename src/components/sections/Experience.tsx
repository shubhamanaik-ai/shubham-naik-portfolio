'use client';

import React from 'react';
import { motion } from 'framer-motion';
import { Briefcase, Calendar, MapPin, CheckCircle2, ChevronRight } from 'lucide-react';
import SectionHeading from '@/components/ui/SectionHeading';
import profileData from '@/data/profile.json';

export default function Experience() {
  return (
    <section id="experience" className="py-24 relative">
      <div className="ambient-glow w-[500px] h-[500px] bg-teal-500/10 top-1/4 -right-20" />

      <div className="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8 relative z-10">
        <SectionHeading
          badge="Career Trajectory"
          title="Professional Experience"
          subtitle="6+ years across D2C brands, luxury retail, and high-volume enterprise e-commerce marketplaces."
        />

        {/* Timeline container */}
        <div className="relative border-l border-zinc-800 ml-4 sm:ml-8 md:ml-32 space-y-12">
          {profileData.experiences.map((exp, index) => (
            <motion.div
              key={exp.id}
              initial={{ opacity: 0, x: -20 }}
              whileInView={{ opacity: 1, x: 0 }}
              viewport={{ once: true, margin: '-60px' }}
              transition={{ duration: 0.5, delay: index * 0.1 }}
              className="relative pl-6 sm:pl-10 group"
            >
              {/* Timeline marker icon */}
              <div className="absolute -left-[17px] top-1.5 w-8 h-8 rounded-full bg-zinc-950 border-2 border-emerald-400 flex items-center justify-center text-emerald-400 group-hover:scale-110 group-hover:shadow-glow-sm transition-all">
                <Briefcase className="w-3.5 h-3.5" />
              </div>

              {/* Date banner for wide screens */}
              <div className="md:absolute md:-left-36 md:top-2 md:w-28 md:text-right hidden md:block">
                <span className="text-xs font-mono font-medium text-emerald-400 block">
                  {exp.period}
                </span>
                <span className="text-[11px] text-zinc-500 block truncate">
                  {exp.location.split(',')[0]}
                </span>
              </div>

              {/* Main Card */}
              <div className="glass-panel p-6 sm:p-8 rounded-2xl border border-white/[0.08] group-hover:border-white/20 transition-all shadow-glow-card">
                <div className="flex flex-wrap items-start justify-between gap-2 mb-3">
                  <div>
                    <h3 className="text-xl sm:text-2xl font-bold text-zinc-100 group-hover:text-emerald-300 transition-colors">
                      {exp.role}
                    </h3>
                    <div className="flex flex-wrap items-center gap-2 mt-1">
                      <span className="text-base sm:text-lg font-semibold text-emerald-400">
                        {exp.company}
                      </span>
                      {exp.division && (
                        <>
                          <span className="text-zinc-600">•</span>
                          <span className="text-xs font-medium text-zinc-400 bg-zinc-800/80 px-2.5 py-0.5 rounded-full">
                            {exp.division}
                          </span>
                        </>
                      )}
                    </div>
                  </div>

                  {/* Mobile Date & Location */}
                  <div className="md:hidden flex items-center gap-3 text-xs text-zinc-400 font-mono w-full sm:w-auto mt-1 sm:mt-0">
                    <span className="inline-flex items-center gap-1">
                      <Calendar className="w-3.5 h-3.5 text-emerald-400" />
                      {exp.period}
                    </span>
                    <span>•</span>
                    <span className="inline-flex items-center gap-1">
                      <MapPin className="w-3.5 h-3.5 text-zinc-500" />
                      {exp.location}
                    </span>
                  </div>
                </div>

                <p className="text-sm text-zinc-300 mb-6 leading-relaxed font-normal">
                  {exp.summary}
                </p>

                {/* Bullets with formatted highlights */}
                <div className="space-y-3 mb-6">
                  {exp.highlights.map((bullet, bIndex) => {
                    // Convert markdown **bold** to bold tags
                    const formatted = bullet.replace(
                      /\*\*(.*?)\*\*/g,
                      '<strong class="text-zinc-100 font-semibold">$1</strong>'
                    );
                    return (
                      <div key={bIndex} className="flex items-start gap-3 text-xs sm:text-sm text-zinc-300 leading-relaxed">
                        <ChevronRight className="w-4 h-4 text-emerald-400 shrink-0 mt-0.5" />
                        <span dangerouslySetInnerHTML={{ __html: formatted }} />
                      </div>
                    );
                  })}
                </div>

                {/* Skills tags */}
                <div className="pt-4 border-t border-white/[0.06] flex flex-wrap gap-2">
                  {exp.skills.map((skill, sIndex) => (
                    <span
                      key={sIndex}
                      className="text-xs font-mono font-medium px-2.5 py-1 rounded-lg bg-zinc-900/90 border border-white/[0.08] text-zinc-300 hover:border-emerald-500/40 hover:text-emerald-300 transition-colors"
                    >
                      {skill}
                    </span>
                  ))}
                </div>
              </div>
            </motion.div>
          ))}
        </div>
      </div>
    </section>
  );
}
