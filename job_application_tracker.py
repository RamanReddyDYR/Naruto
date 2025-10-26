#!/usr/bin/env python3
"""
Job Application Tracker and Monitoring System
For tracking international job applications in manufacturing/automation/robotics
"""

import json
import csv
from datetime import datetime, timedelta
from typing import Dict, List, Optional

class JobApplicationTracker:
    """Track and monitor job applications with follow-up scheduling"""
    
    def __init__(self):
        self.applications = []
        self.companies_applied = set()
        
    def add_application(self, company: str, position: str, country: str, 
                       application_date: str, status: str = "Applied",
                       job_url: str = "", notes: str = "") -> Dict:
        """Add new job application to tracking system"""
        application = {
            "id": len(self.applications) + 1,
            "company": company,
            "position": position,
            "country": country,
            "application_date": application_date,
            "status": status,  # Applied, Under Review, Interview Scheduled, Rejected, Offer
            "job_url": job_url,
            "notes": notes,
            "follow_up_date": self._calculate_follow_up_date(application_date),
            "last_updated": datetime.now().isoformat()
        }
        
        self.applications.append(application)
        self.companies_applied.add(company)
        return application
    
    def _calculate_follow_up_date(self, application_date: str) -> str:
        """Calculate appropriate follow-up date (typically 1-2 weeks after application)"""
        try:
            app_date = datetime.fromisoformat(application_date)
            follow_up = app_date + timedelta(days=14)  # 2 weeks later
            return follow_up.isoformat()
        except:
            return (datetime.now() + timedelta(days=14)).isoformat()
    
    def update_status(self, application_id: int, new_status: str, notes: str = ""):
        """Update application status"""
        for app in self.applications:
            if app["id"] == application_id:
                app["status"] = new_status
                app["last_updated"] = datetime.now().isoformat()
                if notes:
                    app["notes"] += f" | {datetime.now().strftime('%Y-%m-%d')}: {notes}"
                return app
        return None
    
    def get_follow_up_due(self) -> List[Dict]:
        """Get applications that need follow-up"""
        today = datetime.now().date()
        due_followups = []
        
        for app in self.applications:
            if app["status"] in ["Applied", "Under Review"]:
                try:
                    follow_up_date = datetime.fromisoformat(app["follow_up_date"]).date()
                    if follow_up_date <= today:
                        due_followups.append(app)
                except:
                    continue
                    
        return due_followups
    
    def get_statistics(self) -> Dict:
        """Get application statistics"""
        total = len(self.applications)
        if total == 0:
            return {"total": 0}
            
        status_counts = {}
        country_counts = {}
        
        for app in self.applications:
            status = app["status"]
            country = app["country"]
            
            status_counts[status] = status_counts.get(status, 0) + 1
            country_counts[country] = country_counts.get(country, 0) + 1
        
        return {
            "total_applications": total,
            "companies_applied": len(self.companies_applied),
            "status_breakdown": status_counts,
            "country_breakdown": country_counts,
            "response_rate": round((sum(status_counts.get(s, 0) for s in 
                                      ["Under Review", "Interview Scheduled", "Offer"]) / total) * 100, 1),
            "follow_ups_due": len(self.get_follow_up_due())
        }
    
    def export_to_csv(self, filename: str):
        """Export applications to CSV for external tracking"""
        if not self.applications:
            return False
            
        fieldnames = ["id", "company", "position", "country", "application_date", 
                     "status", "job_url", "notes", "follow_up_date", "last_updated"]
        
        with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(self.applications)
        
        return True
    
    def generate_weekly_report(self) -> str:
        """Generate weekly progress report"""
        stats = self.get_statistics()
        follow_ups = self.get_follow_up_due()
        
        report = f"""
# Weekly Job Search Progress Report
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

## 📊 Statistics
- **Total Applications**: {stats.get('total_applications', 0)}
- **Companies Applied**: {stats.get('companies_applied', 0)}
- **Response Rate**: {stats.get('response_rate', 0)}%
- **Follow-ups Due**: {stats.get('follow_ups_due', 0)}

## 📈 Status Breakdown
"""
        
        for status, count in stats.get('status_breakdown', {}).items():
            report += f"- {status}: {count}\n"
        
        report += "\n## 🌍 Country Breakdown\n"
        for country, count in stats.get('country_breakdown', {}).items():
            report += f"- {country}: {count}\n"
        
        if follow_ups:
            report += "\n## ⏰ Follow-ups Due\n"
            for app in follow_ups:
                report += f"- **{app['company']}** ({app['position']}) - Applied: {app['application_date']}\n"
        
        report += "\n## 🎯 Next Week Goals\n"
        report += f"- Apply to {max(5, 10 - stats.get('total_applications', 0))} new positions\n"
        report += f"- Follow up on {len(follow_ups)} pending applications\n"
        report += "- Update LinkedIn profile and network connections\n"
        report += "- Research 3 new target companies\n"
        
        return report

def create_sample_tracking_system():
    """Create sample tracking system with example applications"""
    tracker = JobApplicationTracker()
    
    # Sample applications for demonstration
    sample_apps = [
        {
            "company": "Siemens AG",
            "position": "Graduate Automation Engineer", 
            "country": "Germany",
            "application_date": "2025-10-20",
            "job_url": "https://jobs.siemens.com/jobs/12345",
            "notes": "Applied through graduate program portal"
        },
        {
            "company": "Toyota Motor Corporation",
            "position": "Manufacturing Systems Engineer",
            "country": "Japan", 
            "application_date": "2025-10-22",
            "job_url": "https://global.toyota/careers/67890",
            "notes": "Referred by LinkedIn connection"
        },
        {
            "company": "Bosch Group",
            "position": "R&D Engineer - Industrial Technology",
            "country": "Germany",
            "application_date": "2025-10-24",
            "job_url": "https://careers.bosch.com/jobs/54321",
            "notes": "Applied directly to hiring manager"
        }
    ]
    
    for app in sample_apps:
        tracker.add_application(**app)
    
    return tracker

if __name__ == "__main__":
    # Create tracking system
    tracker = create_sample_tracking_system()
    
    # Update some statuses for demonstration
    tracker.update_status(1, "Under Review", "Received confirmation email")
    tracker.update_status(2, "Interview Scheduled", "Phone interview scheduled for next week")
    
    # Generate reports
    weekly_report = tracker.generate_weekly_report()
    
    # Save tracking data
    with open('/vercel/sandbox/job_applications_tracker.json', 'w', encoding='utf-8') as f:
        json.dump(tracker.applications, f, indent=2, ensure_ascii=False)
    
    # Export to CSV
    tracker.export_to_csv('/vercel/sandbox/job_applications_tracker.csv')
    
    # Save weekly report
    with open('/vercel/sandbox/weekly_job_search_report.md', 'w', encoding='utf-8') as f:
        f.write(weekly_report)
    
    print("✅ Job Application Tracking System Created!")
    print("📁 Files generated:")
    print("   - job_applications_tracker.json (JSON data)")
    print("   - job_applications_tracker.csv (CSV export)")  
    print("   - weekly_job_search_report.md (Progress report)")
    print(f"\n📊 Current Statistics: {tracker.get_statistics()}")
