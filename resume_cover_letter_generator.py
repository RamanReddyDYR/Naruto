#!/usr/bin/env python3
"""
Resume and Cover Letter Templates Generator
Specifically designed for EEE professionals targeting manufacturing/automation/robotics roles
in Germany and Japan at top MNCs
"""

from datetime import datetime
from typing import Dict, List

class ResumeTemplateGenerator:
    """Generate tailored resume templates for international applications"""
    
    def __init__(self):
        self.eee_skills = {
            "technical_skills": [
                "Circuit Design & Analysis",
                "PLC Programming (Siemens, Allen-Bradley, Mitsubishi)",
                "SCADA Systems",
                "Motor Control & Power Electronics",
                "Embedded Systems Programming",
                "Industrial Automation",
                "Control Systems Engineering", 
                "Signal Processing",
                "Microcontroller Programming",
                "PCB Design",
                "MATLAB/Simulink",
                "LabVIEW",
                "AutoCAD Electrical"
            ],
            "software_tools": [
                "MATLAB/Simulink",
                "LabVIEW",
                "PSpice/LTspice", 
                "AutoCAD Electrical",
                "SolidWorks Electrical",
                "TIA Portal (Siemens)",
                "RSLogix (Rockwell)",
                "GX Works (Mitsubishi)",
                "Python for Engineering",
                "C/C++ Programming",
                "FPGA Programming (VHDL/Verilog)"
            ],
            "industry_knowledge": [
                "Industry 4.0",
                "IoT in Manufacturing",
                "Machine Learning in Automation",
                "Predictive Maintenance",
                "Quality Management Systems",
                "Six Sigma Methodology",
                "Lean Manufacturing",
                "Safety Standards (IEC, IEEE)",
                "Project Management"
            ]
        }
    
    def generate_european_resume_template(self) -> str:
        """Generate European-style CV template (suitable for Germany)"""
        template = f"""
# CV Template - European Format
*For Manufacturing/Automation/Robotics Positions in Germany*

---

## PERSONAL INFORMATION
**Full Name:** [Your Full Name]
**Date of Birth:** [DD/MM/YYYY]
**Nationality:** [Your Nationality]
**Address:** [Your Current Address]
**Phone:** [Your Phone Number]
**Email:** [Your Professional Email]
**LinkedIn:** [Your LinkedIn Profile URL]

---

## PROFESSIONAL OBJECTIVE
Dedicated Electrical & Electronics Engineering graduate seeking to leverage technical expertise in automation systems, control engineering, and manufacturing processes to contribute to innovative projects at leading multinational corporations in Germany's industrial sector.

---

## EDUCATION

**Bachelor of Engineering in Electrical & Electronics Engineering**
[University Name] | [City, Country] | [Graduation Year]
- **CGPA/Percentage:** [Your Grade]
- **Relevant Coursework:** Control Systems, Power Electronics, Industrial Automation, Microprocessors, Signal Processing, Circuit Analysis
- **Final Year Project:** [Brief description of your project related to automation/manufacturing]

**Additional Certifications:**
- [List relevant certifications like PLC programming, Six Sigma, etc.]

---

## TECHNICAL SKILLS

**Programming & Software:**
{self._format_skills_list(self.eee_skills["software_tools"])}

**Technical Expertise:**
{self._format_skills_list(self.eee_skills["technical_skills"])}

**Industry Knowledge:**
{self._format_skills_list(self.eee_skills["industry_knowledge"])}

**Languages:**
- English: [Level - Fluent/Native/Professional]
- [Other languages]: [Level]
- German: [Level if applicable - Basic/Conversational/Fluent]

---

## PROFESSIONAL EXPERIENCE

**[Job Title]** | [Company Name] | [Location] | [Duration]
- [Achievement-focused bullet point relating to automation/manufacturing]
- [Quantified result using numbers/percentages where possible]
- [Technical skill demonstration in real-world application]

**[Internship/Project Experience]** | [Company/Institution] | [Location] | [Duration]  
- [Relevant experience in manufacturing/automation systems]
- [Skills used and technologies learned]

---

## PROJECTS

**[Project Name] - [Technology Used]** | [Duration]
- **Objective:** [Brief description of project goals]
- **My Role:** [Your specific contributions]
- **Technologies:** [Specific tools, software, hardware used]
- **Results:** [Quantified outcomes or learning achievements]

**[Another Relevant Project]** | [Duration]
- [Focus on automation, robotics, or manufacturing-related projects]
- [Highlight problem-solving and technical implementation]

---

## ACHIEVEMENTS & AWARDS
- [Academic honors, technical competitions, certifications]
- [Publications or research work if any]
- [Leadership roles or extracurricular achievements]

---

## ADDITIONAL INFORMATION
- **Work Authorization:** [Current visa status and willingness to relocate]
- **Availability:** [When you can start working]
- **Interests:** [Professional interests related to automation/manufacturing/robotics]

---

*References available upon request*

---

## TIPS FOR GERMAN APPLICATIONS:
1. Include a professional photo (optional but common)
2. Mention specific German work authorization status
3. Highlight any German language skills
4. Research and mention specific German industrial standards
5. Show cultural awareness and adaptability
6. Keep CV to 2 pages maximum
"""
        return template
    
    def generate_japanese_resume_template(self) -> str:
        """Generate Japanese-style resume template (Rirekisho inspired but in English)"""
        template = f"""
# Resume Template - Japanese Corporate Format
*For Manufacturing/Automation/Robotics Positions in Japan*

---

## PERSONAL PROFILE
**Name:** [Your Full Name]
**Date of Birth:** [MM/DD/YYYY]
**Nationality:** [Your Nationality]
**Current Address:** [Your Address]
**Contact Phone:** [Your Phone]
**Email:** [Professional Email]
**LinkedIn:** [Profile URL]

---

## CAREER OBJECTIVE
Ambitious Electrical & Electronics Engineering professional passionate about contributing to Japan's advanced manufacturing and automation industry. Seeking to apply technical expertise in robotics, control systems, and industrial automation to drive innovation and efficiency in world-class manufacturing environments.

---

## EDUCATIONAL BACKGROUND

**Degree:** Bachelor of Engineering - Electrical & Electronics Engineering
**Institution:** [University Name]
**Location:** [City, Country]
**Graduation Date:** [Month, Year]
**Academic Performance:** [GPA/Percentage/Class]

**Specialized Areas of Study:**
- Industrial Automation & Control Systems
- Robotics & Mechatronics  
- Power Electronics & Motor Control
- Manufacturing Systems Engineering
- Quality Control & Process Optimization

**Graduation Thesis/Project:** 
[Title and brief description of your final project, especially if related to automation/manufacturing]

---

## TECHNICAL COMPETENCIES

**Programming & Development:**
{self._format_skills_list(self.eee_skills["software_tools"])}

**Engineering Expertise:**
{self._format_skills_list(self.eee_skills["technical_skills"])}

**Manufacturing & Industry Knowledge:**
{self._format_skills_list(self.eee_skills["industry_knowledge"])}

**Language Proficiency:**
- **English:** [Native/Fluent/Business Level]
- **Japanese:** [Basic/Conversational/Business Level if applicable]
- **[Other Languages]:** [Level]

---

## PROFESSIONAL EXPERIENCE

**Position:** [Job Title]
**Company:** [Company Name]
**Location:** [City, Country]
**Period:** [Start Date] - [End Date]

**Key Responsibilities:**
- [Responsibility related to manufacturing/automation]
- [Achievement with specific metrics/numbers]
- [Technical skills applied in professional context]

**Internship/Training Experience:**
**Company:** [Company Name]
**Position:** [Role]
**Duration:** [Period]
- [Learning outcomes and contributions]
- [Exposure to manufacturing processes or automation systems]

---

## PROJECT PORTFOLIO

**Project Title:** [Automation/Robotics Project Name]
**Duration:** [Timeline]
**Role:** [Your position - Individual/Team Leader/Team Member]
- **Challenge:** [Problem you addressed]
- **Solution:** [Technical approach taken]
- **Technologies Used:** [Specific tools, software, hardware]
- **Outcome:** [Results achieved]

**Project Title:** [Manufacturing-related Project]
**Duration:** [Timeline]
**Role:** [Your contribution]
- **Objective:** [Project goals]
- **Implementation:** [How you executed the project]
- **Learning:** [Skills gained and knowledge acquired]

---

## CERTIFICATIONS & TRAINING
- [Technical certifications relevant to automation/manufacturing]
- [Professional development courses]
- [Safety training or industry-specific certifications]

---

## ACHIEVEMENTS & RECOGNITION
- [Academic awards or honors]
- [Technical competition results]
- [Research publications or presentations]
- [Leadership experiences]

---

## PERSONAL QUALITIES & INTERESTS
- **Work Style:** Detail-oriented, collaborative, continuous learner
- **Strengths:** Problem-solving, technical analysis, cross-cultural communication
- **Professional Interests:** Advanced manufacturing, Industry 4.0, sustainable automation
- **Personal Interests:** [Hobbies that show cultural adaptability or technical curiosity]

---

## AVAILABILITY & PREFERENCES
- **Availability:** [When you can start]
- **Work Authorization:** [Current visa status and plans]
- **Location Preference:** [Open to relocation within Japan]
- **Career Goals:** [Long-term aspirations in Japanese manufacturing industry]

---

*Portfolio of technical projects and references available upon request*

---

## TIPS FOR JAPANESE APPLICATIONS:
1. Emphasize teamwork and continuous improvement mindset
2. Show respect for Japanese manufacturing excellence (Toyota Production System, Kaizen)
3. Mention any exposure to Japanese business practices
4. Highlight adaptability and cultural sensitivity  
5. Include specific interest in Japanese technology leadership
6. Format should be clean, professional, and detailed
"""
        return template
    
    def generate_cover_letter_templates(self) -> Dict[str, str]:
        """Generate cover letter templates for different scenarios"""
        
        templates = {
            "germany_general": """
# Cover Letter Template - Germany (General Application)

[Your Name]
[Your Address]
[City, Postal Code, Country]
[Your Email]
[Your Phone]

[Date]

[Hiring Manager Name]
[Company Name]
[Department]
[Address]
[City, Postal Code, Germany]

**Subject: Application for [Position Title] - Electrical & Electronics Engineering Graduate**

Dear Hiring Manager / Dear Mr./Ms. [Last Name],

I am writing to express my strong interest in the [Position Title] position at [Company Name], as advertised on [where you found the job]. As a recent Electrical & Electronics Engineering graduate with a passion for industrial automation and manufacturing excellence, I am excited about the opportunity to contribute to Germany's renowned engineering and manufacturing sector.

**Why [Company Name]:**
[Company Name]'s reputation for innovation in [specific area - automation/manufacturing/robotics] and commitment to Industry 4.0 aligns perfectly with my career aspirations. Your recent developments in [mention specific company project/technology] particularly resonate with my academic focus on [relevant area of study].

**What I Bring:**
My educational background has provided me with strong foundations in:
- Industrial automation systems and PLC programming
- Control systems engineering and process optimization  
- Power electronics and motor control applications
- [Add 2-3 more relevant technical areas]

During my academic projects, I have gained hands-on experience with [specific tools/software], successfully [mention specific achievement/project outcome]. My [internship/project] experience at [company/institution] exposed me to real-world manufacturing challenges and reinforced my desire to work in this dynamic field.

**Cultural Fit & Commitment:**
I am particularly drawn to the German approach to engineering excellence and precision. I have been learning German [mention current level] and am committed to fully integrating into the German work culture. My [mention any international experience or cultural adaptability examples] has prepared me for this transition.

I would welcome the opportunity to discuss how my technical skills, enthusiasm for automation technology, and commitment to quality can contribute to [Company Name]'s continued success. I am available for an interview at your convenience and am prepared to relocate to Germany.

Thank you for considering my application. I look forward to hearing from you.

Mit freundlichen Grüßen,
[Your Full Name]

**Attachments:**
- Curriculum Vitae
- Academic Transcripts  
- Portfolio of Technical Projects
- [Relevant certificates]
            """,
            
            "japan_graduate_program": """
# Cover Letter Template - Japan (Graduate Program Application)

[Your Name]
[Your Address] 
[City, Country]
[Your Email]
[Your Phone]

[Date]

[Graduate Program Coordinator/Hiring Manager]
[Company Name]
[Department/Division]
[Address]
[City, Japan]

**Subject: Application for [Graduate Program Name] - Electrical & Electronics Engineering**

Dear Graduate Program Team,

I am writing to apply for the [Graduate Program Name] at [Company Name]. As an Electrical & Electronics Engineering graduate with deep interest in advanced manufacturing and automation technologies, I am inspired by Japan's leadership in precision manufacturing and robotics innovation.

**My Passion for Japanese Manufacturing Excellence:**
Japan's commitment to continuous improvement (Kaizen), quality (Monozukuri), and technological innovation has long impressed me. [Company Name]'s contributions to [specific area - automotive manufacturing, robotics, electronics] represent the pinnacle of engineering excellence that I aspire to be part of.

**Technical Foundation:**
My academic journey has equipped me with:
- Strong fundamentals in automation and control systems
- Experience with industrial robotics and manufacturing processes
- Proficiency in [specific software/tools relevant to the company]
- Understanding of quality management and lean manufacturing principles

My final year project on [brief project description] achieved [specific result] and reinforced my interest in [relevant field]. I have also completed [internship/research] where I gained practical experience in [relevant area].

**Cultural Alignment & Long-term Commitment:**
I am deeply respectful of Japanese business culture and values such as teamwork, dedication, and respect for senpai-kohai relationships. I have been studying Japanese [mention level] and am committed to achieving business proficiency. My goal is to build a long-term career contributing to Japan's manufacturing industry.

**What I Seek to Learn:**
Through this graduate program, I hope to:
- Develop expertise in [company's specific technology area]
- Learn from Japan's world-class manufacturing practices
- Contribute to innovative projects that shape the future of [relevant industry]
- Build strong professional relationships within the organization

I am excited about the possibility of beginning my career with [Company Name] and contributing to your continued innovation. I am prepared to dedicate myself fully to this opportunity and to the values that make Japanese manufacturing world-renowned.

Thank you for your consideration. I would be honored to discuss my application further.

Respectfully yours,
[Your Full Name]

**Enclosed Documents:**
- Resume
- Academic Records
- Project Portfolio
- Language Proficiency Certificates
- References
            """,
            
            "networking_referral": """
# Cover Letter Template - Networking/Referral Application

[Your Name]
[Your Contact Information]

[Date]

[Hiring Manager/HR Representative]
[Company Name]

**Subject: Referral Application for [Position] - Recommended by [Referrer Name]**

Dear [Hiring Manager Name],

I am writing to apply for the [Position Title] at [Company Name], following a recommendation from [Referrer Name, Title] who suggested that my background in Electrical & Electronics Engineering would be a strong fit for your team.

**Connection & Introduction:**
[Referrer Name] and I [explain how you know them - LinkedIn connection, alumni network, professional meeting, etc.]. During our conversation about [Company Name]'s work in [specific area], they mentioned the exciting developments in [specific project/technology] and felt my expertise in [relevant skill area] could contribute meaningfully to your objectives.

**Aligned Expertise:**
My educational background and project experience have prepared me for challenges in industrial automation and manufacturing:
- [Specific technical skill with brief example of application]
- [Another relevant skill/experience with context]
- [Third key strength relevant to the position]

**Value Proposition:**
What particularly excites me about this opportunity is [specific aspect of the role/company that aligns with your interests]. My experience with [relevant project/internship] resulted in [specific achievement] and has prepared me to tackle similar challenges at [Company Name].

**Next Steps:**
[Referrer Name] has offered to facilitate an introduction, and I would welcome the opportunity to discuss how my technical background and enthusiasm for [relevant field] can contribute to your team's success. I am prepared to relocate and am excited about the prospect of working in [country/location].

Thank you for considering my application. I look forward to the possibility of joining [Company Name]'s innovative team.

Best regards,
[Your Name]

P.S. Please extend my regards to [Referrer Name] and thank them for their support of my application.
            """
        }
        
        return templates
    
    def _format_skills_list(self, skills: List[str]) -> str:
        """Format skills list for resume presentation"""
        return "\n".join([f"- {skill}" for skill in skills])
    
    def generate_all_templates(self):
        """Generate and save all templates"""
        templates = {
            "european_resume": self.generate_european_resume_template(),
            "japanese_resume": self.generate_japanese_resume_template(),
            **self.generate_cover_letter_templates()
        }
        
        return templates

if __name__ == "__main__":
    generator = ResumeTemplateGenerator()
    all_templates = generator.generate_all_templates()
    
    # Save each template to separate files
    for template_name, content in all_templates.items():
        filename = f"/vercel/sandbox/{template_name}_template.md"
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"✅ Generated: {filename}")
    
    # Create a comprehensive guide combining all templates
    combined_guide = f"""
# Complete Resume & Cover Letter Guide
*For EEE Graduates Targeting Manufacturing/Automation/Robotics Roles*
*Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*

## 📋 Templates Included:
1. European-style Resume (Germany focused)
2. Japanese-style Resume (Corporate format)
3. Cover Letter - Germany General Application
4. Cover Letter - Japan Graduate Program
5. Cover Letter - Networking/Referral Based

## 🎯 Key Customization Points:
- Replace all [bracketed] placeholders with your specific information
- Tailor technical skills to match job requirements
- Research specific company projects/technologies to mention
- Adjust language proficiency levels accurately
- Include quantified achievements where possible

## 💡 Application Strategy Tips:
### For Germany:
- Emphasize precision, quality, and technical depth
- Show knowledge of German industrial standards
- Mention specific automation technologies used by German companies
- Include any German language learning efforts

### For Japan:
- Highlight teamwork, continuous improvement mindset
- Show respect for Japanese manufacturing excellence
- Mention long-term career commitment
- Emphasize cultural adaptability and learning attitude

## 🔍 Before Applying Checklist:
- [ ] Research company's specific technologies and recent projects
- [ ] Customize resume for each application
- [ ] Proofread for grammar and technical accuracy
- [ ] Ensure all contact information is current
- [ ] Prepare portfolio of relevant technical projects
- [ ] Update LinkedIn profile to match resume
- [ ] Practice explaining technical projects in simple terms

Remember: These are templates to guide you. Always customize based on specific job requirements and company culture!
"""
    
    with open('/vercel/sandbox/complete_resume_cover_letter_guide.md', 'w', encoding='utf-8') as f:
        f.write(combined_guide)
    
    print("\n🎉 All resume and cover letter templates generated successfully!")
    print("📁 Files created:")
    for template_name in all_templates.keys():
        print(f"   - {template_name}_template.md")
    print("   - complete_resume_cover_letter_guide.md")
