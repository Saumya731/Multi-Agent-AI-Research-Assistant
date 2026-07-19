from tools.search import web_search
from agents.researcher import researcher
from agents.writer import write_report
from agents.summarizer import summarizer
from agents.reviewer import reviewer

# Ask user for research topic
topic = input("Research Topic: ")

print("\nSearching Internet...\n")

# Step 1: Search the Internet
results = web_search(topic)

# Step 2: Generate Research
research = researcher(topic, results)

print("\nWriting Professional Report...\n")

# Step 3: Write Professional Report
final_report = write_report(topic, research)

print("\nReviewing Report...\n")

# Step 4: Review Report
reviewed_report = reviewer(final_report)

# Extract text if reviewer returns a list
if isinstance(reviewed_report, list):
    reviewed_report = reviewed_report[0]["text"]

print("\n========== RESEARCH REPORT ==========\n")
print(reviewed_report)

print("\n========== SUMMARY ==========\n")

# Step 5: Generate Summary
summary = summarizer(reviewed_report)

# Extract text if summarizer returns a list
if isinstance(summary, list):
    summary = summary[0]["text"]

print(summary)