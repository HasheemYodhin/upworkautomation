# Upwork Automation: Quick Setup Guide for Hasheem

This guide outlines exactly how to set up and run your automated Upwork job scraper and cover letter generator.

## 1. Prerequisites
Ensure you have the following installed:
- **Python 3.14** (or similar)
- **Google Chrome** (latest version)

## 2. Setting Up Credentials
Open the file named `.env` in the root folder and ensure it contains your keys and credentials exactly like this:

```env
TAVILY_API_KEY="your_tavily_key"
GOOGLE_API_KEY="your_google_key"
GROQ_API_KEY="your_groq_key"
OPENAI_API_KEY="your_openai_key"

# Upwork Login Credentials (MUST BE ACCURATE)
UPWORK_USERNAME=hasheem459@gmail.com
UPWORK_PASSWORD=Hasheem@034
```

## 3. Customizing Your Profile
Open `files/profile.md` and update it with your:
- Professional Bio
- Technical Skills (Automation, DevOps, etc.)
- Specific experience (11 years of experience)
- Achievements and Projects

*The AI uses this file to write your cover letters. If this file is empty, your cover letters will look generic.*

## 4. Running the Automation
Open your terminal in VS Code and run:

```powershell
py main.py
```

### The Process:
1.  **Stealth Login**: The script will launch an isolated Chrome browser.
2.  **Auto-Login**: It will automatically enter your email and password.
3.  **Manual Check**: If Upwork sends a **Verification Code** to your email or shows a **Captcha**, type it manually into the Chrome window.
4.  **Wait for Jobs**: Once you see the job list in Chrome, come back to the terminal and press **ENTER**.
5.  **AI Results**: The AI (GPT-4o-mini) will classify the jobs and save tailored cover letters to `files/cover_letter.txt`.

## 5. Troubleshooting
- **Chrome Error**: If it says "Could not open Chrome," make sure no other "Stealth Browser" windows are still open from a previous crash.
- **Rate Limit**: If you get a Groq error, don't worry—the script is now set to use OpenAI (GPT-4o-mini) as a backup to ensure it keeps running.
- **Missing Jobs**: If it finds 0 jobs, try changing the `job_title` variable inside `main.py` (line 46) to a broader term.

---
**Happy Job Hunting, Hasheem!**
