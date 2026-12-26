# RS DisplaceIQ v0.1

Python-based competitor displacement discovery and engineering screening prototype for Emerson Reliability Solutions. This is a demonstrator, not an approved product selector.

## Run

```bash
pip install -r requirements.txt
streamlit run app.py
```

## What it does
- Captures customer installed-base information.
- Produces a transparent, rule-based engagement priority score (not win probability).
- Identifies commercial discovery triggers such as modernization, diagnostics, integration and paid surveys.
- Generates an engineering verification checklist and a downloadable CSV report.
- Defaults every technical check to **Not verified**.

## What it does not do
- No verified Bently Nevada-to-AMS 6500 ATG cross-reference, BOM, module sizing, compatibility certification, or automated quotation.
- No actual installed-base database, CRM integration or pricing.
- No external uploads, cloud data transfer, or telemetry.

## Roadmap to business impact
1. Connect authorized installed-base and opportunity records, with customer permissions.
2. Add versioned, engineer-approved product capability tables and replacement constraints.
3. Add channel-by-channel migration mapper, wiring delta, outage risk and configurable BOM.
4. Connect approved price books and CRM to track qualified pipeline, proposal cycle time, win rate, and realized order value.
5. Introduce feedback from won/lost bids and validated project execution, with access controls.

## Safety and governance
Use only approved customer data. Product suitability must be signed off by qualified engineering. The score is a heuristic for engagement triage only.
