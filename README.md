<p align="center">
  <img src="https://mellowdata.net/logo.png" alt="Mellow Data logo" width="72" height="72">
</p>

# US State DOT Highway Bid Tabs & Unit Prices Sample Dataset

Sample of itemized US State DOT highway and bridge bid tabulations (FDOT, VDOT, NYSDOT) with contractor unit prices plus quantities and vendor rankings.

This repository contains a **75-row sample** (`data/sample.csv`, `data/sample.parquet`, `data/sample.jsonl`) from the live Mellow Data database (**34,396 records**; query `GET https://api.mellowdata.net/v1/health` for exact live counts).

**Direct REST API & Remote MCP (Mellow Data):** [https://mellowdata.net](https://mellowdata.net) (`https://api.mellowdata.net/v1/dot-bids` | `https://api.mellowdata.net/mcp`)

**Apify Store Actor:** [https://apify.com/mellowbot/us-state-dot-bid-tabs-unit-prices](https://apify.com/mellowbot/us-state-dot-bid-tabs-unit-prices) ($18 / 1,000 records)

## Common Use Cases

- Benchmark regional asphalt and concrete plus structural steel unit prices
- Analyze contractor win rates and bid spread against state engineer estimates
- Track civil infrastructure material inflation across state highway lettings

## Schema (19 columns in sample)

`state`, `agency`, `contract_id`, `letting_date`, `county`, `district`, `contractor_name`, `vendor_rank`, `is_winning_bid`, `pay_item_code`, `item_description`, `quantity`, `unit`, `unit_price_usd`, `extended_amount_usd`, `vendor_total_bid_usd`, `pct_of_low_bid`, `arithmetic_verified`, `extraction_method`

See `schema/record.schema.json` (JSON Schema Draft-07) and `examples/models.py` for typed Python bindings.

## Sample Preview (first 5 rows)

| state | agency | contract_id | letting_date | county | district |
| --- | --- | --- | --- | --- | --- |
| FL | FDOT | T1937 | 2026-10-28 | HARDEE | District 1 |
| FL | FDOT | T1937 | 2026-10-28 | HARDEE | District 1 |
| FL | FDOT | T2A84 | 2026-10-28 | PUTNAM | District 2 |
| FL | FDOT | T1937 | 2026-10-28 | HARDEE | District 1 |
| FL | FDOT | T1937 | 2026-10-28 | HARDEE | District 1 |

## Query the Sample Locally with DuckDB

```sql
SELECT * FROM 'data/sample.parquet' LIMIT 10;
```

## Query the Full Live Dataset via Apify Standby HTTP or MCP

Connect any OAuth MCP client (Claude Desktop or ChatGPT) to `https://mcp.apify.com?tools=mellowbot/us-state-dot-bid-tabs-unit-prices` or call the immutable Actor Standby endpoint directly:

```bash
curl -X POST "https://S6GOlHjpacjcnw8d5.apify.actor/query" \
  -H "Authorization: Bearer $APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"state": "FL", "recordType": "pay_item", "maxItems": 25}'
```

### Streamable HTTP MCP Tool Call (`query_us_dot_bid_tabs`)

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "query_us_dot_bid_tabs",
    "arguments": {
  "state": "FL",
  "recordType": "pay_item",
  "maxItems": 25
}
  }
}
```

## Included Code Artifacts & Automation Templates

- `server.json` (Official MCP Registry manifest using immutable Actor ID URL)
- `schema/record.schema.json` (JSON Schema Draft-07 record contract)
- `examples/models.py` (typed Python loader for CSV samples)
- `examples/load_pandas.py` (Pandas Parquet loader)
- `examples/clay_byok.json` (Clay HTTP API enrichment config under 200 KB)
- `workflows/n8n_mcp_workflow.json` (ready to import into n8n)
- `workflows/make_http_blueprint.json` (ready to import into Make.com)

## Access the Full Dataset

- Apify Store Actor & Interactive Input UI: https://apify.com/mellowbot/us-state-dot-bid-tabs-unit-prices
- Apify LLM Markdown Spec (for Clay Sculptor / agents): https://apify.com/mellowbot/us-state-dot-bid-tabs-unit-prices.md
- Apify MCP Server Registry: https://mcp.apify.com?tools=mellowbot/us-state-dot-bid-tabs-unit-prices
- Mellow Data Portal & Direct API Keys: https://mellowdata.net
- Direct Edge REST Endpoint: `https://api.mellowdata.net/v1/dot-bids` (health: `https://api.mellowdata.net/v1/health`)
- Direct Remote MCP Endpoint: `https://api.mellowdata.net/mcp`
- Support: `hello@mellowdata.net`
