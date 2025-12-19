"""
Test script with sample Upwork jobs for Senior Automation Engineer (11 years exp)
"""
from dotenv import load_dotenv
from src.utils import read_text_file, save_jobs_to_file
from src.graph import UpworkAutomationGraph

# Load environment variables
load_dotenv()

# Sample Upwork job listings for Senior Automation testing
sample_jobs = [
    {
        'title': 'QA Automation Architect for Enterprise SaaS Migration',
        'link': 'https://www.upwork.com/jobs/seniorqa1',
        'description': 'We are looking for a Principal SDET to design a testing strategy for our migration from microservices to a unified platform. Need expert knowledge in Playwright, TypeScript, and Docker. You will be responsible for framework architecture, parallel execution setup, and mentoring our junior QA team.',
        'job_type': 'Hourly',
        'experience_level': 'Expert',
        'budget': '$80-$130/hr'
    }
]

if __name__ == "__main__":
    print("Testing with Senior Automation sample Upwork jobs...\n")

    # Save sample jobs to file
    save_jobs_to_file(sample_jobs, './files/upwork_job_listings.txt')

    # Load profile
    profile = read_text_file("./files/profile.md")

    # Create bot
    bot = UpworkAutomationGraph(profile, num_jobs=3)

    # Manually run the workflow with sample data
    job_listings_str = "\n".join(map(str, sample_jobs))

    state = {
        "job_title": "Senior Automation Engineer (Test)",
        "scraped_jobs_list": job_listings_str,
        "matches": [],
        "job_description": "",
        "cover_letter": "",
        "num_matches": 0
    }

    print("Sample jobs loaded")
    print("\nClassifying jobs with AI...")
    state = bot.classify_scraped_jobs(state)

    print("\nChecking for matches...")
    state = bot.check_for_job_matches(state)

    if len(state['matches']) > 0:
        print(f"\nFound {len(state['matches'])} matching jobs!")
        print("\nGenerating cover letters...\n")

        # Generate cover letters for all matches
        while len(state['matches']) > 0:
            state = bot.generate_cover_letter(state)
            state = bot.save_cover_letter(state)

        print("\nDone! Cover letters saved to: files/cover_letter.txt")
        print("\nYou can now review the generated cover letters.")
    else:
        print("\nNo matching jobs found")
