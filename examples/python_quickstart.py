#!/usr/bin/env python3
"""Quickstart examples for all 5 R7Lab 256MB pure-HTTP Apify Actors.

Usage:
  export APIFY_TOKEN="apify_api_..."
  python3 examples/python_quickstart.py
"""

import os
from apify_client import ApifyClient


def main() -> None:
    token = os.environ["APIFY_TOKEN"]
    client = ApifyClient(token)

    examples = [
        (
            "r7lab/geo-aeo-llms-auditor",
            {"urls": ["https://stripe.com", "https://openai.com"], "includePqcTls": True},
        ),
        (
            "r7lab/prediction-markets-arb-api",
            {"mode": "arbitrage", "venues": ["kalshi", "polymarket", "manifold"], "minArbSpreadPct": 3.0},
        ),
        (
            "r7lab/trustmrr-revenue-scraper",
            {"mode": "for_sale", "maxMultiple": 4.0, "maxItems": 20},
        ),
        (
            "r7lab/naver-blog-finance-scraper",
            {"mode": "finance_stock", "stockCodes": ["005930", "000660"]},
        ),
        (
            "r7lab/musinsa-commerce-scraper",
            {"mode": "rankings", "categoryCode": "000", "gender": "A", "maxItems": 20},
        ),
    ]

    for actor_id, run_input in examples:
        run = client.actor(actor_id).call(run_input=run_input, memory_mbytes=256)
        items = list(client.dataset(run["defaultDatasetId"]).iterate_items())
        print(f"{actor_id}: status={run['status']} items={len(items)}")


if __name__ == "__main__":
    main()
