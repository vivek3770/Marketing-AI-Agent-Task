import os
import sys
import json
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Load environment variables
load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
VAULT_PATH = os.getenv("OBSIDIAN_VAULT_PATH", "./obsidian_vault")

if not GOOGLE_API_KEY:
    print("Error: GOOGLE_API_KEY is not set in environment or .env file.")
    sys.exit(1)

# Initialize GenAI Client
client = genai.Client(api_key=GOOGLE_API_KEY)

def find_influencers(niche="retail trading", min_subscribers="200K"):
    print(f"Finding influencers in '{niche}' with >{min_subscribers} subscribers/followers using Gemini Search Grounding...")
    
    prompt = (
        f"Find 5 popular, real influencers/content creators in the '{niche}' niche on YouTube, X (Twitter), Instagram, or TikTok "
        f"who have more than {min_subscribers} subscribers/followers. For each influencer, provide:\n"
        f"1. Name\n"
        f"2. Platform\n"
        f"3. Handle or Channel URL\n"
        f"4. Approximate subscriber/follower count\n"
        f"5. Main focus / niche description\n"
        f"6. A highly personalized, professional cold outreach message drafting a pitch to ask their opinion about crowdwisdomtrading.com. "
        f"The pitch should reference what they focus on and ask for their expert feedback on crowdwisdomtrading.com's aggregate market sentiment and consensus model.\n\n"
        f"Ensure all links and names are accurate and verified. Return the result strictly as a JSON array of objects with the following keys: "
        f"\"name\", \"platform\", \"url\", \"subscribers\", \"focus\", \"outreach_draft\"."
    )
    
    try:
        # Generate content with Google Search grounding and JSON mode
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt,
            config=types.GenerateContentConfig(
                tools=[types.Tool(google_search=types.GoogleSearch())],
                response_mime_type="application/json",
            )
        )
        
        # Parse the JSON response
        text_content = response.text.strip()
        
        # Clean potential markdown wrapping
        if text_content.startswith("```json"):
            text_content = text_content[7:]
        if text_content.endswith("```"):
            text_content = text_content[:-3]
        text_content = text_content.strip()
        
        influencer_list = json.loads(text_content)
        print(f"Discovered {len(influencer_list)} influencers.")
        
        # Save to research folder in Obsidian Vault
        os.makedirs(os.path.join(VAULT_PATH, "Research"), exist_ok=True)
        output_file = os.path.join(VAULT_PATH, "Research", "influencer_data.json")
        
        with open(output_file, "w", encoding="utf-8") as f:
            json.dump(influencer_list, f, indent=2, ensure_ascii=False)
            
        print(f"Successfully saved influencer data to {output_file}")
        
        # Return summary
        summary = {
            "status": "success",
            "count": len(influencer_list),
            "saved_to": output_file,
            "influencers": [
                {
                    "name": inf.get("name"),
                    "platform": inf.get("platform"),
                    "subscribers": inf.get("subscribers")
                } for inf in influencer_list
            ]
        }
        return json.dumps(summary, indent=2)
        
    except Exception as e:
        error_msg = f"Error finding influencers: {str(e)}"
        print(error_msg)
        return json.dumps({"status": "error", "message": error_msg})

if __name__ == "__main__":
    niche = sys.argv[1] if len(sys.argv) > 1 else "retail trading"
    min_subs = sys.argv[2] if len(sys.argv) > 2 else "200K"
    result = find_influencers(niche, min_subs)
    print(result)
