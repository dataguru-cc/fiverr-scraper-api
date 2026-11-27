"""Fiverr scraper API: DataGuru Python SDK example.

Runs DataGuru's Fiverr APIs and prints the JSON they return:
  - Fiverr Gig Details: $0.0022 per successful request ($2.20 per 1,000)
  - Fiverr Gig Search: $0.0012 per successful request ($1.20 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py fiverr-gig-details
"""
import json
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError

def fiverr_gig_details(dg):
    """Fiverr Gig Details: Get a Fiverr gig from its URL, including description, packages with prices and delivery times, gallery, FAQ, tags, rating breakdown, recent reviews and the seller's profile."""
    return dg.call(
        "fiverr-gig-details",
        gig_url="https://www.fiverr.com/thedesignaffair/design-minimalist-logo-design",
    )


def fiverr_gig_search(dg):
    """Fiverr Gig Search: Search Fiverr gigs by keyword and get matching services with titles, starting prices, delivery times, ratings, review counts, images, attributes and seller details."""
    return dg.call(
        "fiverr-gig-search",
        query="logo design",
    )


EXAMPLES = {
    "fiverr-gig-details": fiverr_gig_details,
    "fiverr-gig-search": fiverr_gig_search,
}
DEFAULT = ['fiverr-gig-details', 'fiverr-gig-search']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
