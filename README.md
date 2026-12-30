# TBECODIN | Research and verification

Independent research and verification work by Tammarick Calloway (Phoenix, Arizona), prepared with AI assistance. Method: freeze the question, use a strong ordinary baseline, preserve failures, and state what a result does not establish.

**Live page:** https://tbecodin.github.io/

Open `index.html` locally to try a meeting-time comparison. No tracking, uploads, remote scripts, credentials, or sign-in. Only clicking a source link leaves the page. This is a dated demonstration, not a live scheduler.

## Reproduce the public time check
Use Python 3.10 or later in this directory. Run python audit.py to regenerate results.csv from the included snapshots. For an independent rebuild of the offset matrix, download the [tzdata 2026.6 wheel](https://pypi.org/project/tzdata/2026.6/#files) and run python audit.py followed by the local path to that wheel. The script reads the file as data. It checks the wheel digest and compares the rebuilt monthly matrix with the saved one.

For every listed membership, test the static offset against noon UTC on each month's 15th in 2026. Retain all 476 memberships. The 4 missing-key records cover two spellings repeated across groups. The 162 partial matches require date context. Review the 24 no-match keys individually. The interface includes those 24 plus Nairobi for comparison. No claim about the table's reference year, actual consumer failures or who noticed this first.

## Evidence for one correction
Africa/Juba appears in the [table](https://github.com/dmfilipenko/timezones.json/blob/master/timezones.json) under E. Africa Standard Time, +3. The 2026f reference yields +2 for all 12 samples. [Clock history](https://www.timeanddate.com/time/zone/south-sudan/juba) records the February 2021 change. [Unicode CLDR](https://github.com/unicode-org/cldr/blob/main/common/supplemental/windowsZones.xml) gives Juba its own South Sudan Standard Time mapping. Nairobi remains +3. Consumers needing present-day offsets should use a date-aware lookup and preserve the original zone identifier. Do not change the entire group.

## Provenance
Retrieved 28 December 2026. Source timezones.json Git blob 3dcb6fd55c9a2647823608d209b37dc4ea48a48c (trailing whitespace may differ). See SOURCE-LICENSE.txt for Dmitriy Filipenko's MIT notice. CLDR Git blob 2dc8c386cb3aed1a8c21b4ba7bb7b8d4f3535507. Offset observations computed from public-domain IANA time zone data via Python zoneinfo. The other case summaries on the page are separate prior work. The search case is retrospective, and no private archive is bundled. Research and code prepared with AI assistance.

Version 2 embeds 25 zones, 12 dates and 24 UTC hours. The offline table remains available when scripts are blocked. The interactive example uses the same monthly offset across each sampled day.

## License
Code and page in this repository are MIT licensed; see `LICENSE`. The bundled `timezones.json` snapshot remains under its original MIT notice in `SOURCE-LICENSE.txt`.
