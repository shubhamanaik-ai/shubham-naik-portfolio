'use client';

import React from 'react';
import { motion } from 'framer-motion';
import { GraduationCap, Award, CheckCircle2, BookOpen } from 'lucide-react';
import SectionHeading from '@/components/ui/SectionHeading';
import profileData from '@/data/profile.json';

export default function Education() {
  return (
    <section id="education" className="py-24 relative">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <SectionHeading
          badge="Credentials & Learning"
          title="Education & Certifications"
          subtitle="Executive management pedagogy combined with engineering problem solving and continuous skill mastery."
        />

        <div className="grid grid-cols-1 lg:grid-cols-12 gap-8">
          {/* Degrees */}
          <div className="lg:col-span-7 space-y-6">
            <h3 className="text-lg font-bold text-zinc-200 flex items-center gap-2 mb-4">
              <GraduationCap className="w-5 h-5 text-emerald-400" />
              <span>Academic Degrees</span>
            </h3>

            {profileData.education.map((edu, idx) => (
              <motion.div
                key={edu.id}
                initial={{ opacity: 0, y: 20 }}
                whileInView={{ opacity: 1, y: 0 }}
                viewport={{ once: true }}
                transition={{ duration: 0.5, delay: idx * 0.1 }}
                className="glass-panel p-6 sm:p-7 rounded-2xl border border-white/[0.08]"
              >
                <div className="flex flex-wrap items-start justify-between gap-2 mb-2">
                  <h4 className="text-lg sm:text-xl font-bold text-zinc-100">
                    {edu.degree}
                  </h4>
                  <span className="text-xs font-mono text-emerald-400 bg-emerald-500/10 px-2.5 py-1 rounded-full border border-emerald-500/20">
                    {edu.period}
                  </span>
                </div>

                <p className="text-sm font-semibold text-zinc-300 mb-3">
                  {edu.institution} • <span className="text-zinc-400 font-normal">{edu.location}</span>
                </p>

                <p className="text-xs sm:text-sm text-zinc-400 leading-relaxed mb-4">
                  {edu.details}
                </p>

                {edu.highlights && (
                  <div className="space-y-1.5 pt-3 border-t border-white/[0.06]">
                    {edu.highlights.map((h, hIdx) => (
                      <div key={hIdx} className="flex items-center gap-2 text-xs text-zinc-300">
                        <CheckCircle2 className="w-3.5 h-3.5 text-emerald-400 shrink-0" />
                        <span>{h}</span>
                      </div>
                    ))}
                  </div>
                )}
              </motion.div>
            ))}
          </div>

          {/* Certifications */}
          <div className="lg:col-span-5 space-y-4">
            <h3 className="text-lg font-bold text-zinc-200 flex items-center gap-2 mb-4">
              <BookOpen className="w-5 h-5 text-teal-400" />
              <span>Professional Certifications</span>
            </h3>

            <div className="grid grid-cols-1 gap-3">
              {profileData.certifications.map((cert, cIdx) => (
                <motion.div
                  key={cert.id}
                  initial={{ opacity: 0, x: 20 }}
                  whileInView={{ opacity: 1, x: 0 }}
                  viewport={{ once: true }}
                  transition={{ duration: 0.4, delay: cIdx * 0.08 }}
                  className="glass-panel p-4 rounded-xl border border-white/[0.06] flex items-center justify-between group hover:border-emerald-500/30 transition-all"
                >
                  <div className="flex items-center gap-3">
                    <div className="w-8 h-8 rounded-lg bg-zinc-900 border border-white/10 flex items-center justify-center text-emerald-400">
                      <Award className="w-4 h-4" />
                    </div>
                    <div>
                      <h4 className="text-sm font-semibold text-zinc-200 group-hover:text-emerald-300 transition-colors">
                        {cert.name}
                      </h4>
                      <p className="text-xs text-zinc-400">
                        {cert.issuer}
                      </p>
                    </div>
                  </div>

                  {cert.badge && (
                    <span className="text-[11px] font-mono px-2 py-0.5 rounded bg-zinc-900 border border-white/10 text-zinc-300">
                      {cert.badge}
                    </span>
                  )}
                </motion.div>
              ))}
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}
