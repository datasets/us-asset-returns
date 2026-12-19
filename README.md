$100 put into US stocks at the start of 1928 would have grown to about $1.2 million by the end of 2025 with dividends reinvested, against about $7,700 in 10-year Treasury bonds. Annual US large-cap stock returns, a Treasury-bill rate proxy and a modelled Treasury-bond return from Aswath Damodaran's historical workbook. The package contains 98 years, 1928–2025, for each of three series, plus their compounded indexes. The three series have different constructions; their definitions matter when comparing them.

## What stands out

In 2022, stocks including dividends fell about 18%, and the author's 10-year Treasury-bond estimate also fell about 18%. It was the worst year for the bond model in this 1928–2025 archive.

Starting at 100 in early 1928, the compounded stock series reached about 1.2 million at the end of 2025, compared with about 7,700 for the bond model and 2,600 for the bill-rate proxy. These are nominal mathematical paths under the source definitions, before fees and taxes; the bill and bond lines are not direct records of investable portfolios.

## Data and definitions

- [Annual series CSV](https://datahub.io/core/us-asset-returns/_r/-/data/annual-returns.csv): one row per year and asset, with the original decimal fraction, the percentage value and the year-end compounded index.
- [Asset definitions CSV](https://datahub.io/core/us-asset-returns/_r/-/data/assets.csv): the three identifiers, names and construction notes.

| Asset | What the source measures |
| --- | --- |
| `stocks` | Large-cap US stock returns including dividends. The S&P 500 began in 1957; earlier observations are the author's backfill using other large-company indexes. |
| `treasury_bills` | The annual average 3-month Treasury-bill rate, used by the author as a return proxy. It is not a realized return from repeatedly buying and rolling bills. |
| `treasury_bonds` | The author's return model based on repricing a 10-year Treasury using changing yields and including coupon income while keeping maturity at 10 years. It is not a coupon yield or the holding-period return of one bond that ages from ten to nine years. |

Definitions come from the workbook's `Explanations and FAQ` sheet. The modelled bond series resets maturity for consistency; we retain the author's calculated values rather than substitute another bond-return calculation. All values are nominal, not inflation-adjusted. This package contains no forecasts.

## Method and coverage

The numeric authority is the frozen `histretSP.xls` workbook's `Returns by year` sheet. We extract the stock, bill and Treasury-bond columns only. There are 294 annual observations, no missing selected values and no interpolation.

`return_fraction` preserves the workbook's full-precision numeric value; `return_percent = 100 × return_fraction`. The compounded index starts at 100 at the beginning of 1928 and multiplies by `1 + return_fraction` each year. The 1928 row is therefore the end-of-1928 value, not the starting baseline. The source assumes reinvestment of distributions in compounding; compounding the average bill-rate proxy remains an illustration rather than a realized rolling-bill return. No fees or taxes are deducted.

All 294 independently computed cumulative values agree with the workbook's cumulative columns. The original workbook is retained so users can inspect definitions and calculations; this package does not independently reconstruct the author's upstream stock indexes or bond model.

**The linked HTML table differs from this workbook.** For example, its 2025 stock return is 17.78%, while the workbook value is about 17.72%. We do not splice the two sources or claim they agree. The workbook's update-date cell and the HTML page title are also stale relative to the observations, so coverage is determined from the actual year rows, ending in 2025.

## Source and licence

Source: Aswath Damodaran, NYU Stern, [historical returns workbook](https://pages.stern.nyu.edu/~adamodar/pc/datasets/histretSP.xls), with [author data page](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/histretSP.html) and explanations inside the workbook. Retrieved December 10, 2026. Please retain this attribution when reusing the data.

The author's [usage page](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datahistory.html) permits broad reuse without conditions and says acknowledgement is optional; it does not specify a standard licence. DataHub offers its structured compilation and contributions under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) to the extent it holds rights in them. This is not a claim that the author issued the workbook under CC BY 4.0. The original usage terms are retained alongside the source files.

This is a **frozen snapshot** dated December 10, 2026, with observations through 2025. It is not updated automatically. Archived source bytes, usage terms, checksums and provenance are available in the [GitHub repository](https://github.com/datasets/us-asset-returns).

## Reproduce

The build uses Python 3 and the pinned `xlrd` reader for the legacy `.xls` workbook:

```sh
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python build.py
node scripts/validate-datapackage.mjs .
node scripts/dataset-check.mjs . --new
```

The build is offline. It verifies source hashes, a separately pinned workbook checksum, sheet and column definitions, complete annual coverage, unique keys, full-precision source anchors and every compounded value against the workbook. The CSVs use UTF-8 and LF line endings. Future captures require explicit source retrieval and review of the definitions, workbook checksum, coverage, provenance and headline facts before publishing a new frozen snapshot.
