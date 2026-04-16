import schedule
import time
from load_data import run_pipeline
from export_to_excel import main as generate_report

def job():
    print("🚀 Running Automated Pipeline...")
    
    run_pipeline()          # Fetch + store data
    generate_report()       # Generate Excel dashboard

    print("✅ Automation completed!")

schedule.every(1).minutes.do(job)
print("⏳ Scheduler started...")

while True:
    schedule.run_pending()
    time.sleep(60)