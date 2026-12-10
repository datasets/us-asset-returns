"""Offline build of the frozen Damodaran annual stock, bill and bond series.
Source: https://pages.stern.nyu.edu/~adamodar/pc/datasets/histretSP.xls
Retrieved 2026-12-10; upstream terms (not a standard licence):
https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datahistory.html
"""
from pathlib import Path
import csv
import hashlib
import json
import math
import xlrd

ROOT = Path(__file__).resolve().parent
manifest = json.loads((ROOT/'archive/manifest.json').read_text())
assert {entry['file'] for entry in manifest} >= {'histretSP.xls', 'source-table.html', 'usage-rules.html'}
for entry in manifest:
    raw = (ROOT/'archive'/entry['file']).read_bytes()
    assert len(raw) == entry['bytes'], f"Source byte count changed: {entry['file']}"
    assert hashlib.sha256(raw).hexdigest() == entry['sha256'], f"Source checksum changed: {entry['file']}"
raw = (ROOT/'archive/histretSP.xls').read_bytes()
assert hashlib.sha256(raw).hexdigest() == '28b8110916a15a4dcc11c87c6422510704608ddedcdfa67a1298abdc22e49c69', 'Frozen workbook changed; independently review a new snapshot'
workbook = xlrd.open_workbook(file_contents=raw)
sheet = workbook.sheet_by_name('Returns by year')
headers = [r for r in range(sheet.nrows) if sheet.cell_value(r, 0) == 'Year' and sheet.cell_value(r, 1) == 'S&P 500 (includes dividends)']
assert len(headers) == 1, 'Expected one annual-return header'
header = headers[0]
expected_headers = {0:'Year', 1:'S&P 500 (includes dividends)', 3:'3-month T.Bill', 4:'US T. Bond (10-year)', 8:'S&P 500 (includes dividends)3', 10:'3-month T.Bill4', 11:'US T. Bond5'}
for column, expected in expected_headers.items():
    assert sheet.cell_value(header, column) == expected, f'Column definition changed at {column+1}'
assert 'Value of $100 invested at start of 1928 in' == sheet.cell_value(header-1, 8)
assets = [
    {'asset':'stocks', 'label':'US large-cap stocks, including dividends', 'interpretation':'S&P 500 from 1957; earlier large-company indexes backfilled by the author. Annual price change plus dividends; distributions reinvested for compounding.'},
    {'asset':'treasury_bills', 'label':'3-month Treasury bill annual-average-rate proxy', 'interpretation':'Annual average 3-month Treasury bill rate used as a return proxy, not a realized rolling-bill investment return. Compounding this proxy is illustrative.'},
    {'asset':'treasury_bonds', 'label':'10-year Treasury bond model', 'interpretation':'Author-modelled return from constant-maturity 10-year yield repricing plus coupon income, resetting maturity to 10 years. Not the holding-period return of one aging bond or a coupon yield.'},
]
columns = {'stocks':(1,8), 'treasury_bills':(3,10), 'treasury_bonds':(4,11)}
compounded = {asset['asset']:100.0 for asset in assets}
observations = []
for offset, year in enumerate(range(1928, 2026)):
    source_row = header+1+offset
    assert sheet.cell_value(source_row,0) == year, f'Incomplete or reordered year {year}'
    for asset in assets:
        code = asset['asset']
        value_col, cumulative_col = columns[code]
        fraction = sheet.cell_value(source_row,value_col)
        assert isinstance(fraction,(int,float)) and math.isfinite(fraction) and fraction > -1, f'Invalid value: {code} {year}'
        compounded[code] *= 1 + fraction
        expected = sheet.cell_value(source_row,cumulative_col)
        assert isinstance(expected,(int,float)) and expected > 0
        assert math.isclose(compounded[code],expected,rel_tol=1e-12,abs_tol=1e-10), f'Cumulative source mismatch: {code} {year}'
        observations.append({'year':year,'asset':code,'return_fraction':fraction,'return_percent':fraction*100,'compounded_index':compounded[code]})
assert sheet.cell_value(header+99,0) == '', 'Expected end of annual observations after 2025'
assert len(observations) == 294
assert len({(row['year'],row['asset']) for row in observations}) == 294
lookup = {(row['year'],row['asset']):row for row in observations}
for year, asset, value in [(1928,'stocks',0.43811155152887893),(1928,'treasury_bills',0.0308),(1928,'treasury_bonds',0.008354708589799302),(2022,'stocks',-0.18037505927178585),(2022,'treasury_bonds',-0.1782817153825067),(2025,'stocks',0.17723658237597398),(2025,'treasury_bills',0.0421),(2025,'treasury_bonds',0.07795480870767396)]:
    assert lookup[(year,asset)]['return_fraction'] == value, f'Literal source anchor {asset} {year}'
(ROOT/'data').mkdir(exist_ok=True)
def write_csv(name, rows):
    with (ROOT/'data'/name).open('w',newline='',encoding='utf-8') as stream:
        writer=csv.DictWriter(stream,fieldnames=list(rows[0]),lineterminator='\n')
        writer.writeheader(); writer.writerows(rows)
write_csv('annual-returns.csv', observations)
write_csv('assets.csv', assets)
worst_bond = min((row for row in observations if row['asset']=='treasury_bonds'),key=lambda row:row['return_fraction'])
print(json.dumps({'years':98,'rows':294,'cumulative_values_cross_checked':294,'end_2025':compounded,'worst_bond_year':worst_bond,'stocks_2022':lookup[(2022,'stocks')]},indent=2))
