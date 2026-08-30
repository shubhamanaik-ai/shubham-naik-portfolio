import json
import os

# 1. src/types/profile.ts
types_ts = '''export interface MetricItem {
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
'''
with open('src/types/profile.ts', 'w') as f:
    f.write(types_ts)

# 2. src/data/profile.json
profile_data = {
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
      "label": "\"A\" Performance Rating",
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
      "title": "\"A\" Performance Rating (Top 20%)",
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
}

with open('src/data/profile.json', 'w') as f:
    json.dump(profile_data, f, indent=2)

print('Generated types and profile.json successfully')
