'use client';

import React, { useState } from 'react';
import { motion } from 'framer-motion';
import {
  Mail,
  Phone,
  Linkedin,
  MapPin,
  Send,
  Check,
  Copy,
  FileDown,
  ArrowUpRight,
  MessageSquare,
  AlertCircle
} from 'lucide-react';
import SectionHeading from '@/components/ui/SectionHeading';
import profileData from '@/data/profile.json';

export default function Contact() {
  const [formState, setFormState] = useState({
    name: '',
    email: '',
    subject: '',
    message: '',
  });
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [submitted, setSubmitted] = useState(false);
  const [errorMessage, setErrorMessage] = useState<string | null>(null);
  const [copiedEmail, setCopiedEmail] = useState(false);
  const [copiedPhone, setCopiedPhone] = useState(false);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setIsSubmitting(true);
    setErrorMessage(null);

    try {
      // Direct real email delivery to Shubham's inbox via FormSubmit AJAX API
      const response = await fetch(`https://formsubmit.co/ajax/${profileData.personal.email}`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Accept': 'application/json'
        },
        body: JSON.stringify({
          name: formState.name,
          email: formState.email,
          _subject: `Portfolio Message from ${formState.name}: ${formState.subject}`,
          subject: formState.subject,
          message: formState.message,
          _template: 'table'
        })
      });

      if (response.ok) {
        setSubmitted(true);
        setFormState({ name: '', email: '', subject: '', message: '' });
        setTimeout(() => setSubmitted(false), 8000);
      } else {
        throw new Error('Failed to send message. Please use direct email or LinkedIn.');
      }
    } catch (err: any) {
      console.error('Contact form error:', err);
      // Fallback: Show friendly option to open mail client directly
      setErrorMessage(
        'Could not transmit automatically. Click below to send directly from your email app.'
      );
    } finally {
      setIsSubmitting(false);
    }
  };

  const copyToClipboard = (text: string, type: 'email' | 'phone') => {
    navigator.clipboard.writeText(text);
    if (type === 'email') {
      setCopiedEmail(true);
      setTimeout(() => setCopiedEmail(false), 2000);
    } else {
      setCopiedPhone(true);
      setTimeout(() => setCopiedPhone(false), 2000);
    }
  };

  const mailtoHref = `mailto:${profileData.personal.email}?subject=${encodeURIComponent(
    formState.subject || 'Growth & CRM Inquiry'
  )}&body=${encodeURIComponent(
    `Hi Shubham,\n\nName: ${formState.name}\nEmail: ${formState.email}\n\n${formState.message}`
  )}`;

  return (
    <section id="contact" className="py-24 relative bg-zinc-950/80 border-t border-white/[0.08]">
      <div className="ambient-glow w-[600px] h-[600px] bg-emerald-500/10 -bottom-20 right-0" />

      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 relative z-10">
        <SectionHeading
          badge="Direct Outreach"
          title="Let's Discuss Growth Opportunities"
          subtitle="Open for senior leadership roles in CRM, Retention Marketing, Customer Lifecycle Strategy, and MarTech Growth."
        />

        <div className="grid grid-cols-1 lg:grid-cols-12 gap-10">
          {/* Left Column: Direct Info & Quick Actions */}
          <div className="lg:col-span-5 space-y-6">
            <div className="glass-panel p-6 sm:p-8 rounded-2xl border border-white/[0.08]">
              <h3 className="text-xl font-bold text-zinc-100 mb-2">
                Connect Directly
              </h3>
              <p className="text-xs sm:text-sm text-zinc-400 mb-6">
                Reach out for leadership opportunities, strategic consulting, or retention advisory conversations.
              </p>

              <div className="space-y-4">
                {/* Email Box */}
                <div className="p-4 rounded-xl bg-zinc-900/90 border border-white/10 flex items-center justify-between">
                  <div className="flex items-center gap-3 overflow-hidden">
                    <div className="p-2 rounded-lg bg-zinc-800 text-emerald-400 shrink-0">
                      <Mail className="w-4 h-4" />
                    </div>
                    <div className="overflow-hidden">
                      <div className="text-[11px] font-mono text-zinc-500 uppercase">Email</div>
                      <a
                        href={`mailto:${profileData.personal.email}`}
                        className="text-xs sm:text-sm font-semibold text-zinc-200 hover:text-emerald-400 transition-colors truncate block"
                      >
                        {profileData.personal.email}
                      </a>
                    </div>
                  </div>
                  <button
                    onClick={() => copyToClipboard(profileData.personal.email, 'email')}
                    className="p-2 text-zinc-400 hover:text-zinc-100 rounded-lg hover:bg-zinc-800 transition-colors"
                    title="Copy Email"
                  >
                    {copiedEmail ? <Check className="w-4 h-4 text-emerald-400" /> : <Copy className="w-4 h-4" />}
                  </button>
                </div>

                {/* Phone Box */}
                <div className="p-4 rounded-xl bg-zinc-900/90 border border-white/10 flex items-center justify-between">
                  <div className="flex items-center gap-3">
                    <div className="p-2 rounded-lg bg-zinc-800 text-teal-400 shrink-0">
                      <Phone className="w-4 h-4" />
                    </div>
                    <div>
                      <div className="text-[11px] font-mono text-zinc-500 uppercase">Phone / WhatsApp</div>
                      <a
                        href={`tel:${profileData.personal.phone}`}
                        className="text-xs sm:text-sm font-semibold text-zinc-200 hover:text-teal-400 transition-colors"
                      >
                        {profileData.personal.phone}
                      </a>
                    </div>
                  </div>
                  <button
                    onClick={() => copyToClipboard(profileData.personal.phone, 'phone')}
                    className="p-2 text-zinc-400 hover:text-zinc-100 rounded-lg hover:bg-zinc-800 transition-colors"
                    title="Copy Phone"
                  >
                    {copiedPhone ? <Check className="w-4 h-4 text-emerald-400" /> : <Copy className="w-4 h-4" />}
                  </button>
                </div>

                {/* Direct WhatsApp Chat Trigger */}
                <a
                  href={`https://wa.me/919833057417?text=${encodeURIComponent("Hi Shubham, I came across your portfolio and would like to connect.")}`}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="p-4 rounded-xl bg-zinc-900/90 border border-white/10 flex items-center justify-between group hover:border-emerald-500/40 transition-all block"
                >
                  <div className="flex items-center gap-3">
                    <div className="p-2 rounded-lg bg-emerald-500/10 text-emerald-400 shrink-0">
                      <MessageSquare className="w-4 h-4" />
                    </div>
                    <div>
                      <div className="text-[11px] font-mono text-zinc-500 uppercase">Instant Message</div>
                      <div className="text-xs sm:text-sm font-semibold text-zinc-200 group-hover:text-emerald-400 transition-colors">
                        Chat on WhatsApp
                      </div>
                    </div>
                  </div>
                  <ArrowUpRight className="w-4 h-4 text-zinc-500 group-hover:text-emerald-400 transition-colors" />
                </a>

                {/* LinkedIn Box */}
                <a
                  href={profileData.personal.linkedin}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="p-4 rounded-xl bg-zinc-900/90 border border-white/10 flex items-center justify-between group hover:border-emerald-500/40 transition-all block"
                >
                  <div className="flex items-center gap-3">
                    <div className="p-2 rounded-lg bg-zinc-800 text-cyan-400 shrink-0">
                      <Linkedin className="w-4 h-4" />
                    </div>
                    <div>
                      <div className="text-[11px] font-mono text-zinc-500 uppercase">LinkedIn Profile</div>
                      <div className="text-xs sm:text-sm font-semibold text-zinc-200 group-hover:text-emerald-400 transition-colors">
                        linkedin.com/in/shubham-naik
                      </div>
                    </div>
                  </div>
                  <ArrowUpRight className="w-4 h-4 text-zinc-500 group-hover:text-emerald-400 transition-colors" />
                </a>

                {/* Location */}
                <div className="p-4 rounded-xl bg-zinc-900/50 border border-white/[0.06] flex items-center gap-3">
                  <div className="p-2 rounded-lg bg-zinc-800/80 text-zinc-400 shrink-0">
                    <MapPin className="w-4 h-4" />
                  </div>
                  <div>
                    <div className="text-[11px] font-mono text-zinc-500 uppercase">Location</div>
                    <div className="text-xs sm:text-sm font-semibold text-zinc-300">
                      {profileData.personal.location}
                    </div>
                  </div>
                </div>
              </div>

              {/* Resume CTA */}
              <div className="mt-6 pt-6 border-t border-white/[0.08]">
                <a
                  href={profileData.personal.resumeUrl}
                  download
                  target="_blank"
                  rel="noopener noreferrer"
                  className="w-full inline-flex items-center justify-center gap-2 px-5 py-3 rounded-xl font-semibold text-xs text-zinc-100 bg-zinc-900 hover:bg-zinc-800 border border-white/15 hover:border-white/30 transition-all shadow-sm"
                >
                  <FileDown className="w-4 h-4 text-emerald-400" />
                  Download Official Resume (PDF)
                </a>
              </div>
            </div>
          </div>

          {/* Right Column: Interactive Contact Form */}
          <div className="lg:col-span-7">
            <div className="glass-panel p-6 sm:p-8 rounded-2xl border border-white/[0.08] shadow-glow-card">
              <h3 className="text-xl font-bold text-zinc-100 mb-2">
                Send a Direct Message
              </h3>
              <p className="text-xs sm:text-sm text-zinc-400 mb-6">
                Fill in the details below and I will get back to you within 24 hours.
              </p>

              {submitted && (
                <div className="mb-6 p-4 rounded-xl bg-emerald-500/10 border border-emerald-500/30 text-emerald-300 text-sm flex items-start gap-3">
                  <Check className="w-5 h-5 text-emerald-400 shrink-0 mt-0.5" />
                  <div>
                    <strong className="block font-semibold">Message Delivered Successfully!</strong>
                    <p className="text-xs text-emerald-300/80 mt-0.5">
                      Your inquiry was sent directly to {profileData.personal.email}. I will respond shortly!
                    </p>
                  </div>
                </div>
              )}

              {errorMessage && (
                <div className="mb-6 p-4 rounded-xl bg-amber-500/10 border border-amber-500/30 text-amber-300 text-sm flex items-start gap-3">
                  <AlertCircle className="w-5 h-5 text-amber-400 shrink-0 mt-0.5" />
                  <div>
                    <p className="text-xs text-amber-200">{errorMessage}</p>
                    <a
                      href={mailtoHref}
                      className="inline-flex items-center gap-1.5 mt-2 px-3 py-1.5 rounded-lg bg-amber-500/20 text-xs font-semibold text-amber-200 hover:bg-amber-500/30 transition-colors"
                    >
                      <Mail className="w-3.5 h-3.5" />
                      Send via Email App
                    </a>
                  </div>
                </div>
              )}

              <form onSubmit={handleSubmit} className="space-y-4">
                <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                  <div>
                    <label className="block text-xs font-medium text-zinc-300 mb-1.5">
                      Your Name <span className="text-emerald-400">*</span>
                    </label>
                    <input
                      type="text"
                      required
                      placeholder="e.g. Jane Doe"
                      value={formState.name}
                      onChange={(e) => setFormState({ ...formState, name: e.target.value })}
                      className="w-full px-4 py-2.5 rounded-xl bg-zinc-900/90 border border-white/10 text-zinc-100 text-sm placeholder-zinc-500 focus:outline-none focus:border-emerald-500/60 focus:ring-1 focus:ring-emerald-500/40 transition-all"
                    />
                  </div>

                  <div>
                    <label className="block text-xs font-medium text-zinc-300 mb-1.5">
                      Work Email <span className="text-emerald-400">*</span>
                    </label>
                    <input
                      type="email"
                      required
                      placeholder="e.g. jane@company.com"
                      value={formState.email}
                      onChange={(e) => setFormState({ ...formState, email: e.target.value })}
                      className="w-full px-4 py-2.5 rounded-xl bg-zinc-900/90 border border-white/10 text-zinc-100 text-sm placeholder-zinc-500 focus:outline-none focus:border-emerald-500/60 focus:ring-1 focus:ring-emerald-500/40 transition-all"
                    />
                  </div>
                </div>

                <div>
                  <label className="block text-xs font-medium text-zinc-300 mb-1.5">
                    Subject / Discussion Topic <span className="text-emerald-400">*</span>
                  </label>
                  <input
                    type="text"
                    required
                    placeholder="e.g. Head of CRM Opportunity / Retention Advisory"
                    value={formState.subject}
                    onChange={(e) => setFormState({ ...formState, subject: e.target.value })}
                    className="w-full px-4 py-2.5 rounded-xl bg-zinc-900/90 border border-white/10 text-zinc-100 text-sm placeholder-zinc-500 focus:outline-none focus:border-emerald-500/60 focus:ring-1 focus:ring-emerald-500/40 transition-all"
                  />
                </div>

                <div>
                  <label className="block text-xs font-medium text-zinc-300 mb-1.5">
                    Message <span className="text-emerald-400">*</span>
                  </label>
                  <textarea
                    required
                    rows={4}
                    placeholder="Share brief context about your company, goals, or role..."
                    value={formState.message}
                    onChange={(e) => setFormState({ ...formState, message: e.target.value })}
                    className="w-full px-4 py-2.5 rounded-xl bg-zinc-900/90 border border-white/10 text-zinc-100 text-sm placeholder-zinc-500 focus:outline-none focus:border-emerald-500/60 focus:ring-1 focus:ring-emerald-500/40 transition-all resize-none"
                  />
                </div>

                <div className="flex flex-col sm:flex-row items-center gap-3 pt-2">
                  <button
                    type="submit"
                    disabled={isSubmitting}
                    className="w-full sm:flex-1 inline-flex items-center justify-center gap-2 px-6 py-3 rounded-xl font-semibold text-sm text-zinc-950 bg-emerald-400 hover:bg-emerald-300 disabled:opacity-50 transition-all shadow-glow-sm cursor-pointer"
                  >
                    {isSubmitting ? (
                      <>
                        <div className="w-4 h-4 border-2 border-zinc-950 border-t-transparent rounded-full animate-spin" />
                        <span>Sending Message...</span>
                      </>
                    ) : (
                      <>
                        <Send className="w-4 h-4" />
                        <span>Transmit Message</span>
                      </>
                    )}
                  </button>

                  <a
                    href={mailtoHref}
                    className="w-full sm:w-auto inline-flex items-center justify-center gap-2 px-4 py-3 rounded-xl font-medium text-xs text-zinc-400 hover:text-zinc-200 bg-zinc-900 border border-white/10 hover:border-white/20 transition-all"
                    title="Open directly in default email application"
                  >
                    <Mail className="w-3.5 h-3.5" />
                    <span>Open in Email App</span>
                  </a>
                </div>
              </form>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}
