import Navbar from '@/components/layout/Navbar';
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
