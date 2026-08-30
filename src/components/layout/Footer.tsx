'use client';

import React from 'react';
import { ArrowUp, Linkedin, Mail, FileDown } from 'lucide-react';
import profileData from '@/data/profile.json';

export default function Footer() {
  const scrollToTop = () => {
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  const currentYear = new Date().getFullYear();

  return (
    <footer className="bg-zinc-950 border-t border-white/[0.08] py-12">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex flex-col md:flex-row items-center justify-between gap-6">
          {/* Brand */}
          <div className="flex items-center gap-3">
            <div className="w-8 h-8 rounded-lg bg-emerald-500/10 border border-emerald-500/30 flex items-center justify-center font-mono font-bold text-emerald-400 text-xs">
              SN
            </div>
            <div>
              <span className="font-semibold text-zinc-200 text-sm">
                {profileData.personal.name}
              </span>
              <p className="text-xs text-zinc-500">
                {profileData.personal.title}
              </p>
            </div>
          </div>

          {/* Quick links & socials */}
          <div className="flex items-center gap-5 text-xs text-zinc-400">
            <a
              href={profileData.personal.linkedin}
              target="_blank"
              rel="noopener noreferrer"
              className="hover:text-emerald-400 transition-colors flex items-center gap-1.5"
            >
              <Linkedin className="w-4 h-4" />
              <span>LinkedIn</span>
            </a>
            <a
              href={`mailto:${profileData.personal.email}`}
              className="hover:text-emerald-400 transition-colors flex items-center gap-1.5"
            >
              <Mail className="w-4 h-4" />
              <span>Email</span>
            </a>
            <a
              href={profileData.personal.resumeUrl}
              download
              target="_blank"
              rel="noopener noreferrer"
              className="hover:text-emerald-400 transition-colors flex items-center gap-1.5"
            >
              <FileDown className="w-4 h-4" />
              <span>Resume PDF</span>
            </a>
          </div>

          {/* Back to top button */}
          <button
            onClick={scrollToTop}
            className="p-2.5 rounded-xl bg-zinc-900 border border-white/10 hover:border-emerald-500/40 text-zinc-400 hover:text-emerald-400 transition-all flex items-center gap-2 text-xs font-mono"
            aria-label="Back to top"
          >
            <span>Top</span>
            <ArrowUp className="w-3.5 h-3.5" />
          </button>
        </div>

        <div className="mt-8 pt-8 border-t border-white/[0.04] text-center text-xs text-zinc-600 font-mono">
          © {currentYear} {profileData.personal.name}. Built with Next.js App Router, Tailwind CSS, Framer Motion & Lenis.
        </div>
      </div>
    </footer>
  );
}
