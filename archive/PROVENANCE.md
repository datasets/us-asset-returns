# Provenance: US asset returns

Frozen snapshot retrieved 10 December 2026 from Aswath Damodaran's public NYU Stern data site. Damodaran is the original publisher of this historical compilation; he draws on underlying financial data providers. This package extracts three series from his workbook rather than asserting direct reconstruction from the original securities records.

## Source and exact scope

Workbook: https://pages.stern.nyu.edu/~adamodar/pc/datasets/histretSP.xls . Associated table: https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/histretSP.html . Usage rules: https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datahistory.html . All three responses are archived with URL, retrieval date, byte size and SHA-256 in manifest.json.

The `Returns by year` worksheet has 98 annual observations, 1928–2025. Extract year column A and annual return fractions from B (large-cap stocks, including dividends), D (three-month Treasury bills) and E (ten-year Treasury bonds). Cumulative-value checks use I, K and L. Annual fractions are multiplied by 100 for percentage units; a nominal cumulative series compounds full-precision fractions from a base of 100 at the start of 1928. The archive retains the full original workbook as source evidence; the public CSV and charts are confined to those three series.

The workbook's `Explanations and FAQ` sheet governs interpretation. The stock series uses the S&P 500 from its 1957 introduction and earlier large-cap indices before that. Bills use the annual average three-month Treasury-bill rate as a return proxy, not an observed rolling investment strategy. The bond series estimates a return by repricing while holding maturity at ten years, not the return on a purchased bond whose remaining maturity falls to nine years. All values are nominal; the compounded values do not deduct inflation, taxes or trading costs. No forecast or investment recommendation is made.

The source table heading says 1928–2024 and the workbook's top update-date cell is stale, while its annual rows and summary explicitly extend through 2025. We use observed row coverage and the retrieval timestamp; we do not silently relabel those inconsistent upstream headers or treat the snapshot as 2026 annual returns.

The archived HTML table also differs numerically from the workbook: for example, 2025 stock returns are 17.78% in HTML versus 17.7236582376% in the workbook, and the stock cumulative value is $1,157,598.95 versus $1,157,009.0876. The bond cumulative endpoint differs as well. This package deliberately chooses the workbook as its sole numeric authority and does not splice the two vintages or claim that they agree. All 294 selected cumulative workbook cells independently match compounding of the corresponding annual return fractions. The source disagreement is retained in the archive and disclosed in the README.

## Terms and publication decision

Damodaran's usage page describes sharing processed data with no strings attached, welcomes use and makes acknowledgement optional. It also explains that commercial upstream data providers limit access to individual-company records. This package republishes the author's publicly shared aggregate historical series, not a reconstruction or release of restricted company-level data. Full attribution is retained.

No named Creative Commons licence or formal public-domain dedication appears on the inspected source. Under Factory's agent-decides factual-compilation policy, DataHub's structured compilation, documentation and derived columns are labelled CC BY 4.0, with the author's actual upstream usage statement retained. This label is not attributed to Damodaran and does not override any upstream rights. Decision recorded in factory-but.12.4.152 (review-after); no owner approval is required by the standing dataset scope. Primary author publication, explicit usage evidence and independent review satisfy this run's source gate.

Upkeep is frozen. Any future revision must capture the source again, check source semantics and terms, rebuild, obtain an independent check of headline figures and pass the data gate before publication. No scheduled refresh or social posting accompanies this package. Requests used a DataHub organisational user agent, with no personal user identity.
