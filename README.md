# Fiverr Scraper API

Scrape Fiverr with a JSON API. This repo has working Python examples for DataGuru's Fiverr scraper APIs: Fiverr Gig Details and Fiverr Gig Search.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0012 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Fiverr APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Fiverr Gig Details](#fiverr-gig-details) | Get a Fiverr gig from its URL, including description, packages with prices and delivery times, gallery, FAQ, tags, rating breakdown, recent reviews and the seller's profile. | $0.0022 | [https://dataguru.cc/apis/fiverr-gig-details/](https://dataguru.cc/apis/fiverr-gig-details/) |
| [Fiverr Gig Search](#fiverr-gig-search) | Search Fiverr gigs by keyword and get matching services with titles, starting prices, delivery times, ratings, review counts, images, attributes and seller details. | $0.0012 | [https://dataguru.cc/apis/fiverr-gig-search/](https://dataguru.cc/apis/fiverr-gig-search/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/fiverr-scraper-api.git
cd fiverr-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py fiverr-gig-details
```

## Examples

Every example covers all 2 Fiverr APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O fiverr.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### Fiverr Gig Details

Get a Fiverr gig from its URL, including description, packages with prices and delivery times, gallery, FAQ, tags, rating breakdown, recent reviews and the seller's profile.

- Endpoint: `POST https://api.dataguru.cc/api/v1/fiverr/gigs/details`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/fiverr-gig-details/
- Documentation: https://dataguru.cc/documentation/fiverr-gig-details/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `gig_url` | string | yes | Full Fiverr gig URL (e.g. https://www.fiverr.com/thedesignaffair/design-minimalist-logo-design). |

**Response fields:** `gig_id`, `title`, `url`, `category`, `sub_category`, `description`, `price`, `currency`, `rating`, `reviews_count`, `orders_in_queue`, `saved_count`, `is_pro`, `packages`, `attributes`, `images`, `videos`, `faq`, `tags`, `summary`, `seller`, `reviews`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/fiverr/gigs/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"gig_url": "https://www.fiverr.com/thedesignaffair/design-minimalist-logo-design"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "gig_id": "1234567890",
  "title": "string",
  "url": "https://example.com/...",
  "category": "string",
  "sub_category": "string",
  "description": "string",
  "price": 0.0,
  "currency": "USD",
  "rating": 0.0,
  "reviews_count": 0,
  "orders_in_queue": 0,
  "saved_count": 0,
  "is_pro": false,
  "packages": [
    {
      "id": 0,
      "title": "string",
      "description": "string",
      "price": 0.0,
      "delivery_days": 0.0,
      "revisions": 0,
      "unlimited_revisions": false,
      "features": [
        "string"
      ],
      "extra_fast_delivery": {
        "price": 0.0,
        "delivery_days": 0.0
      }
    }
  ],
  "attributes": {},
  "images": [
    "string"
  ],
  "videos": [
    "string"
  ],
  "faq": [
    {
      "question": "string",
      "answer": "string"
    }
  ],
  "tags": [
    "string"
  ],
  "summary": [
    "string"
  ],
  "seller": {
    "username": "string",
    "display_name": "string",
    "url": "https://example.com/...",
    "one_liner": "string",
    "description": "string",
    "level": "string",
    "country_code": "string",
    "languages": [
      {
        "code": "string",
        "level": "string"
      }
    ],
    "member_since": "string",
    "response_time_hours": 0,
    "last_delivery": "string",
    "rating": 0.0,
    "reviews_count": 0,
    "completed_orders": 0,
    "is_pro": false,
    "is_verified": false,
    "is_on_vacation": false,
    "hourly_rate": 0.0,
    "skills": [
      "string"
    ],
    "certifications": [
      {
        "name": "string",
        "issuer": "string",
        "year": 0
      }
    ],
    "image": "string"
  },
  "reviews": {
    "average_rating": 0.0,
    "total_count": 0,
    "breakdown": {},
    "communication": 0.0,
    "quality_of_delivery": 0.0,
    "value_for_money": 0.0,
    "recent": [
      {
        "id": "1234567890",
        "rating": 0.0,
        "comment": "string",
        "username": "string",
        "country": "string",
        "country_code": "string",
        "date": "2026-01-01T12:00:00Z",
        "price_range": "string",
        "order_duration": "string",
        "repeat_buyer": false
      }
    ]
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Fiverr Gig Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Fiverr Gig Search

Search Fiverr gigs by keyword and get matching services with titles, starting prices, delivery times, ratings, review counts, images, attributes and seller details.

- Endpoint: `POST https://api.dataguru.cc/api/v1/fiverr/gigs/search`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/fiverr-gig-search/
- Documentation: https://dataguru.cc/documentation/fiverr-gig-search/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Maximum number of gigs to return (up to 96). Default: `24`. |
| `query` | string | yes | Service keywords, e.g. "logo design" |

**Response fields:** `query`, `search_url`, `total_results`, `returned_results`, `category`, `sub_category`, `results`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/fiverr/gigs/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "logo design"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "query": "string",
  "search_url": "https://example.com/...",
  "total_results": 0,
  "returned_results": 0,
  "category": "string",
  "sub_category": "string",
  "results": [
    {
      "gig_id": "1234567890",
      "title": "string",
      "url": "https://example.com/...",
      "price": 0.0,
      "currency": "USD",
      "delivery_days": 0,
      "packages_count": 0,
      "rating": 0.0,
      "reviews_count": 0,
      "image": "string",
      "images": [
        "string"
      ],
      "is_pro": false,
      "is_promoted": false,
      "is_fiverr_choice": false,
      "offers_consultation": false,
      "category_id": 0,
      "sub_category_id": 0,
      "attributes": {},
      "seller": {
        "username": "string",
        "display_name": "string",
        "url": "https://example.com/...",
        "level": "string",
        "country_code": "string",
        "is_online": false,
        "rating": 0.0,
        "reviews_count": 0,
        "languages": [
          "string"
        ],
        "hourly_rate": 0.0,
        "image": "string"
      },
      "position": 0
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Fiverr Gig Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
