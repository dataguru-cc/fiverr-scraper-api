# Fiverr Scraper API

Scrape Fiverr with a JSON API. This repo has working Python examples for DataGuru's Fiverr scraper APIs: Fiverr Gig Details and Fiverr Gig Search.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0011 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Fiverr APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Fiverr Gig Details](#fiverr-gig-details) | Get a Fiverr gig from its URL, including description, packages with prices and delivery times, gallery, FAQ, tags, rating breakdown, recent reviews and the seller's profile. | $0.0011 | [https://dataguru.cc/apis/fiverr-gig-details/](https://dataguru.cc/apis/fiverr-gig-details/) |
| [Fiverr Gig Search](#fiverr-gig-search) | Search Fiverr gigs by keyword and get matching services with titles, starting prices, delivery times, ratings, review counts, images, attributes and seller details. | $0.0013 | [https://dataguru.cc/apis/fiverr-gig-search/](https://dataguru.cc/apis/fiverr-gig-search/) |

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
- Price: $0.0011 per successful request ($1.10 per 1,000)
- Rate limit: 100 requests/minute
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
  "gig_id": "115722335",
  "title": "create minimalist logo design for your business",
  "url": "https://www.fiverr.com/thedesignaffair/design-minimalist-logo-design",
  "category": "Graphics & Design",
  "sub_category": "Logo Design",
  "description": "YOU ARE HERE! This simply means that you have a good eye for design :) Are you looking for a Unique Minimalist Logo Design for your brand?\n\nMy name is Nancy and I am a graphic designer based in India. I am an entrepreneur, wife, and mother of a wonderful daughter. I have specialized in logo design and branding since 2018. I love what I do :)\n\nMy Portfolio:\n-…",
  "price": 45.0,
  "currency": "USD",
  "rating": 4.8,
  "reviews_count": 12706,
  "orders_in_queue": 75,
  "saved_count": 14324,
  "is_pro": false,
  "packages": [
    {
      "id": 1,
      "title": "Chimp Pack - For Start-ups",
      "description": "3 Basic logo designs with transparent background",
      "price": 45.0,
      "delivery_days": 3.0,
      "revisions": 3,
      "unlimited_revisions": false,
      "features": [
        "Number of concepts included: 3",
        "Logo transparency",
        "Printable file",
        "Source file"
      ],
      "extra_fast_delivery": {
        "price": 35.0,
        "delivery_days": 1.0
      }
    },
    {
      "id": 2,
      "title": "Monkey Pack - Perfect Choice",
      "description": "4 Creative logo designs + with transparent background, social media kit &.AI .EPS source files",
      "price": 85.0,
      "delivery_days": 3.0,
      "revisions": null,
      "unlimited_revisions": true,
      "features": [
        "Number of concepts included: 4",
        "Logo transparency",
        "Vector file",
        "Printable file",
        "3D mockup"
      ],
      "extra_fast_delivery": {
        "price": 45.0,
        "delivery_days": 1.0
      }
    },
    {
      "id": 3,
      "title": "Gorilla Pack - Needed by Pro",
      "description": "5 Ultra HQ custom designs + Logo source files + Stationery Design + 3D mockup + Social media kit",
      "price": 155.0,
      "delivery_days": 3.0,
      "revisions": null,
      "unlimited_revisions": true,
      "features": [
        "Number of concepts included: 5",
        "Logo transparency",
        "Vector file",
        "Printable file",
        "3D mockup"
      ],
      "extra_fast_delivery": {
        "price": 65.0,
        "delivery_days": 1.0
      }
    }
  ],
  "attributes": {
    "Logo style": [
      "Minimalist"
    ],
    "Logo type": [
      "Pictorial",
      "Abstract",
      "Emblem"
    ],
    "File format": [
      "AI",
      "JPG",
      "PDF",
      "PNG",
      "PSD"
    ]
  },
  "images": [
    "https://fiverr-res.cloudinary.com/images/q_auto,f_auto/gigs/115722335/original/924a5447336ae5d2ad056ac62da33158bc01a1ec/design-minimalist-logo-design.jpg",
    "https://fiverr-res.cloudinary.com/images/q_auto,f_auto/gigs2/115722335/original/54b7357754767895aa3be9ed81bade43937a0be9/design-minimalist-logo-design.jpg",
    "https://fiverr-res.cloudinary.com/images/q_auto,f_auto/gigs3/115722335/original/eba525c0216f943884a2be83d8914bc835cef9a6/design-minimalist-logo-design.jpg"
  ],
  "videos": [
    "https://fiverr-res.cloudinary.com/video/upload/t_fiverr_hd/lk8ug9xlynza3ghifv8y"
  ],
  "faq": [
    {
      "question": "What is included in basic pack?",
      "answer": "In basic package, you will have 3 basic logo designs with 2 revisions and FREE SOURCE FILES TOO."
    },
    {
      "question": "How can I get started ?",
      "answer": "Its much easy ! After selecting best package from my gig, you will encounter some set of questions which will provide me perfect idea about your business/brand/website and ultimately will help me in designing great logo concept."
    },
    {
      "question": "What is Vector/Source Files?",
      "answer": "Source/vector files are the editable versions of the logo design. Generally, it can be opened from adobe illustrator which are highly scalable and used for editing & printing purpose without quality loss."
    }
  ],
  "tags": [
    "modern logo",
    "logo creation",
    "logo design",
    "minimalist logo",
    "logo design business"
  ],
  "summary": [
    "This service offers minimalist logo design for brands seeking clarity and impact.",
    "Clients value fast communication, multiple format options, and strong concept development.",
    "This freelancer demonstrates consistent quality with a 4.8 rating and extensive feedback.",
    "Additional branding scope includes brand identity after logo finalization, with refined rounds.",
    "Niche focus on minimalist, modern logos for varied industries and applications."
  ],
  "seller": {
    "username": "thedesignaffair",
    "display_name": "Nancy C",
    "url": "https://www.fiverr.com/thedesignaffair",
    "one_liner": "Exceptional Graphic Designer",
    "description": "Hi! I am Nancy, a freelance certified graphic designer based in India. I am bit of fun enthusiastic girl who loves hangout, coffees and travel across the globe. I am specialized in logo design and brand identity. I make sure I deliver beautiful and effective designs my service is fast, accurately and on brief. Please read my reviews to know what other clients think of me :)",
    "level": "Top Rated",
    "country_code": "IN",
    "languages": [
      {
        "code": "hi",
        "level": "fluent"
      },
      {
        "code": "en",
        "level": "fluent"
      }
    ],
    "member_since": "2018-08-13",
    "response_time_hours": 1,
    "last_delivery": "2026-12-15",
    "rating": 4.8,
    "reviews_count": 14454,
    "completed_orders": 31563,
    "is_pro": true,
    "is_verified": false,
    "is_on_vacation": false,
    "hourly_rate": 35.0,
    "skills": [
      "Adobe Illustrator",
      "Adobe Photoshop",
      "Logo design",
      "Graphic design",
      "Minimalist logo design"
    ],
    "certifications": [
      {
        "name": "The International English Language Test",
        "issuer": "british Council",
        "year": 2018
      },
      {
        "name": "Become A Graphic Designer",
        "issuer": "Lynda.com",
        "year": 2017
      }
    ],
    "image": "https://fiverr-res.cloudinary.com/image/upload/f_auto,q_auto,t_profile_original/v1/attachments/profile/photo/82bd5f95e0e8fabe2eecae70e93eaeca-1751959988997/750d77fa-8ad5-4dd9-986f-11697d321a24.jpg"
  },
  "reviews": {
    "average_rating": 4.8,
    "total_count": 12706,
    "breakdown": {
      "1": 61,
      "2": 78,
      "3": 163,
      "4": 952,
      "5": 11452
    },
    "communication": 4.8,
    "quality_of_delivery": 4.8,
    "value_for_money": 4.7,
    "recent": [
      {
        "id": "6b060ebd10c197433fe32cdb",
        "rating": 4,
        "comment": "I received a good logo that I'm happy with—it has a solid foundation and is well-executed. The logo was created without an AI. However, you can skip the mockups and social media bundle; for the social media, they just used AI. For the money, someone might say, “What did you expect?” but oh well—still, good work; it met my expectations exactly.\n\nThe only major points of criticism are really the…",
        "username": "nekolove164",
        "country": "Germany",
        "country_code": "DE",
        "date": "2026-11-26T04:52:04",
        "price_range": "$50-$100",
        "order_duration": "6 days",
        "repeat_buyer": false
      },
      {
        "id": "6ad0ad6c4e1a8649a28d0992",
        "rating": 5,
        "comment": "I asked for a logo for a motorcycle app and couldn't really explain what I\nwanted. Nancy figured it out anyway: five directions on the first round, and\none of them was the thing I had in my head but no words for :)\n\nAfter that it was easy. She listens instead of defending her work, and every\nround came back better than the last. At the end I sent her a long list of\nnitpicks and... she went…",
        "username": "j0hn_5mith",
        "country": "Czechia",
        "country_code": "CZ",
        "date": "2026-10-16T05:04:10",
        "price_range": "$50-$100",
        "order_duration": "6 days",
        "repeat_buyer": true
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
- Price: $0.0013 per successful request ($1.30 per 1,000)
- Rate limit: 100 requests/minute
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
  "query": "logo design",
  "search_url": "https://www.fiverr.com/search/gigs?query=logo%20design",
  "total_results": 352475,
  "returned_results": 24,
  "category": "Graphics & Design",
  "sub_category": "Logo Design",
  "results": [
    {
      "gig_id": "139772236",
      "title": "create a modern minimalist logo design for your brand",
      "url": "https://www.fiverr.com/farnaz_designer/do-modern-minimalist-logo-design",
      "price": 20,
      "currency": "USD",
      "delivery_days": 5,
      "packages_count": 3,
      "rating": 4.93,
      "reviews_count": 1818,
      "image": "https://fiverr-res.cloudinary.com/t_main1,q_auto,f_auto/gigs/139772236/original/2cfe6862f70011b7cd182814b8a82d03b012acd1.jpg",
      "images": [
        "https://fiverr-res.cloudinary.com/t_main1,q_auto,f_auto/gigs/139772236/original/2cfe6862f70011b7cd182814b8a82d03b012acd1.jpg",
        "https://fiverr-res.cloudinary.com/t_main1,q_auto,f_auto/gigs2/139772236/original/d0ed826470a211df64e75e174e7e74e51ed703d9.jpg",
        "https://fiverr-res.cloudinary.com/t_main1,q_auto,f_auto/gigs3/139772236/original/706f348f44f7991332b171e383e61aa033633ec4.jpg"
      ],
      "is_pro": false,
      "is_promoted": false,
      "is_fiverr_choice": false,
      "offers_consultation": false,
      "category_id": 3,
      "sub_category_id": 49,
      "attributes": {
        "style": [
          "flat_minimalist"
        ],
        "logo_type": [
          "wordmark",
          "pictorial",
          "abstract"
        ],
        "file_format": [
          "ai",
          "jpg",
          "pdf",
          "png",
          "psd"
        ]
      },
      "seller": {
        "username": "farnaz_designer",
        "display_name": "Farnaz",
        "url": "https://www.fiverr.com/farnaz_designer",
        "level": "Level 2",
        "country_code": "PK",
        "is_online": false,
        "rating": 4.91,
        "reviews_count": 1872,
        "languages": [
          "en",
          "ur",
          "de",
          "it",
          "fr"
        ],
        "hourly_rate": null,
        "image": "https://fiverr-res.cloudinary.com/t_profile_thumb,q_auto,f_auto/attachments/profile/photo/e580590ac99e5d1ebe993ef8d11dc124-1781217584120/2cef79e5-0b64-418b-bedf-fcbb82e6e7c8.jpg"
      },
      "position": 6
    },
    {
      "gig_id": "38884985",
      "title": "create custom business logo design and branding kit",
      "url": "https://www.fiverr.com/bilalhaider23/design-professional-logo-design",
      "price": 35,
      "currency": "USD",
      "delivery_days": 2,
      "packages_count": 3,
      "rating": 4.76,
      "reviews_count": 12703,
      "image": "https://fiverr-res.cloudinary.com/t_main1,q_auto,f_auto/gigs/38884985/original/e6d0ddf05d4763dfd57cbcdcf619a6596435bdd3.png",
      "images": [
        "https://fiverr-res.cloudinary.com/t_main1,q_auto,f_auto/gigs/38884985/original/e6d0ddf05d4763dfd57cbcdcf619a6596435bdd3.png",
        "https://fiverr-res.cloudinary.com/t_main1,q_auto,f_auto/gigs2/38884985/original/95b06faaed3f91617de2c12397c9a8886f00e5ca.png",
        "https://fiverr-res.cloudinary.com/t_main1,q_auto,f_auto/gigs3/38884985/original/aaeaa84c2fb4b18112a19d187b08051ba8d37134.png"
      ],
      "is_pro": false,
      "is_promoted": false,
      "is_fiverr_choice": false,
      "offers_consultation": true,
      "category_id": 3,
      "sub_category_id": 49,
      "attributes": {
        "style": [
          "hand_drawn"
        ],
        "logo_type": [
          "monogram",
          "wordmark",
          "pictorial"
        ],
        "file_format": [
          "ai",
          "jpg",
          "pdf",
          "png",
          "psd"
        ]
      },
      "seller": {
        "username": "bilalhaider23",
        "display_name": "Bilal H.",
        "url": "https://www.fiverr.com/bilalhaider23",
        "level": "Top Rated",
        "country_code": "PK",
        "is_online": true,
        "rating": 4.88,
        "reviews_count": 14512,
        "languages": [
          "en",
          "ar",
          "fr",
          "hi",
          "ur"
        ],
        "hourly_rate": 40.0,
        "image": "https://fiverr-res.cloudinary.com/t_profile_thumb,q_auto,f_auto/attachments/profile/photo/e43d761979556c510d45a784cfa2a56d-1788204881659/97db704d-2bf7-4938-8768-185807d657f5.jpg"
      },
      "position": 19
    },
    {
      "gig_id": "446990038",
      "title": "create hand drawn, vintage logo design and brand identity",
      "url": "https://www.fiverr.com/str_digo/create-a-hand-drawn-retro-badge-vintage-logo-design",
      "price": 45,
      "currency": "USD",
      "delivery_days": 1,
      "packages_count": 3,
      "rating": 4.87,
      "reviews_count": 963,
      "image": "https://fiverr-res.cloudinary.com/t_main1,q_auto,f_auto/gigs/446990038/original/b894a573446bfab9373fad168570c5ef73e960c0.jpg",
      "images": [
        "https://fiverr-res.cloudinary.com/t_main1,q_auto,f_auto/gigs/446990038/original/b894a573446bfab9373fad168570c5ef73e960c0.jpg",
        "https://fiverr-res.cloudinary.com/t_main1,q_auto,f_auto/gigs2/446990038/original/fef1529954d662049c7bab1d65ca303d5d0110ef.jpg",
        "https://fiverr-res.cloudinary.com/t_main1,q_auto,f_auto/gigs3/446990038/original/385d0c025a0edea4ee85a165648e73922c86053c.jpg"
      ],
      "is_pro": false,
      "is_promoted": false,
      "is_fiverr_choice": false,
      "offers_consultation": true,
      "category_id": 3,
      "sub_category_id": 49,
      "attributes": {
        "style": [
          "hand_drawn"
        ],
        "logo_type": [
          "pictorial",
          "mascot",
          "emblem"
        ],
        "file_format": [
          "ai",
          "jpg",
          "pdf",
          "png",
          "psd"
        ]
      },
      "seller": {
        "username": "str_digo",
        "display_name": "Digo",
        "url": "https://www.fiverr.com/str_digo",
        "level": "Top Rated",
        "country_code": "ID",
        "is_online": true,
        "rating": 4.98,
        "reviews_count": 3498,
        "languages": [
          "es",
          "fr",
          "de",
          "en",
          "id"
        ],
        "hourly_rate": null,
        "image": "https://fiverr-res.cloudinary.com/t_profile_thumb,q_auto,f_auto/attachments/profile/photo/1d2aa09fc3ae0098a92e3ea9a9c54d30-1753007193623/3b87b26f-3bc3-4c92-871f-c5abde436f31.jpeg"
      },
      "position": 24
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
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Direct Macro](https://github.com/dataguru-cc/direct-macro-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Taobao](https://github.com/dataguru-cc/taobao-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
