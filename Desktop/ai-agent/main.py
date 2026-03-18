from scraper import get_software_info
from tools import generate_summary
from formatter import save_to_md

def run_agent():
    software = input("Enter software name: ")

    print("Fetching data...")
    data = get_software_info(software)

    print("Generating AI response...")
    summary = generate_summary(data, software)

    print("Saving to Markdown...")
    file = save_to_md(summary, software)

    print(f"Done! File saved at {file}")

if __name__ == "__main__":
    run_agent()