import requests
import os


TOKEN = os.getenv("TELEGRAM_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")


def send_job(job):

    def clean(val):
        return val if val else "Not specified"

    msg = f"""
🚀 AI Job Alert

💼 Role: {clean(job.get('job_title'))}

🏢 Company: {clean(job.get('company'))}
📍 Location: {clean(job.get('location'))}
💰 Salary: {clean(job.get('salary'))}
🧠 Experience: {clean(job.get('experience'))}

⏰ Posted: {clean(job.get('posted_time'))}
🏠 Mode: {clean(job.get('remote_or_onsite'))}

👤 Recruiter: {clean(job.get('recruiter_name'))}
🔗 Recruiter Profile: {clean(job.get('recruiter_profile'))}

📢 Post:
{clean(job.get('post_link'))}

📝 Apply:
{clean(job.get('apply_link'))}

📄 Description:
{clean(job.get('job_description'))[:200]}

---------------------------
"""

    requests.post(
        f"https://api.telegram.org/bot{TOKEN}/sendMessage",
        json={
            "chat_id": CHAT_ID,
            "text": msg
        }
    )