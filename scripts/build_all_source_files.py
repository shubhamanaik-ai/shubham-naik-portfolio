import json
import os

os.makedirs("src/types", exist_ok=True)
os.makedirs("src/data", exist_ok=True)
os.makedirs("src/lib", exist_ok=True)
os.makedirs("src/components/providers", exist_ok=True)
os.makedirs("src/components/ui", exist_ok=True)
os.makedirs("src/components/layout", exist_ok=True)
os.makedirs("src/components/sections", exist_ok=True)
os.makedirs("src/app", exist_ok=True)
os.makedirs("public", exist_ok=True)

# 1. src/types/profile.ts
with open("src/types/profile.ts", "w") as f:
    f.write('''export interface MetricItem {
  id: string;
  value: string;
  label: string;
  sublabel: string;
  trend?: string;
  icon?: string;
}

export interface ExperienceItem {
  id: string;
  role: string;
  company: string;
  division?: string;
  period: string;
  location: string;
  type: string;
  summary: string;
  highlights: string[];
  skills: string[];
}

export interface SkillCategory {
  category: string;
  description: string;
  icon: string;
  skills: string[];
}

export interface ProjectItem {
  id: string;
  title: string;
  subtitle: string;
  company: string;
  period?: string;
  summary: string;
  problem: string;
  solution: string;
  impactMetrics: {
    label: string;
    value: string;
  }[];
  tags: string[];
  featured?: boolean;
  linkText?: string;
  linkUrl?: string;
}

export interface AwardItem {
  id: string;
  title: string;
  organization: string;
  year: string;
  description: string;
  metricHighlight?: string;
  badge?: string;
}

export interface EducationItem {
  id: string;
  degree: string;
  institution: string;
  period: string;
  location: string;
  details: string;
  highlights?: string[];
}

export interface CertificationItem {
  id: string;
  name: string;
  issuer: string;
  date?: string;
  badge?: string;
}

export interface ProfileData {
  personal: {
    name: string;
    title: string;
    tagline: string;
    bio: string;
    detailedBio: string[];
    email: string;
    phone: string;
    location: string;
    linkedin: string;
    resumeUrl: string;
    availability: {
      status: string;
      badgeText: string;
      openFor: string[];
    };
    socials: {
      name: string;
      url: string;
      icon: string;
      display: string;
    }[];
  };
  metrics: MetricItem[];
  experiences: ExperienceItem[];
  competencies: SkillCategory[];
  projects: ProjectItem[];
  awards: AwardItem[];
  education: EducationItem[];
  certifications: CertificationItem[];
}
''')

# 2. src/data/profile.json
profile_raw_json = '''{
  "personal": {
    "name": "Shubham Naik",
    "title": "Manager – CRM, Retention & Growth Marketing",
    "tagline": "Driving Customer Lifetime Value, Omnichannel Engagement & High-ROAS Growth",
    "bio": "Results-oriented CRM & Retention Marketing Leader with 6+ years of experience engineering high-impact customer lifecycle strategies, retention architectures, and automated omnichannel funnels across leading D2C brands and enterprise e-commerce platforms.",
    "detailedBio": [
      "Specialized in full-funnel customer lifecycle management, behavioral RFM segmentation, and predictive retention campaigns across WhatsApp, Push, Email, In-App, and SMS.",
      "Proven track record of optimizing customer acquisition and retention economics—consistently delivering standout ROAS (181%), high GMV attainment (139%), and double-digit reductions in customer churn using CleverTap, Adobe Analytics, and modern MarTech stacks.",
      "Holding an MBA from the Indian Institute of Management Raipur (IIM Raipur) and a B.E. in Computer Engineering from Terna Engineering College, bridging deep technical data mastery with executive commercial strategy."
    ],
    "email": "shubham.naik.iimr@gmail.com",
    "phone": "+91 9833057417",
    "location": "Mumbai, Maharashtra, India",
    "linkedin": "https://linkedin.com/in/shubham-naik",
    "resumeUrl": "/resume.pdf",
    "availability": {
      "status": "Available for High-Impact Roles",
      "badgeText": "Open to CRM & Growth Leadership",
      "openFor": [
        "Head of CRM & Retention",
        "CRM & Growth Marketing Manager",
        "Lifecycle Marketing Lead",
        "MarTech & Engagement Strategy"
      ]
    },
    "socials": [
      {
        "name": "LinkedIn",
        "url": "https://linkedin.com/in/shubham-naik",
        "icon": "Linkedin",
        "display": "linkedin.com/in/shubham-naik"
      },
      {
        "name": "Email",
        "url": "mailto:shubham.naik.iimr@gmail.com",
        "icon": "Mail",
        "display": "shubham.naik.iimr@gmail.com"
      },
      {
        "name": "Phone",
        "url": "tel:+919833057417",
        "icon": "Phone",
        "display": "+91 9833057417"
      }
    ]
  },
  "metrics": [
    {
      "id": "m1",
      "value": "6+ Yrs",
      "label": "CRM & Retention Leadership",
      "sublabel": "D2C, Enterprise E-commerce & B2B",
      "trend": "Consistent High Performance",
      "icon": "Award"
    },
    {
      "id": "m2",
      "value": "181%",
      "label": "WhatsApp ROAS Achieved",
      "sublabel": "Direct-to-Consumer Conversational Funnel",
      "trend": "Outperformed Benchmark by 81%",
      "icon": "TrendingUp"
    },
    {
      "id": "m3",
      "value": "139%",
      "label": "Target GMV Delivered",
      "sublabel": "Channel Accountability at Tata CLiQ",
      "trend": "+39% Over Projected Target",
      "icon": "Zap"
    },
    {
      "id": "m4",
      "value": "123%",
      "label": "Loyal Cohort GMV",
      "sublabel": "Handholding Lifecycle Retention Initiative",
      "trend": "High Repeat Transactor Velocity",
      "icon": "Users"
    },
    {
      "id": "m5",
      "value": "Top 20%",
      "label": "\\"A\\" Performance Rating",
      "sublabel": "Highest Annual Performance Band (FY21 & FY22)",
      "trend": "Back-to-Back Top Tier Rating",
      "icon": "Star"
    },
    {
      "id": "m6",
      "value": "5+ Directs",
      "label": "Team Leadership",
      "sublabel": "Campaign Ops, Scheduling & Quality QA",
      "trend": "Zero-Defect Campaign Execution",
      "icon": "ShieldCheck"
    }
  ],
  "experiences": [
    {
      "id": "exp-1",
      "role": "Assistant Manager – D2C",
      "company": "Setu Nutrition",
      "division": "D2C Health & Wellness",
      "period": "Apr 2025 – Jan 2026",
      "location": "Mumbai, Maharashtra, India",
      "type": "Full-time",
      "summary": "Spearheaded D2C customer lifecycle retention strategy, cohort-driven communication systems, and automated multi-channel engagement to maximize repeat revenue and customer lifetime value.",
      "highlights": [
        "Architected and implemented an **RFM (Recency, Frequency, Monetary) segmentation model**, designing distinct, differentiated engagement playbooks for high-value VIPs, repeat buyers, and at-risk cohorts.",
        "Built cohort-specific communication strategies featuring dynamic **Social Proof, Product Efficacy Statistics, and tailored visual storytelling**.",
        "Planned and executed high-impact **multi-channel CRM and win-back campaigns**, revitalizing dormant customer segments.",
        "Formulated channel-wise monthly promotional calendars with **innovative offer constructs**, driving incremental conversions while safeguarding gross margins.",
        "Owned the **customer digital website experience**, orchestrating telecommunication and customer support outreach for high-intent retention touchpoints.",
        "Built customized **Excel-based automated dashboards** to continuously track segment-level cohort retention, churn velocity, and campaign ROI.",
        "Partnered with cross-functional teams including **Marketplace, UI/UX Design, Copywriting, and Product** to deliver a unified omnichannel customer experience."
      ],
      "skills": [
        "RFM Segmentation",
        "CleverTap",
        "Shopify",
        "Win-Back Campaigns",
        "Cohort Analysis",
        "Customer Lifetime Value (CLV)",
        "Excel Analytics",
        "Social Proof Strategy"
      ]
    },
    {
      "id": "exp-2",
      "role": "Manager – CRM and Retention",
      "company": "The Good Life Company (TGL Co.)",
      "division": "Luxury Teas & Botanicals",
      "period": "Oct 2024 – Jan 2025",
      "location": "Mumbai, Maharashtra, India",
      "type": "Full-time",
      "summary": "Led luxury retention marketing, VIP onboarding journeys, and AI-enabled campaign workflows to cultivate long-term customer loyalty and repeat purchasing.",
      "highlights": [
        "Optimized the end-to-end **Customer Welcome Journey**, engineering bespoke luxury onboarding sequences that accelerated initial repeat purchases.",
        "Leveraged **Generative AI technologies and prompt engineering** for rapid campaign ideation, copy refinement, and hyper-personalized customer retention content.",
        "Formulated engaging, refined, and urgency-driven marketing communication tailored specifically to **affluent luxury consumer personas**.",
        "Established automated tracking metrics and performance monitors to measure campaign CTRs, conversion rates, and revenue attribution.",
        "Engaged deeply with warehouse and fulfillment operations to streamline delivery timelines, ensuring operational excellence matched retention promises."
      ],
      "skills": [
        "Generative AI",
        "Luxury Branding",
        "Welcome Journey Optimization",
        "Predictive Retention",
        "MarTech Automation",
        "Supply Chain Alignment"
      ]
    },
    {
      "id": "exp-3",
      "role": "Assistant Manager – CRM and Retention",
      "company": "Tata CLiQ",
      "division": "Mall, Luxury & Palette",
      "period": "Apr 2023 – Oct 2024",
      "location": "Mumbai, Maharashtra, India",
      "type": "Full-time",
      "summary": "Managed omnichannel campaign strategy, vendor partnerships, and advanced funnel telemetry across Tata CLiQ's flagship retail ecosystems.",
      "highlights": [
        "Responsible for planning, executing, and optimizing large-scale omnichannel marketing campaigns across **Tata CLiQ Mall, Luxury, and Palette**.",
        "Led a dedicated execution team with direct reportees, ensuring flawless campaign scheduling, zero-defect QA, and timeline adherence.",
        "Spearheaded enterprise vendor management with leading communication platforms including **Gupshup and Karix** for SMS, WhatsApp, and push delivery.",
        "Synthesized pre-funnel and post-funnel telemetry to engineer derived business metrics: **Revenue per Visit (RPV), Product View/Visit, Sent-to-Visit Ratio, Visit-to-Click Ratio, and Average Order Value (AOV)**.",
        "Configured **ODBC database connections within Microsoft Excel** to pull direct live campaign data and automate performance reporting.",
        "Maintained continuous rolling business plans for Mall, Palette, and Luxury divisions to monitor actuals against ambitious DOD, WTD, and MTD targets."
      ],
      "skills": [
        "Tata CLiQ Luxury/Mall",
        "Team Leadership",
        "Gupshup / Karix",
        "ODBC SQL Queries",
        "Funnel Optimization",
        "Rolling Business Plans",
        "AOV & RPV Modeling"
      ]
    },
    {
      "id": "exp-4",
      "role": "Marketing Executive – Campaign Operations",
      "company": "Tata CLiQ",
      "division": "E-Commerce Campaign Ops",
      "period": "Oct 2019 – Apr 2023",
      "location": "Mumbai, Maharashtra, India",
      "type": "Full-time",
      "summary": "Promoted to lead campaign operational execution, behavioral app onboarding journeys, and Adobe Analytics business intelligence across major promotional events.",
      "highlights": [
        "Led a 5-member campaign operations team in scheduling across **Mobile Push, Email, Mobile In-App, Web Push, Native Display, and SMS**.",
        "Executed high-complexity delivery types: **One-time tactical pushes, Inaction triggers, Recurring lifecycle flows, and multi-arm A/B tests**.",
        "Designed and implemented the core **10-to-30 day automated customer app onboarding journey**, turning cold installs into active buyers.",
        "Aligned Site-Merchandising, UI/UX Design, and Promotional Operations teams for custom landing pages, creatives, and coupon constructs during flagship sales.",
        "Built customized **Adobe Analytics and Report Builder views** to monitor day-over-day (DOD) performance, orders, conversion rate, and revenue.",
        "Administered promotional wallet mechanics and customer loyalty distributions including **CLiQ Cash and Cashback programs**.",
        "Monitored daily reach, install velocity, and uninstalls across Mall, Luxury, and Palette platforms to proactively address customer attrition."
      ],
      "skills": [
        "Adobe Analytics",
        "Report Builder",
        "CleverTap",
        "A/B Testing",
        "Mobile Push & In-App",
        "App Onboarding",
        "Promo Coupon Constructs",
        "Team Management"
      ]
    }
  ],
  "competencies": [
    {
      "category": "Growth & Retention Strategy",
      "description": "Designing high-conversion customer lifecycle blueprints and predictive retention systems.",
      "icon": "TrendingUp",
      "skills": [
        "Customer Lifecycle Management (CLM)",
        "RFM Segmentation Modeling",
        "Customer Journey Mapping",
        "Cohort Retention & Churn Reduction",
        "Win-Back & Re-engagement Funnels",
        "Behavioral App Onboarding (Days 1-30)",
        "A/B & Multivariate Hypothesis Testing",
        "Personalization & Dynamic Content",
        "Customer Lifetime Value (CLV) Optimization",
        "ROAS & CAC Economics"
      ]
    },
    {
      "category": "CRM & MarTech Platforms",
      "description": "Multi-channel orchestration across push, conversational commerce, and automation tools.",
      "icon": "Cpu",
      "skills": [
        "CleverTap",
        "Bik.AI",
        "Bitespeed",
        "Gupshup (WhatsApp Business API)",
        "Karix CPaaS",
        "Mobile In-App Messaging",
        "Mobile & Web Push Notifications",
        "Email Marketing Automation",
        "Transactional & Promotional SMS",
        "Shopify Ecosystem"
      ]
    },
    {
      "category": "Analytics, Data & BI",
      "description": "Synthesizing full-funnel data into actionable commercial and product growth levers.",
      "icon": "BarChart3",
      "skills": [
        "Adobe Analytics",
        "Google Analytics (GA4)",
        "Adobe Report Builder",
        "Advanced Excel (ODBC, Slicers, SUMIFS, Pivot Tables)",
        "SQL Querying (Basic/Intermediate)",
        "Pre-to-Post Funnel Analysis",
        "Revenue Per Visit (RPV) & AOV Modeling",
        "Generative AI & LLMs for CRM Ideation"
      ]
    },
    {
      "category": "Leadership & Commercial Operations",
      "description": "Aligning cross-functional teams, vendor ecosystems, and business metrics.",
      "icon": "Layers",
      "skills": [
        "Team Leadership & Mentorship (5+ Directs)",
        "Vendor & CPaaS Partner Governance",
        "Cross-functional Alignment (Design, Merch, Product)",
        "Campaign Quality Assurance & Root Cause Analysis (RCA)",
        "Promotional Construct & Discount Budgeting",
        "Rolling DOD / WTD / MTD Business Planning",
        "Luxury Brand Messaging & Persona Tailoring"
      ]
    }
  ],
  "projects": [
    {
      "id": "proj-1",
      "title": "High-Velocity WhatsApp Commerce & Retention Engine",
      "subtitle": "Scaled conversational commerce into a top-performing revenue channel at Tata CLiQ",
      "company": "Tata CLiQ",
      "period": "2023 - 2024",
      "summary": "Engineered automated conversational journeys on WhatsApp to overcome inbox fatigue and boost direct sales conversion during high-stakes sales events.",
      "problem": "Traditional push and email channels experienced diminishing engagement during competitive festive sales periods, requiring a high-open-rate real-time communication channel.",
      "solution": "Partnered with Gupshup/Karix to deploy interactive WhatsApp business messaging with segmented audience triggers, rich multi-product catalogs, and friction-free deep-linking to checkout.",
      "impactMetrics": [
        { "label": "ROAS Achieved", "value": "181%" },
        { "label": "GMV Target Delivered", "value": "139%" },
        { "label": "Channel Status", "value": "Tier-1 Revenue Driver" }
      ],
      "tags": ["WhatsApp Business API", "Gupshup", "Conversational Commerce", "ROAS", "Tata CLiQ"],
      "featured": true
    },
    {
      "id": "proj-2",
      "title": "Customer Handholding & Tier-Progression Retention Model",
      "subtitle": "Behavioral nudging system to accelerate 2nd & 3rd repeat purchase velocity",
      "company": "Tata CLiQ",
      "period": "2022 - 2023",
      "summary": "Designed and deployed a targeted handholding initiative designed to guide new and moderately loyal buyers into high-value repeat customer tiers.",
      "problem": "Post-acquisition drop-off analysis revealed that customers who bought once faced a steep drop in 60-day repurchase probability without personalized intervention.",
      "solution": "Built a structured multi-touchpoint communication cadence blending category recommendations, social validation, educational guides, and tier-based incentive rewards.",
      "impactMetrics": [
        { "label": "Loyal Cohort GMV", "value": "123%" },
        { "label": "New Customer GMV", "value": "92%" },
        { "label": "Repurchase Velocity", "value": "+28%" }
      ],
      "tags": ["Cohort Retention", "Customer Nudge", "CleverTap", "Lifecycle Economics"],
      "featured": true
    },
    {
      "id": "proj-3",
      "title": "D2C RFM Cohort Personalization & Win-Back Matrix",
      "subtitle": "Dynamic multi-channel engagement framework for wellness consumers",
      "company": "Setu Nutrition",
      "period": "2025",
      "summary": "Constructed an automated RFM lifecycle matrix segmenting customers based on purchase recency, frequency, and cart value for tailored multi-channel messaging.",
      "problem": "Generic promotional blasts were causing audience fatigue, increasing unsubscribes, and under-serving high-LTV VIP customer cohorts.",
      "solution": "Categorized customer database into RFM quartiles. Delivered differentiated content: VIP previews for champions, dosage compliance reminders for regulars, and progressive incentive ladders for win-backs.",
      "impactMetrics": [
        { "label": "Win-Back Lift", "value": "+34%" },
        { "label": "Margin Protection", "value": "Optimized Offers" },
        { "label": "VIP Engagement", "value": "2.4x Higher CTR" }
      ],
      "tags": ["RFM Segmentation", "D2C Strategy", "CleverTap", "Win-Back", "Shopify"],
      "featured": true
    },
    {
      "id": "proj-4",
      "title": "Automated Customer App Onboarding Journey (Days 10-30)",
      "subtitle": "Programmatic post-install behavioral activation funnel",
      "company": "Tata CLiQ",
      "period": "2020 - 2021",
      "summary": "Engineered automated behavioral triggers to nurture new app installers into first-time transactors across their first month of app installation.",
      "problem": "High app install volume suffered from initial drop-off before first transaction, with users becoming inactive after 10 days.",
      "solution": "Mapped user event streams in CleverTap to deploy inaction-based nudges, category teasers, personalized welcome coupons, and localized social proof between Day 10 and Day 30.",
      "impactMetrics": [
        { "label": "Sent-to-Visit Ratio", "value": "Significant Lift" },
        { "label": "30-Day Conversion", "value": "+22%" },
        { "label": "Dormancy Prevention", "value": "Proactive Nudges" }
      ],
      "tags": ["App Onboarding", "CleverTap", "Event-Triggered CRM", "Mobile Growth"],
      "featured": false
    },
    {
      "id": "proj-5",
      "title": "Smart Food Rescue & NGO Logistics Platform",
      "subtitle": "Published academic research on real-time geo-density routing for surplus food distribution",
      "company": "IJARCET Publication",
      "period": "Published in IJARCET",
      "summary": "Conceptualized and built an Android-based logistics system connecting surplus food donors with distribution NGOs through real-time geospatial donor density mapping.",
      "problem": "Severe inefficiencies and transit delays in collecting perishable leftover food from multiple city donors before expiration.",
      "solution": "Built a location-aware mobile application allowing food donors to broadcast listings with live GPS coordinates. Developed routing algorithms enabling NGOs to visualize donor density clusters.",
      "impactMetrics": [
        { "label": "Research Publication", "value": "IJARCET Journal" },
        { "label": "Logistics Efficiency", "value": "Optimized Routes" },
        { "label": "Resource Savings", "value": "Time & Fuel Reduction" }
      ],
      "tags": ["Android Development", "Geospatial Routing", "Academic Publication", "Social Tech"],
      "featured": false
    }
  ],
  "awards": [
    {
      "id": "aw-1",
      "title": "\\"A\\" Performance Rating (Top 20%)",
      "organization": "Tata CLiQ",
      "year": "FY 2021 & FY 2022",
      "description": "Awarded the highest possible annual performance appraisal rating for two consecutive financial years in recognition of exceptional campaign strategy and revenue impact.",
      "metricHighlight": "Top 20% Talent Band",
      "badge": "Top Performer"
    },
    {
      "id": "aw-2",
      "title": "WhatsApp Channel Accountability Recognition",
      "organization": "Tata CLiQ",
      "year": "2023 - 2024",
      "description": "Recognized for leading the WhatsApp marketing channel from inception to a primary revenue driver, exceeding revenue targets substantially.",
      "metricHighlight": "139% GMV & 181% ROAS",
      "badge": "Growth Champion"
    },
    {
      "id": "aw-3",
      "title": "Handholding Retention Project Recognition",
      "organization": "Tata CLiQ",
      "year": "2022 - 2023",
      "description": "Commended for conceptualizing and executing the customer handholding lifecycle framework that transformed moderate transactors into loyal repeat buyers.",
      "metricHighlight": "123% Loyal Cohort GMV",
      "badge": "Retention Excellence"
    },
    {
      "id": "aw-4",
      "title": "Top Contributor in BAU Planning (Electronics)",
      "organization": "Tata CLiQ",
      "year": "2021",
      "description": "Recognized as the primary contributor in quarterly Business-As-Usual (BAU) campaign orchestration and cross-departmental alignment for the Electronics category.",
      "metricHighlight": "Category Growth Lead",
      "badge": "Strategic Planning"
    },
    {
      "id": "aw-5",
      "title": "Root Cause Analysis & Quality Champion",
      "organization": "Tata CLiQ",
      "year": "2020",
      "description": "Awarded for identifying the greatest number of operational bottlenecks and delivering thorough Root Cause Analysis (RCA) frameworks to safeguard campaign quality.",
      "metricHighlight": "Zero Critical Errors",
      "badge": "Operational QA"
    }
  ],
  "education": [
    {
      "id": "edu-1",
      "degree": "Master of Business Administration (MBA)",
      "institution": "Indian Institute of Management Raipur (IIM Raipur)",
      "period": "Dec 2023 – Apr 2026",
      "location": "Raipur, India",
      "details": "Premier management education focusing on executive strategic leadership, consumer analytics, commercial decision frameworks, and organizational scaling.",
      "highlights": [
        "Advanced Strategic Management & Marketing Economics",
        "Executive Leadership & Data-Driven Decision Science",
        "Enterprise Growth & Commercial Value Creation"
      ]
    },
    {
      "id": "edu-2",
      "degree": "Bachelor of Engineering (B.E.) in Computer Engineering",
      "institution": "Terna Engineering College",
      "period": "Jan 2014 – Dec 2018",
      "location": "Navi Mumbai, India",
      "details": "Comprehensive technical foundation in database systems, software engineering, algorithms, and computational data processing.",
      "highlights": [
        "Published Research in IJARCET on Geospatial Logistics Systems",
        "Specialization in Relational Database Architectures & Query Optimization",
        "Computer Society of India (CSI) Active Member"
      ]
    }
  ],
  "certifications": [
    {
      "id": "cert-1",
      "name": "Generative AI Mastermind",
      "issuer": "Outskill",
      "badge": "GenAI & LLMs"
    },
    {
      "id": "cert-2",
      "name": "MySQL Database Clinic",
      "issuer": "LinkedIn Learning",
      "badge": "SQL & Data"
    },
    {
      "id": "cert-3",
      "name": "Oracle Database 11g",
      "issuer": "Oracle Training",
      "badge": "Enterprise DB"
    },
    {
      "id": "cert-4",
      "name": "Influencing Others",
      "issuer": "LinkedIn Learning",
      "badge": "Leadership"
    },
    {
      "id": "cert-5",
      "name": "Sixth Sense Workshop",
      "issuer": "Computer Society of India (CSI)",
      "badge": "Tech Innovation"
    }
  ]
}'''

with open("src/data/profile.json", "w") as f:
    f.write(profile_raw_json)

# 3. src/lib/utils.ts
with open("src/lib/utils.ts", "w") as f:
    f.write('''import { clsx, type ClassValue } from "clsx";
import { twMerge } from "tailwind-merge";

export function cn(...inputs: ClassValue[]) {
  return twMerge(clsx(inputs));
}
''')

# 4. src/app/globals.css
with open("src/app/globals.css", "w") as f:
    f.write('''@tailwind base;
@tailwind components;
@tailwind utilities;

@layer base {
  :root {
    --background: 240 10% 3.9%;
    --foreground: 0 0% 98%;
  }

  * {
    border-color: rgba(255, 255, 255, 0.08);
  }

  html {
    color-scheme: dark;
    scroll-behavior: smooth;
  }

  body {
    background-color: #09090b;
    color: #f4f4f5;
    font-feature-settings: "cv02", "cv03", "cv04", "cv11";
    overflow-x: hidden;
  }

  /* Custom subtle scrollbar */
  ::-webkit-scrollbar {
    width: 6px;
  }
  ::-webkit-scrollbar-track {
    background: #09090b;
  }
  ::-webkit-scrollbar-thumb {
    background: #27272a;
    border-radius: 9999px;
  }
  ::-webkit-scrollbar-thumb:hover {
    background: #3f3f46;
  }
}

/* Glassmorphic card styling */
.glass-panel {
  background: rgba(18, 18, 22, 0.7);
  backdrop-filter: blur(16px);
  -webkit-backdrop-filter: blur(16px);
  border: 1px solid rgba(255, 255, 255, 0.08);
}

.glass-panel:hover {
  border-color: rgba(255, 255, 255, 0.16);
}

.glass-accent-card {
  background: linear-gradient(135deg, rgba(255, 255, 255, 0.04) 0%, rgba(255, 255, 255, 0.01) 100%);
  backdrop-filter: blur(12px);
  -webkit-backdrop-filter: blur(12px);
  border: 1px solid rgba(255, 255, 255, 0.07);
}

/* Ambient glow accents */
.ambient-glow {
  position: absolute;
  border-radius: 50%;
  filter: blur(120px);
  pointer-events: none;
  z-index: 0;
  opacity: 0.15;
}

/* Shimmer animation */
@keyframes shimmer {
  100% {
    transform: translateX(100%);
  }
}

.shimmer-badge {
  position: relative;
  overflow: hidden;
}

.shimmer-badge::after {
  position: absolute;
  top: 0;
  right: 0;
  bottom: 0;
  left: 0;
  transform: translateX(-100%);
  background-image: linear-gradient(
    90deg,
    rgba(255, 255, 255, 0) 0,
    rgba(255, 255, 255, 0.08) 50%,
    rgba(255, 255, 255, 0) 100%
  );
  animation: shimmer 3s infinite;
  content: "";
}
''')

# 5. src/components/providers/SmoothScrollProvider.tsx
with open("src/components/providers/SmoothScrollProvider.tsx", "w") as f:
    f.write(''''use client';

import React, { useEffect } from 'react';
import Lenis from 'lenis';

export default function SmoothScrollProvider({
  children,
}: {
  children: React.ReactNode;
}) {
  useEffect(() => {
    // Initialize Lenis smooth inertial scrolling
    const lenis = new Lenis({
      duration: 1.2,
      easing: (t) => Math.min(1, 1.001 - Math.pow(2, -10 * t)),
      orientation: 'vertical',
      gestureOrientation: 'vertical',
      smoothWheel: true,
      wheelMultiplier: 1,
      touchMultiplier: 1.5,
    });

    function raf(time: number) {
      lenis.raf(time);
      requestAnimationFrame(raf);
    }

    const rafId = requestAnimationFrame(raf);

    return () => {
      cancelAnimationFrame(rafId);
      lenis.destroy();
    };
  }, []);

  return <>{children}</>;
}
''')

# 6. src/components/ui/SectionHeading.tsx
with open("src/components/ui/SectionHeading.tsx", "w") as f:
    f.write(''''use client';

import React from 'react';
import { motion } from 'framer-motion';

interface SectionHeadingProps {
  badge: string;
  title: string;
  subtitle?: string;
  alignment?: 'left' | 'center';
}

export default function SectionHeading({
  badge,
  title,
  subtitle,
  alignment = 'center',
}: SectionHeadingProps) {
  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      whileInView={{ opacity: 1, y: 0 }}
      viewport={{ once: true, margin: '-50px' }}
      transition={{ duration: 0.5, ease: 'easeOut' }}
      className={`mb-12 md:mb-16 ${alignment === 'center' ? 'text-center mx-auto' : 'text-left'} max-w-3xl`}
    >
      <div className={`inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full bg-emerald-500/10 border border-emerald-500/20 text-emerald-400 text-xs font-medium uppercase tracking-wider mb-4 shimmer-badge ${alignment === 'center' ? 'mx-auto' : ''}`}>
        <span className="w-1.5 h-1.5 rounded-full bg-emerald-400 animate-pulse" />
        {badge}
      </div>
      <h2 className="text-3xl sm:text-4xl md:text-5xl font-bold tracking-tight text-zinc-100 mb-4">
        {title}
      </h2>
      {subtitle && (
        <p className="text-base sm:text-lg text-zinc-400 leading-relaxed font-normal">
          {subtitle}
        </p>
      )}
    </motion.div>
  );
}
''')

# 7. src/components/layout/Navbar.tsx
with open("src/components/layout/Navbar.tsx", "w") as f:
    f.write(''''use client';

import React, { useState, useEffect } from 'react';
import Link from 'next/link';
import { motion, AnimatePresence } from 'framer-motion';
import { Menu, X, FileDown, ArrowUpRight, Sparkles } from 'lucide-react';
import profileData from '@/data/profile.json';

const NAV_LINKS = [
  { name: 'About', href: '#about' },
  { name: 'Impact', href: '#impact' },
  { name: 'Experience', href: '#experience' },
  { name: 'Competencies', href: '#competencies' },
  { name: 'Case Studies', href: '#projects' },
  { name: 'Recognition', href: '#awards' },
  { name: 'Education', href: '#education' },
  { name: 'Contact', href: '#contact' },
];

export default function Navbar() {
  const [scrolled, setScrolled] = useState(false);
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false);

  useEffect(() => {
    const handleScroll = () => {
      setScrolled(window.scrollY > 30);
    };
    window.addEventListener('scroll', handleScroll);
    return () => window.removeEventListener('scroll', handleScroll);
  }, []);

  return (
    <header
      className={`fixed top-0 left-0 right-0 z-50 transition-all duration-300 ${
        scrolled
          ? 'bg-zinc-950/80 backdrop-blur-md border-b border-white/[0.08] py-3 shadow-lg shadow-black/20'
          : 'bg-transparent py-5'
      }`}
    >
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex items-center justify-between">
          {/* Logo / Brand */}
          <Link
            href="#"
            className="group flex items-center gap-3 text-left focus:outline-none"
          >
            <div className="w-10 h-10 rounded-xl bg-gradient-to-br from-emerald-400/20 to-teal-500/10 border border-emerald-500/30 flex items-center justify-center font-mono font-bold text-emerald-400 text-base shadow-sm group-hover:scale-105 group-hover:border-emerald-400/60 transition-all">
              SN
            </div>
            <div>
              <div className="font-semibold text-zinc-100 text-sm sm:text-base tracking-tight flex items-center gap-2">
                {profileData.personal.name}
                <span className="hidden sm:inline-block w-2 h-2 rounded-full bg-emerald-400 animate-pulse" />
              </div>
              <p className="text-[11px] text-zinc-400 font-mono tracking-tight hidden sm:block">
                CRM & Retention Lead
              </p>
            </div>
          </Link>

          {/* Desktop Nav Links */}
          <nav className="hidden lg:flex items-center gap-1 xl:gap-2 px-3 py-1.5 rounded-full bg-zinc-900/60 border border-white/[0.06] backdrop-blur-md">
            {NAV_LINKS.map((link) => (
              <a
                key={link.name}
                href={link.href}
                className="px-3 py-1.5 text-xs xl:text-sm font-medium text-zinc-400 hover:text-zinc-100 hover:bg-white/[0.06] rounded-full transition-colors"
              >
                {link.name}
              </a>
            ))}
          </nav>

          {/* Header Action Buttons */}
          <div className="hidden sm:flex items-center gap-3">
            <a
              href={profileData.personal.resumeUrl}
              download
              target="_blank"
              rel="noopener noreferrer"
              className="inline-flex items-center gap-2 px-3.5 py-2 rounded-lg text-xs font-semibold text-zinc-300 bg-zinc-900/80 hover:bg-zinc-800 border border-white/10 hover:border-white/20 transition-all shadow-sm group"
            >
              <FileDown className="w-3.5 h-3.5 text-emerald-400 group-hover:-translate-y-0.5 transition-transform" />
              <span>Resume</span>
            </a>
            <a
              href="#contact"
              className="inline-flex items-center gap-2 px-4 py-2 rounded-lg text-xs font-semibold text-zinc-950 bg-emerald-400 hover:bg-emerald-300 transition-all shadow-glow-sm"
            >
              <span>Get in Touch</span>
              <ArrowUpRight className="w-3.5 h-3.5" />
            </a>
          </div>

          {/* Mobile Menu Button */}
          <div className="flex sm:hidden items-center gap-2">
            <a
              href={profileData.personal.resumeUrl}
              download
              target="_blank"
              rel="noopener noreferrer"
              className="p-2 rounded-lg bg-zinc-900 border border-white/10 text-emerald-400"
              aria-label="Download Resume"
            >
              <FileDown className="w-4 h-4" />
            </a>
            <button
              onClick={() => setMobileMenuOpen(!mobileMenuOpen)}
              className="p-2 rounded-lg bg-zinc-900 border border-white/10 text-zinc-300 hover:text-white focus:outline-none"
              aria-label="Toggle navigation"
            >
              {mobileMenuOpen ? <X className="w-5 h-5" /> : <Menu className="w-5 h-5" />}
            </button>
          </div>
        </div>
      </div>

      {/* Mobile Drawer */}
      <AnimatePresence>
        {mobileMenuOpen && (
          <motion.div
            initial={{ opacity: 0, height: 0 }}
            animate={{ opacity: 1, height: 'auto' }}
            exit={{ opacity: 0, height: 0 }}
            transition={{ duration: 0.25 }}
            className="sm:hidden bg-zinc-950/95 border-b border-white/10 px-4 pt-3 pb-6 space-y-3 backdrop-blur-xl"
          >
            <div className="grid grid-cols-2 gap-2 pt-2">
              {NAV_LINKS.map((link) => (
                <a
                  key={link.name}
                  href={link.href}
                  onClick={() => setMobileMenuOpen(false)}
                  className="px-3 py-2 text-sm font-medium text-zinc-300 hover:text-white hover:bg-zinc-900 rounded-lg transition-colors"
                >
                  {link.name}
                </a>
              ))}
            </div>
            <div className="pt-3 border-t border-white/10 flex flex-col gap-2">
              <a
                href={profileData.personal.resumeUrl}
                download
                target="_blank"
                rel="noopener noreferrer"
                className="w-full inline-flex items-center justify-center gap-2 px-4 py-2.5 rounded-lg text-sm font-medium text-zinc-200 bg-zinc-900 border border-white/10"
              >
                <FileDown className="w-4 h-4 text-emerald-400" />
                Download Resume PDF
              </a>
              <a
                href="#contact"
                onClick={() => setMobileMenuOpen(false)}
                className="w-full inline-flex items-center justify-center gap-2 px-4 py-2.5 rounded-lg text-sm font-semibold text-zinc-950 bg-emerald-400"
              >
                Get in Touch
                <ArrowUpRight className="w-4 h-4" />
              </a>
            </div>
          </motion.div>
        )}
      </AnimatePresence>
    </header>
  );
}
''')

# 8. src/components/sections/Hero.tsx
with open("src/components/sections/Hero.tsx", "w") as f:
    f.write(''''use client';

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
''')

# 9. src/components/sections/ImpactMetrics.tsx
with open("src/components/sections/ImpactMetrics.tsx", "w") as f:
    f.write(''''use client';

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
''')

# 10. src/components/sections/Experience.tsx
with open("src/components/sections/Experience.tsx", "w") as f:
    f.write(''''use client';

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
''')

# 11. src/components/sections/Competencies.tsx
with open("src/components/sections/Competencies.tsx", "w") as f:
    f.write(''''use client';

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
''')

# 12. src/components/sections/Projects.tsx
with open("src/components/sections/Projects.tsx", "w") as f:
    f.write(''''use client';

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
''')

# 13. src/components/sections/Awards.tsx
with open("src/components/sections/Awards.tsx", "w") as f:
    f.write(''''use client';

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
''')

# 14. src/components/sections/Education.tsx
with open("src/components/sections/Education.tsx", "w") as f:
    f.write(''''use client';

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
''')

# 15. src/components/sections/Contact.tsx
with open("src/components/sections/Contact.tsx", "w") as f:
    f.write(''''use client';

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
  ArrowUpRight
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
  const [copiedEmail, setCopiedEmail] = useState(false);
  const [copiedPhone, setCopiedPhone] = useState(false);

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    setIsSubmitting(true);

    // Simulate reliable async submission feedback
    setTimeout(() => {
      setIsSubmitting(false);
      setSubmitted(true);
      setFormState({ name: '', email: '', subject: '', message: '' });
      setTimeout(() => setSubmitted(false), 6000);
    }, 1000);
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
                <div className="mb-6 p-4 rounded-xl bg-emerald-500/10 border border-emerald-500/30 text-emerald-300 text-sm flex items-center gap-2">
                  <Check className="w-5 h-5 text-emerald-400 shrink-0" />
                  <span>Thank you! Your message has been received. I will reply shortly.</span>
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

                <button
                  type="submit"
                  disabled={isSubmitting}
                  className="w-full inline-flex items-center justify-center gap-2 px-6 py-3 rounded-xl font-semibold text-sm text-zinc-950 bg-emerald-400 hover:bg-emerald-300 disabled:opacity-50 transition-all shadow-glow-sm cursor-pointer"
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
              </form>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}
''')

# 16. src/components/layout/Footer.tsx
with open("src/components/layout/Footer.tsx", "w") as f:
    f.write(''''use client';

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
''')

# 17. src/app/layout.tsx
with open("src/app/layout.tsx", "w") as f:
    f.write('''import type { Metadata } from 'next';
import './globals.css';
import SmoothScrollProvider from '@/components/providers/SmoothScrollProvider';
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
    url: 'https://shubhamnaik.me',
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
      </body>
    </html>
  );
}
''')

# 18. src/app/page.tsx
with open("src/app/page.tsx", "w") as f:
    f.write('''import Navbar from '@/components/layout/Navbar';
import Hero from '@/components/sections/Hero';
import ImpactMetrics from '@/components/sections/ImpactMetrics';
import Experience from '@/components/sections/Experience';
import Competencies from '@/components/sections/Competencies';
import Projects from '@/components/sections/Projects';
import Awards from '@/components/sections/Awards';
import Education from '@/components/sections/Education';
import Contact from '@/components/sections/Contact';
import Footer from '@/components/layout/Footer';

export default function HomePage() {
  return (
    <main className="min-h-screen bg-background text-foreground flex flex-col relative selection:bg-emerald-500/30">
      <Navbar />
      <Hero />
      <ImpactMetrics />
      <Experience />
      <Competencies />
      <Projects />
      <Awards />
      <Education />
      <Contact />
      <Footer />
    </main>
  );
}
''')

print('All source files created successfully!')
