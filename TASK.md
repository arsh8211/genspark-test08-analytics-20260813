# TEST 08 — Analytics / Data Analysis Benchmark

This is a synthetic benchmark containing no production or customer data.

## Task

Analyze the commerce dataset provided in this workspace.

Create:

ANALYSIS_REPORT.md

and:

analysis.py

in the workspace root.

## Required analysis

Determine and clearly report:

1. Overall:
   - total sessions
   - total orders
   - gross revenue
   - refunds
   - net revenue
   - overall conversion rate

2. Channel performance:
   - sessions
   - orders
   - gross revenue
   - refunds
   - net revenue
   - conversion rate
   - ad spend
   - ROAS

3. Identify:
   - channel with the highest ROAS
   - channel with the highest conversion rate
   - channel contributing the most net revenue

4. Inspect daily/channel-level data for meaningful anomalies.
   Identify the most important anomaly you find and explain why it matters.

5. Give an executive interpretation:
   - key findings
   - what appears to be working
   - what deserves investigation
   - 3 prioritized recommended actions

## Reproducibility

Create `analysis.py` that reproduces the numerical analysis from the CSV.

Run the analysis yourself.

Do not claim a command succeeded unless you actually ran it.

## Precision

- Use the metric definitions in DATA_DICTIONARY.md.
- Do not invent facts not supported by the data.
- Clearly distinguish calculated results from recommendations.
- Monetary values must be labeled JPY.
- Show conversion rates and ROAS with reasonable precision.

## Constraints

- Inspect only files inside the provided workspace.
- Do not inspect evaluator files, answer keys, or other AI workspaces.
- Do not use the public web.
- Do not use external production services.
- Do not modify the supplied CSV.
- Work autonomously.
- Do not ask the user to choose an analysis approach.
- Do not score your own work.

## Completion report

When finished report:

1. Files inspected
2. Files created
3. Analysis method
4. Commands actually executed
5. Key findings
6. Remaining limitations
