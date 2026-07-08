---
name: influencer-outreach
description: Find and analyze popular retail trading influencers (>200K subscribers) and draft personalized cold outreach messages utilizing Gemini Search Grounding.
version: 1.0.0
requires_tools:
  - terminal
metadata:
  tags:
    - influencers
    - outreach
    - marketing
---

# Influencer Outreach Skill

Use this skill to identify major influencers in the retail trading niche and automatically draft personalized, context-specific outreach messages asking their opinion on crowdwisdomtrading.com.

## How to Execute

Run the Python finder script using the terminal:

```bash
python skills/influencer-outreach/scripts/find_influencers.py "<niche>" "<min_subscribers>"
```

- `<niche>`: The target niche (e.g. "retail trading" or "stock options"). Defaults to "retail trading".
- `<min_subscribers>`: The subscriber threshold (e.g. "200K"). Defaults to "200K".

## Expected Output

The script saves the output to the Obsidian vault at:
`Research/influencer_data.json`

It returns a JSON summary containing:
- Status of the operation
- Total count of influencers discovered
- Path of the output file
- List of the influencer names and subscriber counts
