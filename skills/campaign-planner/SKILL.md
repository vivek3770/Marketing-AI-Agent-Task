---
name: campaign-planner
description: Generate a comprehensive retail trading marketing launch calendar and social media campaign posts by analyzing competitors, target audience pain points, CWT prediction data, and target influencers.
version: 1.0.0
requires_tools:
  - file
metadata:
  tags:
    - campaign
    - content
    - marketing
---

# Campaign Planner Skill

Use this skill to synthesize all research findings (from prediction JSONs, scraped Meta ads, and influencer data) into an actionable campaign launch plan and draft social media copy (threads, posts) optimized for retail traders.

## Instructions for the Agent

1. **Read Inputs**:
   - Read the CWT consensus prediction files: `file1.json` and `file2.json` (or any json files in the workspace/scratch containing predictions).
   - Read the scraped Meta ads data from the Obsidian vault at: `Research/meta_ads_results.json`.
   - Read the influencer list from: `Research/influencer_data.json`.

2. **Analyze Content**:
   - Identify primary pain points of retail traders from competitor ads (e.g. FOMO, high risk, lack of solid data, emotional decisions).
   - Align these pain points with CrowdWisdomTrading's unique consensus data features (e.g., aggregating YouTube/Reddit consensus sentiment, calculating confidence levels, precise targets/stops).

3. **Generate Campaign Artifact**:
   - Create a new Markdown note inside the Obsidian vault under the campaigns directory:
     `Campaigns/marketing_campaign.md`
   
   The note MUST contain:
   - **Executive Summary**: Core campaign angle (e.g. "Wisdom of the Crowds vs. Market Noise").
   - **Pain Point Analysis**: Matrix of identified competitor ad hooks vs. CWT solutions.
   - **Ad Scripts**: Custom ad copy targeting retail traders, emphasizing the CWT Nasdaq-100 or Snowflake consensus signal.
   - **Social Launch Posts**:
     - A structured 4-part Twitter/X thread draft.
     - A Reddit post draft optimized for subreddits like `r/wallstreetbets` or `r/options` (respecting community guidelines, focused on the data-backed consensus concept).
   - **Outreach Tracker Table**: A structured markdown table summarizing target influencers, platform, subscriber count, and the status of the personalized outreach draft.
   - **14-Day Campaign Schedule**: Daily task plan (e.g. Day 1: Scrape ads, Day 2: Finalize copy, Day 3: Pitch influencers, etc.).

4. **Verify Output**:
   - Confirm that the note is fully populated, formatted cleanly, and written successfully.
