import type { Metadata } from 'next';
import './globals.css';
import SmoothScrollProvider from '@/components/providers/SmoothScrollProvider';
import { Analytics } from '@vercel/analytics/react';
import { SpeedInsights } from '@vercel/speed-insights/next';
import profileData from '@/data/profile.json';

export const metadata: Metadata = {
  title: `${profileData.personal.name} | ${profileData.personal.title}`,
  description: profileData.personal.bio,
  keywords: [
    'Shubham Naik',
    'CRM Manager',
    'Retention Marketing',
    'Customer Lifecycle Management',
    'CleverTap',
    'Adobe Analytics',
    'D2C Growth',
    'Tata CLiQ',
    'IIM Raipur',
    'Omnichannel Marketing',
    'RFM Segmentation'
  ],
  authors: [{ name: profileData.personal.name, url: profileData.personal.linkedin }],
  creator: profileData.personal.name,
  openGraph: {
    type: 'website',
    locale: 'en_US',
    url: 'https://shubham-naik-portfolio.vercel.app',
    title: `${profileData.personal.name} | ${profileData.personal.title}`,
    description: profileData.personal.bio,
    siteName: `${profileData.personal.name} Portfolio`,
  },
  twitter: {
    card: 'summary_large_image',
    title: `${profileData.personal.name} | ${profileData.personal.title}`,
    description: profileData.personal.bio,
  },
  robots: {
    index: true,
    follow: true,
  },
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en" className="dark scroll-smooth">
      <head>
        <link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>⚡</text></svg>" />
      </head>
      <body className="bg-background text-foreground antialiased selection:bg-emerald-500/30 selection:text-emerald-200">
        <SmoothScrollProvider>
          {children}
        </SmoothScrollProvider>
        <Analytics />
        <SpeedInsights />
      </body>
    </html>
  );
}
