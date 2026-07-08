import os
import sys
import json
import time
import subprocess
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

PYTHON_EXE = os.path.join(".venv", "Scripts", "python.exe")
HERMES_MODULE = "hermes_cli.main"

def run_hermes_cmd(args):
    cmd = [PYTHON_EXE, "-m", HERMES_MODULE] + args
    result = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    if result.returncode != 0:
        print(f"Error running {' '.join(cmd)}: {result.stderr}")
        return None
    return result.stdout.strip()

def initialize_kanban():
    print("Initializing Kanban board...")
    run_hermes_cmd(["kanban", "init"])
    print("Kanban board initialized.")

def create_task(title, body, assignee, idempotency_key, skills=None):
    args = [
        "kanban", "create", title,
        "--body", body,
        "--assignee", assignee,
        "--idempotency-key", idempotency_key,
        "--json"
    ]
    if skills:
        for skill in skills:
            args += ["--skill", skill]
            
    output = run_hermes_cmd(args)
    if not output:
        raise Exception(f"Failed to create task: {title}")
    
    task_data = json.loads(output)
    print(f"Task '{title}' created/resolved. ID: {task_data['id']}, Status: {task_data['status']}")
    return task_data["id"]

def link_tasks(parent_id, child_id):
    print(f"Linking parent {parent_id} to child {child_id}...")
    run_hermes_cmd(["kanban", "link", parent_id, child_id])

def get_tasks_status():
    output = run_hermes_cmd(["kanban", "list", "--json"])
    if not output:
        return []
    return json.loads(output)

def run_dispatcher_pass():
    print("Running dispatcher pass...")
    # Trigger one pass of the dispatcher
    output = run_hermes_cmd(["kanban", "dispatch"])
    if output:
        print(output)

def main():
    initialize_kanban()
    
    # 1. Create Market Analysis Task
    t1_id = create_task(
        title="Market Analysis and Competitor Research",
        body="Conduct market research on crowdwisdomtrading.com and its competitors. Draft a marketing strategy markdown document detailing current market positioning and recommendations. Save the final document to Research/marketing_strategy.md in the Obsidian vault.",
        assignee="marketingmanager",
        idempotency_key="cwt_marketing_strategy"
    )
    
    # 2. Create Meta Ads Scraping & Copywriting Task
    t2_id = create_task(
        title="Meta Ads Scraping and Copywriting",
        body="Use the meta-ads-scraper skill to scrape Meta Ads Library for 'retail trading' ads. Identify trader pain points and hooks. Draft ad copies for CrowdWisdomTrading using Nasdaq-100 (^NDX_2026-04-27.json) and Snowflake (SNOW_2026-04-27.json) consensus data as selling points. Save the scraped ads to Research/meta_ads_results.json and the final ad copy to Research/ad_scripts.md in the Obsidian vault.",
        assignee="adsmanager",
        idempotency_key="cwt_meta_ads",
        skills=["meta-ads-scraper"]
    )
    
    # 3. Create Influencer Discovery Task
    t3_id = create_task(
        title="Influencer Discovery and Outreach",
        body="Use the influencer-outreach skill to discover retail trading influencers with >200K subscribers. Draft highly personalized pitch messages asking their feedback on CrowdWisdomTrading's consensus model. Save the final JSON data to Research/influencer_data.json in the Obsidian vault.",
        assignee="influenceragent",
        idempotency_key="cwt_influencer_outreach",
        skills=["influencer-outreach"]
    )
    
    # 4. Create Campaign Launch Planner Task (depends on all parent tasks)
    t4_id = create_task(
        title="Campaign Launch Planner",
        body="Use the campaign-planner skill to synthesize all inputs (marketing_strategy.md, ad_scripts.md, and influencer_data.json) into a 14-day launch calendar, structured Twitter threads, Reddit posts, and a target influencer outreach tracker table. Save the final result to Campaigns/marketing_campaign.md in the Obsidian vault.",
        assignee="campaignagent",
        idempotency_key="cwt_campaign_launch",
        skills=["campaign-planner"]
    )
    
    # Link dependencies
    link_tasks(t1_id, t4_id)
    link_tasks(t2_id, t4_id)
    link_tasks(t3_id, t4_id)
    
    print("\nStarting the Kanban execution loop. Dispatching tasks...")
    
    while True:
        tasks = get_tasks_status()
        active_tasks = [t for t in tasks if t["status"] not in ["done", "archived"]]
        
        print("\n--- Board Status ---")
        for t in tasks:
            print(f"- [{t['status'].upper()}] {t['title']} (Assignee: {t['assignee']}, ID: {t['id']})")
            
        if not active_tasks:
            print("\nAll tasks completed successfully!")
            break
            
        # Check if any task is blocked or failed
        blocked_tasks = [t for t in active_tasks if t["status"] == "blocked"]
        if blocked_tasks:
            print(f"\nWarning: The following tasks are BLOCKED. Please resolve them: {[t['title'] for t in blocked_tasks]}")
            
        # Run dispatcher
        run_dispatcher_pass()
        
        # Sleep before the next pass
        print("Sleeping for 15 seconds...")
        time.sleep(15)

if __name__ == "__main__":
    main()
