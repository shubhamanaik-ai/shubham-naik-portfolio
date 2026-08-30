'use client';

import React, { useState } from 'react';
import { motion } from 'framer-motion';
import {
  ArrowRight,
  FileDown,
  Mail,
  Copy,
  Check,
  Linkedin,
  MapPin,
  Sparkles,
  TrendingUp,
  Award,
  Layers,
  ChevronDown
} from 'lucide-react';
import profileData from '@/data/profile.json';

export default function Hero() {
  const [copied, setCopied] = useState(false);

  const copyEmail = () => {
    navigator.clipboard.writeText(profileData.personal.email);
    setCopied(true);
    setTimeout(() => setCopied(false), 2000);
  };

  return (
    <section id="about" className="relative min-h-[92vh] flex items-center justify-center pt-28 pb-16 overflow-hidden">
      {/* Background Gradients & Mesh */}
      <div className="ambient-glow w-[500px] h-[500px] bg-emerald-500/10 -top-20 -left-20" />
      <div className="ambient-glow w-[600px] h-[600px] bg-teal-500/10 top-1/3 -right-32" />
      <div className="ambient-glow w-[400px] h-[400px] bg-purple-500/10 bottom-0 left-1/3" />

      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 relative z-10 w-full">
        <div className="max-w-4xl mx-auto text-center">
          {/* Status Badge */}
          <motion.div
            initial={{ opacity: 0, y: 15 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.5 }}
            className="inline-flex items-center gap-2 px-4 py-1.5 rounded-full bg-zinc-900/90 border border-emerald-500/30 text-xs font-medium text-zinc-300 shadow-glow-sm mb-6 sm:mb-8"
          >
            <span className="relative flex h-2 w-2">
              <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-emerald-400 opacity-75"></span>
              <span className="relative inline-flex rounded-full h-2 w-2 bg-emerald-500"></span>
            </span>
            <span className="text-emerald-400 font-semibold">{profileData.personal.availability.badgeText}</span>
            <span className="text-zinc-600 hidden sm:inline">•</span>
            <span className="text-zinc-400 hidden sm:inline">Mumbai, India</span>
          </motion.div>

          {/* Main Headline */}
          <motion.h1
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.6, delay: 0.1 }}
            className="text-4xl sm:text-6xl lg:text-7xl font-extrabold text-zinc-100 tracking-tight leading-[1.1] mb-6"
          >
            Scaling Customer LTV via{' '}
            <span className="bg-gradient-to-r from-emerald-400 via-teal-300 to-cyan-400 bg-clip-text text-transparent">
              Data-Driven CRM
            </span>{' '}
            & Retention Engines.
          </motion.h1>

          {/* Value Prop Subtitle */}
          <motion.p
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.6, delay: 0.2 }}
            className="text-lg sm:text-xl text-zinc-300 font-normal leading-relaxed max-w-3xl mx-auto mb-8 sm:mb-10"
          >
            {profileData.personal.bio}
          </motion.p>

          {/* Key Value Pillars */}
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.6, delay: 0.25 }}
            className="flex flex-wrap justify-center gap-3 sm:gap-4 mb-10 text-xs sm:text-sm text-zinc-400"
          >
            <div className="flex items-center gap-2 px-3.5 py-1.5 rounded-lg bg-zinc-900/60 border border-white/[0.06]">
              <TrendingUp className="w-4 h-4 text-emerald-400" />
              <span>RFM & Cohort Personalization</span>
            </div>
            <div className="flex items-center gap-2 px-3.5 py-1.5 rounded-lg bg-zinc-900/60 border border-white/[0.06]">
              <Sparkles className="w-4 h-4 text-teal-400" />
              <span>Omnichannel Orchestration (WhatsApp/Push)</span>
            </div>
            <div className="flex items-center gap-2 px-3.5 py-1.5 rounded-lg bg-zinc-900/60 border border-white/[0.06]">
              <Award className="w-4 h-4 text-cyan-400" />
              <span>IIM Raipur MBA & Tech Eng Background</span>
            </div>
          </motion.div>

          {/* CTAs & Actions */}
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.6, delay: 0.3 }}
            className="flex flex-col sm:flex-row items-center justify-center gap-4 mb-12"
          >
            <a
              href="#projects"
              className="w-full sm:w-auto inline-flex items-center justify-center gap-3 px-7 py-3.5 rounded-xl font-semibold text-zinc-950 bg-emerald-400 hover:bg-emerald-300 transition-all shadow-glow-md group"
            >
              <span>Explore Case Studies</span>
              <ArrowRight className="w-4 h-4 group-hover:translate-x-1 transition-transform" />
            </a>

            <a
              href={profileData.personal.resumeUrl}
              download
              target="_blank"
              rel="noopener noreferrer"
              className="w-full sm:w-auto inline-flex items-center justify-center gap-3 px-6 py-3.5 rounded-xl font-medium text-zinc-200 bg-zinc-900/90 hover:bg-zinc-800 border border-white/10 hover:border-white/20 transition-all group"
            >
              <FileDown className="w-4 h-4 text-emerald-400 group-hover:-translate-y-0.5 transition-transform" />
              <span>Download Resume</span>
            </a>

            <button
              onClick={copyEmail}
              className="w-full sm:w-auto inline-flex items-center justify-center gap-2 px-5 py-3.5 rounded-xl font-mono text-xs text-zinc-300 bg-zinc-900/60 hover:bg-zinc-800/80 border border-white/10 transition-all"
              title="Click to copy email address"
            >
              {copied ? (
                <>
                  <Check className="w-4 h-4 text-emerald-400" />
                  <span className="text-emerald-400 font-sans font-semibold">Email Copied!</span>
                </>
              ) : (
                <>
                  <Copy className="w-4 h-4 text-zinc-400" />
                  <span>{profileData.personal.email}</span>
                </>
              )}
            </button>
          </motion.div>

          {/* Social Quick Bar */}
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            transition={{ duration: 0.8, delay: 0.4 }}
            className="flex items-center justify-center gap-6 text-sm text-zinc-400"
          >
            <a
              href={profileData.personal.linkedin}
              target="_blank"
              rel="noopener noreferrer"
              className="inline-flex items-center gap-1.5 text-zinc-400 hover:text-emerald-400 transition-colors"
            >
              <Linkedin className="w-4 h-4" />
              <span>LinkedIn Profile</span>
            </a>
            <span className="text-zinc-700">•</span>
            <div className="inline-flex items-center gap-1.5 text-zinc-400">
              <MapPin className="w-4 h-4 text-zinc-500" />
              <span>{profileData.personal.location}</span>
            </div>
          </motion.div>
        </div>
      </div>

      {/* Scroll Down Indicator */}
      <div className="absolute bottom-4 left-1/2 -translate-x-1/2 hidden md:flex flex-col items-center gap-1 text-zinc-600">
        <span className="text-[10px] uppercase tracking-widest font-mono">Scroll</span>
        <ChevronDown className="w-4 h-4 animate-bounce" />
      </div>
    </section>
  );
}
