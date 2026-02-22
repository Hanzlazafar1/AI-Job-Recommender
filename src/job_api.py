import os
from apify_client import ApifyClient
from dotenv import load_dotenv

load_dotenv()

apify_client = ApifyClient(os.getenv("APIFY_API_TOKEN"))

# fetching linked in jobs
def fetch_linked_jobs(search_query, location="Pakistan", rows=10):
    """
    Fetch jobs from LinkedIn using Apify.
    """
    try:
        run_input = {
            "title": search_query,
            "location": location,
            "rows": rows,
            "proxy": {
                "useApifyProxy": True,
                "apifyProxyGroups": ["RESIDENTIAL"],
            },
        }
        run = apify_client.actor("BHzefUZlZRKWxkTck").call(run_input=run_input)
        jobs = list(apify_client.dataset(run["defaultDatasetId"]).iterate_items())
        return jobs
    except Exception as e:
        print(f"❌ Error fetching LinkedIn jobs: {e}")
        return []

# fetching indeed jobs
def fetch_indeed_jobs(search_query, location="Pakistan", rows=10):
    """
    Fetch jobs from Indeed using Apify.
    """
    try:
        run_input = {
            "country": "pk" if location.lower() == "pakistan" else "us",
            "query": search_query,
            "location": location,
            "maxRows": rows,
            "sort": "relevance",
            "experience": "all",
        }

        # Run the Actor and wait for it to finish
        run = apify_client.actor("MXLpngmVpE8WTESQr").call(run_input=run_input)
        
        # Fetch Actor results
        jobs = list(apify_client.dataset(run["defaultDatasetId"]).iterate_items())
        return jobs
    except Exception as e:
        print(f"❌ Error fetching Indeed jobs: {e}")
        return []
