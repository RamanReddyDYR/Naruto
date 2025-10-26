#!/usr/bin/env python3
"""
International Job Search Guide for Manufacturing/Automation/Robotics
Focus: Germany & Japan - Top MNCs with English Workplace Environment
Target: EEE Background Professionals
"""

import json
from datetime import datetime
from typing import Dict, List, Tuple

class InternationalJobSearchGuide:
    """
    Comprehensive guide for international job opportunities in 
    manufacturing, automation, and robotics sectors
    """
    
    def __init__(self):
        self.target_countries = ["Germany", "Japan"]
        self.target_fields = ["Manufacturing", "Automation", "Robotics", "Industrial Engineering"]
        self.background = "Electrical & Electronics Engineering"
        self.language_requirement = "English"
        
    def get_top_mncs_germany(self) -> Dict[str, Dict]:
        """Top multinational corporations in Germany with manufacturing/automation focus"""
        return {
            "Siemens AG": {
                "headquarters": "Munich, Germany",
                "focus_areas": ["Industrial Automation", "Digital Industries", "Smart Infrastructure"],
                "international_programs": "Siemens Graduate Program",
                "career_portal": "https://jobs.siemens.com",
                "english_workplace": True,
                "key_locations": ["Munich", "Berlin", "Erlangen"],
                "typical_roles": ["Automation Engineer", "Control Systems Engineer", "R&D Engineer"]
            },
            "Bosch Group": {
                "headquarters": "Stuttgart, Germany", 
                "focus_areas": ["Mobility Solutions", "Industrial Technology", "IoT"],
                "international_programs": "Bosch Trainee Program",
                "career_portal": "https://careers.bosch.com",
                "english_workplace": True,
                "key_locations": ["Stuttgart", "Munich", "Dresden"],
                "typical_roles": ["Systems Engineer", "Product Development Engineer", "Manufacturing Engineer"]
            },
            "BMW Group": {
                "headquarters": "Munich, Germany",
                "focus_areas": ["Automotive Manufacturing", "Electric Mobility", "Production Technology"],
                "international_programs": "BMW Group Graduate Programme",
                "career_portal": "https://www.bmwgroup.jobs",
                "english_workplace": True,
                "key_locations": ["Munich", "Leipzig", "Regensburg"],
                "typical_roles": ["Production Engineer", "Automation Specialist", "Quality Engineer"]
            },
            "Mercedes-Benz Group": {
                "headquarters": "Stuttgart, Germany",
                "focus_areas": ["Automotive Technology", "Manufacturing Innovation", "Digitalization"],
                "international_programs": "Mercedes-Benz International Graduate Program",
                "career_portal": "https://group.mercedes-benz.com/careers",
                "english_workplace": True,
                "key_locations": ["Stuttgart", "Bremen", "Sindelfingen"],
                "typical_roles": ["Manufacturing Engineer", "Process Engineer", "Automation Engineer"]
            },
            "SAP SE": {
                "headquarters": "Walldorf, Germany",
                "focus_areas": ["Enterprise Software", "Industry 4.0", "IoT Solutions"],
                "international_programs": "SAP University Alliances",
                "career_portal": "https://jobs.sap.com",
                "english_workplace": True,
                "key_locations": ["Walldorf", "Berlin", "Munich"],
                "typical_roles": ["Solutions Engineer", "Technical Consultant", "Development Engineer"]
            },
            "BASF SE": {
                "headquarters": "Ludwigshafen, Germany",
                "focus_areas": ["Chemical Manufacturing", "Process Automation", "Digital Solutions"],
                "international_programs": "BASF International Graduate Program",
                "career_portal": "https://careers.basf.com",
                "english_workplace": True,
                "key_locations": ["Ludwigshafen", "Berlin", "Cologne"],
                "typical_roles": ["Process Engineer", "Automation Engineer", "Plant Engineer"]
            }
        }
    
    def get_top_mncs_japan(self) -> Dict[str, Dict]:
        """Top multinational corporations in Japan with manufacturing/automation focus"""
        return {
            "Toyota Motor Corporation": {
                "headquarters": "Toyota City, Japan",
                "focus_areas": ["Automotive Manufacturing", "Production Systems", "Robotics"],
                "international_programs": "Toyota Global Graduate Program",
                "career_portal": "https://global.toyota/en/careers",
                "english_workplace": True,
                "key_locations": ["Toyota City", "Tokyo", "Osaka"],
                "typical_roles": ["Production Engineer", "Manufacturing Systems Engineer", "Quality Control Engineer"]
            },
            "Honda Motor Co., Ltd.": {
                "headquarters": "Tokyo, Japan",
                "focus_areas": ["Automotive Technology", "Robotics", "Power Products"],
                "international_programs": "Honda Global Internship",
                "career_portal": "https://www.honda.com/careers",
                "english_workplace": True,
                "key_locations": ["Tokyo", "Saitama", "Suzuka"],
                "typical_roles": ["R&D Engineer", "Manufacturing Engineer", "Systems Integration Engineer"]
            },
            "Panasonic Corporation": {
                "headquarters": "Osaka, Japan",
                "focus_areas": ["Electronics Manufacturing", "Automotive Systems", "Industrial Solutions"],
                "international_programs": "Panasonic Cross Value Program",
                "career_portal": "https://careers.panasonic.com",
                "english_workplace": True,
                "key_locations": ["Osaka", "Tokyo", "Yokohama"],
                "typical_roles": ["Product Development Engineer", "Manufacturing Engineer", "Test Engineer"]
            },
            "Mitsubishi Electric Corporation": {
                "headquarters": "Tokyo, Japan",
                "focus_areas": ["Factory Automation", "Industrial Systems", "Power Electronics"],
                "international_programs": "Mitsubishi Electric Global Recruitment",
                "career_portal": "https://www.mitsubishielectric.com/careers",
                "english_workplace": True,
                "key_locations": ["Tokyo", "Nagoya", "Fukuoka"],
                "typical_roles": ["Control Systems Engineer", "Automation Engineer", "Field Application Engineer"]
            },
            "Fanuc Corporation": {
                "headquarters": "Yamanashi, Japan",
                "focus_areas": ["Industrial Robotics", "CNC Systems", "Factory Automation"],
                "international_programs": "FANUC Global Career Program",
                "career_portal": "https://www.fanuc.co.jp/en/careers",
                "english_workplace": True,
                "key_locations": ["Yamanashi", "Tokyo", "Nagoya"],
                "typical_roles": ["Robotics Engineer", "Applications Engineer", "Systems Integration Engineer"]
            },
            "Sony Corporation": {
                "headquarters": "Tokyo, Japan",
                "focus_areas": ["Electronics Manufacturing", "Automation Systems", "Semiconductor Technology"],
                "international_programs": "Sony Global Graduate Program",
                "career_portal": "https://www.sony.com/careers",
                "english_workplace": True,
                "key_locations": ["Tokyo", "Osaka", "Kumamoto"],
                "typical_roles": ["Manufacturing Engineer", "Process Development Engineer", "Quality Assurance Engineer"]
            },
            "Omron Corporation": {
                "headquarters": "Kyoto, Japan",
                "focus_areas": ["Industrial Automation", "Sensing Technology", "Control Systems"],
                "international_programs": "Omron International Talent Program",
                "career_portal": "https://careers.omron.com",
                "english_workplace": True,
                "key_locations": ["Kyoto", "Tokyo", "Osaka"],
                "typical_roles": ["Automation Engineer", "Sales Engineer", "Technical Support Engineer"]
            }
        }
    
    def get_job_search_platforms(self) -> Dict[str, Dict]:
        """Major job platforms for international opportunities"""
        return {
            "Global Platforms": {
                "LinkedIn": {
                    "url": "https://www.linkedin.com/jobs",
                    "search_tips": "Use filters: 'Germany OR Japan', 'Manufacturing', 'Automation', 'Robotics'",
                    "english_filter": "Language: English"
                },
                "Indeed": {
                    "url": "https://indeed.com",
                    "search_tips": "Country-specific sites: indeed.de (Germany), indeed.com (Japan section)",
                    "english_filter": "Use 'English' in job description search"
                },
                "Glassdoor": {
                    "url": "https://www.glassdoor.com",
                    "search_tips": "Company reviews and salary insights",
                    "english_filter": "Filter by multinational companies"
                }
            },
            "Germany-Specific": {
                "StepStone": {
                    "url": "https://www.stepstone.de",
                    "search_tips": "Leading German job platform",
                    "english_filter": "Search 'English' + technical terms"
                },
                "XING": {
                    "url": "https://www.xing.com/jobs",
                    "search_tips": "German professional network",
                    "english_filter": "International companies section"
                },
                "Jobs.de": {
                    "url": "https://www.jobs.de",
                    "search_tips": "Engineering jobs in Germany",
                    "english_filter": "Filter by international companies"
                }
            },
            "Japan-Specific": {
                "Japan-jobs.com": {
                    "url": "https://www.japan-jobs.com",
                    "search_tips": "English-speaking jobs in Japan",
                    "english_filter": "All jobs are English-friendly"
                },
                "GaijinPot Jobs": {
                    "url": "https://jobs.gaijinpot.com",
                    "search_tips": "Jobs for foreigners in Japan",
                    "english_filter": "Specifically for English speakers"
                },
                "CareerCross": {
                    "url": "https://www.careercross.com",
                    "search_tips": "Bilingual jobs in Japan",
                    "english_filter": "English proficiency required jobs"
                }
            }
        }
    
    def get_search_strategies(self) -> Dict[str, List[str]]:
        """Effective job search strategies and keywords"""
        return {
            "Primary Keywords": [
                "Manufacturing Engineer",
                "Automation Engineer", 
                "Robotics Engineer",
                "Control Systems Engineer",
                "Process Engineer",
                "Industrial Engineer",
                "Systems Integration Engineer",
                "Production Engineer",
                "Quality Engineer",
                "R&D Engineer"
            ],
            "Technical Keywords": [
                "PLC Programming",
                "SCADA",
                "Industry 4.0",
                "IoT",
                "Machine Learning",
                "Artificial Intelligence",
                "Computer Vision",
                "Embedded Systems",
                "Motor Control",
                "Power Electronics"
            ],
            "Language Combinations": [
                "English + Manufacturing + Germany",
                "English + Automation + Japan", 
                "International + Robotics + EEE",
                "Multinational + Engineering + Graduate",
                "Global + Manufacturing + English Speaking"
            ],
            "Company-Specific Searches": [
                "Siemens Graduate Program",
                "Toyota International Recruitment",
                "Bosch Trainee Program",
                "Panasonic Global Careers",
                "BMW International Graduate"
            ]
        }
    
    def get_application_requirements(self) -> Dict[str, List[str]]:
        """Common application requirements and preparation checklist"""
        return {
            "Documents Required": [
                "Updated Resume/CV (European/Japanese format)",
                "Cover Letter (customized per application)",
                "Educational Transcripts",
                "English Proficiency Certificates (TOEFL/IELTS)",
                "Portfolio of Technical Projects",
                "Letters of Recommendation",
                "Work Authorization Documents"
            ],
            "Technical Certifications": [
                "PLC Programming Certifications",
                "Six Sigma Certification",
                "Project Management (PMP/PRINCE2)",
                "ISO Quality Standards Knowledge",
                "Safety Certifications (relevant to country)",
                "Software Proficiency (AutoCAD, MATLAB, LabVIEW)"
            ],
            "Soft Skills Preparation": [
                "Cross-cultural Communication",
                "International Business Etiquette",
                "Language Learning (German/Japanese basics)",
                "Remote Work Experience",
                "Team Leadership Examples",
                "Problem-solving Case Studies"
            ]
        }
    
    def generate_action_plan(self) -> Dict[str, List[str]]:
        """Step-by-step action plan for job search"""
        return {
            "Phase 1 - Preparation (Week 1-2)": [
                "Update resume to highlight EEE background and relevant projects",
                "Research visa requirements for Germany and Japan",
                "Create LinkedIn profile optimized for international opportunities",
                "Prepare portfolio showcasing automation/robotics projects",
                "Draft template cover letters for different types of companies"
            ],
            "Phase 2 - Active Search (Week 3-6)": [
                "Apply to specific graduate programs mentioned above",
                "Set up job alerts on all major platforms with relevant keywords",
                "Network with professionals on LinkedIn in target companies",
                "Attend virtual career fairs and webinars",
                "Contact university career services for alumni connections"
            ],
            "Phase 3 - Application & Follow-up (Week 7-12)": [
                "Submit applications to 20-30 carefully selected positions",
                "Follow up on applications after 1-2 weeks",
                "Prepare for technical interviews (brush up on core EEE concepts)",
                "Practice behavioral interviews focusing on international experience",
                "Research specific company cultures and values"
            ],
            "Phase 4 - Interview & Negotiation (Week 13+)": [
                "Schedule interviews (be flexible with time zones)",
                "Prepare for multiple interview rounds",
                "Research salary ranges and benefits packages",
                "Negotiate job offer terms including relocation assistance",
                "Plan visa application and relocation timeline"
            ]
        }
    
    def export_comprehensive_guide(self) -> str:
        """Export all information as a formatted guide"""
        guide = f"""
# International Job Search Guide
## Manufacturing, Automation & Robotics Opportunities
### Target Markets: Germany & Japan | Background: EEE | Language: English

Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

## 🎯 Target Profile
- **Background**: {self.background}
- **Target Fields**: {', '.join(self.target_fields)}
- **Countries**: {', '.join(self.target_countries)}
- **Language Requirement**: {self.language_requirement} workplace environment
- **Focus**: Top multinational corporations with international hiring programs

## 🏢 Top MNC Opportunities

### Germany
"""
        
        germany_mncs = self.get_top_mncs_germany()
        for company, details in germany_mncs.items():
            guide += f"""
**{company}**
- Headquarters: {details['headquarters']}
- Focus Areas: {', '.join(details['focus_areas'])}
- International Program: {details['international_programs']}
- Career Portal: {details['career_portal']}
- Key Locations: {', '.join(details['key_locations'])}
- Typical Roles: {', '.join(details['typical_roles'])}
"""

        guide += "\n### Japan\n"
        japan_mncs = self.get_top_mncs_japan()
        for company, details in japan_mncs.items():
            guide += f"""
**{company}**
- Headquarters: {details['headquarters']}
- Focus Areas: {', '.join(details['focus_areas'])}
- International Program: {details['international_programs']}
- Career Portal: {details['career_portal']}
- Key Locations: {', '.join(details['key_locations'])}
- Typical Roles: {', '.join(details['typical_roles'])}
"""

        guide += "\n## 🔍 Job Search Platforms\n"
        platforms = self.get_job_search_platforms()
        for category, sites in platforms.items():
            guide += f"\n### {category}\n"
            for site, details in sites.items():
                guide += f"- **{site}**: {details['url']}\n"
                guide += f"  - Search Tips: {details['search_tips']}\n"
                guide += f"  - English Filter: {details['english_filter']}\n"

        guide += "\n## 🎯 Search Strategy\n"
        strategies = self.get_search_strategies()
        for category, items in strategies.items():
            guide += f"\n### {category}\n"
            for item in items:
                guide += f"- {item}\n"

        guide += "\n## 📋 Application Requirements\n"
        requirements = self.get_application_requirements()
        for category, items in requirements.items():
            guide += f"\n### {category}\n"
            for item in items:
                guide += f"- {item}\n"

        guide += "\n## 📅 Action Plan\n"
        action_plan = self.generate_action_plan()
        for phase, tasks in action_plan.items():
            guide += f"\n### {phase}\n"
            for task in tasks:
                guide += f"- {task}\n"

        guide += """
## 💡 Additional Tips

### For Germany:
- Learn basic German phrases (though many MNCs operate in English)
- Understand German work culture and punctuality expectations
- Research Blue Card visa requirements for skilled professionals
- Consider locations with strong industrial presence (Bavaria, Baden-Württemberg)

### For Japan:
- Familiarize yourself with Japanese business etiquette
- Consider learning basic Japanese for daily life (work may be in English)
- Research work visa categories and requirements
- Understand the concept of "nemawashi" (consensus building) in Japanese corporations

### General International Application Tips:
- Highlight any international experience or cross-cultural projects
- Emphasize adaptability and willingness to relocate
- Show knowledge of Industry 4.0 trends and digital manufacturing
- Demonstrate proficiency in relevant software and automation tools
- Network actively through LinkedIn and professional engineering societies

## 🔗 Quick Links Summary
- **Germany Job Search**: StepStone.de, XING.com, LinkedIn
- **Japan Job Search**: Japan-jobs.com, GaijinPot Jobs, CareerCross
- **Global Platforms**: LinkedIn, Indeed, Glassdoor
- **Company Direct Applications**: Use career portals listed above

## Next Steps:
1. Choose 5-10 target companies from the lists above
2. Set up job alerts on 3-4 major platforms
3. Update your resume/CV for international applications
4. Research visa requirements for your nationality
5. Start networking with professionals in your target companies

Good luck with your international job search! 🚀
"""
        return guide

# Usage example
if __name__ == "__main__":
    job_guide = InternationalJobSearchGuide()
    comprehensive_guide = job_guide.export_comprehensive_guide()
    
    # Save to file
    with open('/vercel/sandbox/international_job_search_complete_guide.md', 'w', encoding='utf-8') as f:
        f.write(comprehensive_guide)
    
    print("✅ Comprehensive International Job Search Guide Generated!")
    print("📁 Saved as: international_job_search_complete_guide.md")
    
    # Also create a JSON export for programmatic use
    all_data = {
        "germany_mncs": job_guide.get_top_mncs_germany(),
        "japan_mncs": job_guide.get_top_mncs_japan(),
        "job_platforms": job_guide.get_job_search_platforms(),
        "search_strategies": job_guide.get_search_strategies(),
        "application_requirements": job_guide.get_application_requirements(),
        "action_plan": job_guide.generate_action_plan()
    }
    
    with open('/vercel/sandbox/job_search_data.json', 'w', encoding='utf-8') as f:
        json.dump(all_data, f, indent=2, ensure_ascii=False)
    
    print("📊 Data export saved as: job_search_data.json")
