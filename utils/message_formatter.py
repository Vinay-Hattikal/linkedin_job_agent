def format_jobs(jobs):

    if not jobs:
        return "❌ No relevant jobs found."

    message = "🚀 *AI Job Alert*\n\n"

    for i, job in enumerate(jobs[:10], start=1):

        message += f"""
{i}️⃣ *{job.get("job_title","")}*

🏢 Company: {job.get("company","")}
📍 Location: {job.get("location","")}
💰 Salary: {job.get("salary","Not mentioned")}
🧠 Experience: {job.get("experience","")}
⏰ Posted: {job.get("freshness","")}
🏠 Mode: {job.get("remote","")}

👤 Recruiter: {job.get("recruiter_name","")}
🔗 Recruiter Profile:
{job.get("recruiter_profile","")}

📢 Recruiter Post:
{job.get("recruiter_post","")}

📝 Apply:
{job.get("apply_link","")}

📄 Description:
{job.get("job_description","")[:200]}

--------------------------------
"""

    return message