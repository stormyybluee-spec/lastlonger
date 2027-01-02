# China customs (GACC) register of overseas food makers: US beef plants, searched 2 January 2027 in the owner's browser

- Record: 进口食品境外生产企业注册信息 (Registration information of overseas manufacturers of imported food), https://ciferquery.singlewindow.cn/
- Searched: 2 January 2027, about 02:48 to 02:51 UTC, in the owner's Chrome (browse list pass 5, BLK-059), with the page's own form: 产品类别 (category) 0101-牛肉产品 (beef products), 所在国家（地区） (country) USA-美国-United States, and 状态 (state) 全部 (all), then 有效 (valid), then 暂停进口 (import suspended). No captcha was shown, and the Desk did not call the site's code directly.
- The page's own count lines ("显示第 1 到第 10 条记录，总共 N 条记录", showing records 1 to 10 of N):
  - state 全部 (all): 总共 744 条记录
  - state 有效 (valid): 总共 702 条记录
  - state 暂停进口 (import suspended): 总共 41 条记录
- The 744 rows were read page by page (75 pages of 10) through the page's own next-page button, about one page a second. Only four cells of each row were kept: the row number, 注册日期 (registration date), 注册有效期 (expiry date) and 状态 (state). No plant names, registration numbers or addresses were copied. The kept list (744 lines of "row,registration date,expiry date,state code", sha256 e6c754645f107368796ca7bbf7ab2715f3d61d91d7e6f1f7f1e1cc88ecbe9dc0, computed the same in the browser and on the Desk machine) stays out of the public repo, because the page says 未经协议授权禁止转载 (no reprinting without an agreement). A private copy is in the project's files (desk/records-private/round37-browse-pass).
- The page's notes, in short: the expiry column gives the end of each registration's validity (注册有效期), and for 暂停进口 the listed time is the date from which food shipped is suspended from export to China. The list's state column shows only the word 暂停进口, not the date.

## Counts by state (all computed from the 744 kept rows)

| State | Rows | Earliest expiry | Latest expiry | Earliest registration | Latest registration |
|---|---|---|---|---|---|
| 有效 (valid) | 702 | 2027-01-10 | 2031-12-13 | 2019-11-22 | 2026-11-25 |
| 暂停进口 (import suspended) | 41 | 2026-12-12 | 2031-04-24 | 2019-12-25 | 2024-06-11 |
| 注销 (cancelled) | 1 | 2026-12-14 | 2026-12-14 | 2021-12-15 | 2021-12-15 |
| All | 744 | | | | |

## Valid rows by expiry year

| 2027 | 2028 | 2029 | 2030 | 2031 | Total |
|---|---|---|---|---|---|
| 40 | 27 | 132 | 390 | 113 | 702 |

Valid rows that expire before 2028, by month: January 2027 2, March 6, May 10, July 1, September 2, October 10, November 7, December 2 (40 in all). The two that expire first, on 2027-01-10, were registered on 2021-12-31. 368 valid rows expire in March 2030.

## Valid rows by registration year

| 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 | Total |
|---|---|---|---|---|---|---|---|---|
| 114 | 390 | 23 | 38 | 25 | 20 | 0 | 92 | 702 |

Registrations dated 2026, all valid and each running five years: 2026-05-15 77, 2026-06-29 1, 2026-08-04 5, 2026-09-07 2, 2026-10-16 1, 2026-11-25 6.

## Length of each registration (expiry date minus registration date, rounded to half a year)

| State | about 5 years | 9 years | 9.5 years | about 10 years |
|---|---|---|---|---|
| valid | 177 | 2 | 1 | 522 |
| import suspended | 9 | 0 | 0 | 32 |
| cancelled | 1 | 0 | 0 | 0 |

The register shows the current expiry date only. It does not show when a registration was extended.
