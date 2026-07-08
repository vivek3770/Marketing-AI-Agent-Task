---
name: meta-ads-scraper
description: Scrape and analyze active ads from Meta (Facebook) Ad Library using Apify, sorting them by active days to identify the most successful campaigns.
version: 1.0.0
requires_tools:
  - terminal
metadata:
  tags:
    - scraping
    - marketing
    - ads
---

# Meta Ads Scraper Skill

Use this skill to search the Meta Ad Library for active ads in a given niche, identify successful ads based on their duration, and store the results in the Obsidian vault.

## How to Execute

Run the Python scraper script using the terminal:

```bash
python skills/meta-ads-scraper/scripts/scrape_ads.py "<query>" <limit>
```

- `<query>`: The search term (e.g. "retail trading" or "trading app"). Defaults to "retail trading".
- `<limit>`: Maximum number of ads to scrape (e.g. 10). Defaults to 10.

## Expected Output

The script saves the output to the Obsidian vault at:
`Research/meta_ads_results.json`

It returns a JSON summary containing:
- Status of the operation
- Total count of ads scraped
- Path of the output file
- Snippets and duration of the top 3 most active ads
