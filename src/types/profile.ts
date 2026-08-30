export interface MetricItem {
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
