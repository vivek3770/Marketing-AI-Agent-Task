import os
import sys
import json
from datetime import datetime
from dotenv import load_dotenv
from apify_client import ApifyClient

# Load environment variables
load_dotenv()

APIFY_TOKEN = os.getenv("APIFY_API_TOKEN")
VAULT_PATH = os.getenv("OBSIDIAN_VAULT_PATH", "./obsidian_vault")

if not APIFY_TOKEN:
    print("Error: APIFY_API_TOKEN is not set in environment or .env file.")
    sys.exit(1)

client = ApifyClient(APIFY_TOKEN)

def scrape_meta_ads(query="retail trading", limit=10):
    print(f"Starting Apify scraper for query: '{query}' with limit: {limit}...")
    
    # Construct Meta Ads Library URL
    # Format: https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=ALL&q=QUERY
    encoded_query = query.replace(" ", "%20")
    search_url = f"https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=ALL&q={encoded_query}&search_type=keyword_unordered&media_type=all"
    
    run_input = {
        "startUrls": [{"url": search_url}],
        "resultsLimit": limit,
        "mode": "canonical"
    }
    
    try:
        # Call the apify/facebook-ads-scraper actor
        run = client.actor("apify/facebook-ads-scraper").call(run_input=run_input)
        print(f"Actor run finished. ID: {run.get('id')}. Fetching dataset items...")
        
        # Get dataset items
        dataset_items = list(client.dataset(run["defaultDatasetId"]).list_items().items)
        print(f"Retrieved {len(dataset_items)} ads from Apify.")
        
        processed_ads = []
        for item in dataset_items:
            # Extract relevant fields
            ad_id = item.get("adId") or item.get("id")
            page_name = item.get("pageName") or item.get("publisherPlatform")
            ad_text = item.get("adTexts", [""])[0] if item.get("adTexts") else item.get("title", "")
            if not ad_text and item.get("description"):
                ad_text = item.get("description")
                
            start_date_str = item.get("startDate") or item.get("adStartDate")
            days_active = 0
            if start_date_str:
                try:
                    # Date format from Meta Ads is usually YYYY-MM-DD
                    start_date = datetime.strptime(start_date_str[:10], "%Y-%m-%d")
                    days_active = (datetime.now() - start_date).days
                except Exception:
                    pass
            
            # An ad is considered "successful" if it's been active for a longer time
            processed_ads.append({
                "ad_id": ad_id,
                "page_name": page_name,
                "ad_copy": ad_text,
                "start_date": start_date_str,
                "days_active": max(0, days_active),
                "platforms": item.get("publisherPlatforms", []),
                "ad_creative_link": item.get("adCreativeLink") or item.get("snapshotUrl") or ""
            })
            
        # Sort by days active descending (proxy for success)
        processed_ads.sort(key=lambda x: x["days_active"], reverse=True)
        
        # Save to research folder in Obsidian Vault
        os.makedirs(os.path.join(VAULT_PATH, "Research"), exist_ok=True)
        output_file = os.path.join(VAULT_PATH, "Research", "meta_ads_results.json")
        
        with open(output_file, "w", encoding="utf-8") as f:
            json.dump(processed_ads, f, indent=2, ensure_ascii=False)
            
        print(f"Successfully saved {len(processed_ads)} processed ads to {output_file}")
        
        # Return summary
        summary = {
            "status": "success",
            "count": len(processed_ads),
            "saved_to": output_file,
            "top_ads_summary": [
                {
                    "page_name": ad["page_name"],
                    "days_active": ad["days_active"],
                    "snippet": ad["ad_copy"][:150] + "..." if ad["ad_copy"] else ""
                } for ad in processed_ads[:3]
            ]
        }
        return json.dumps(summary, indent=2)
        
    except Exception as e:
        error_msg = f"Error running Apify scraper: {str(e)}"
        print(error_msg)
        return json.dumps({"status": "error", "message": error_msg})

if __name__ == "__main__":
    query = sys.argv[1] if len(sys.argv) > 1 else "retail trading"
    limit = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    result = scrape_meta_ads(query, limit)
    print(result)
