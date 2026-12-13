---
title: "AI assisted access to global data on the Internet - draft"
date: '2025-12-17T23:16:00Z'
author: Richard Collins
handle: '@RichardKCollin2'
original_url: https://x.com/RichardKCollin2/status/2001521956894515404
platform: x
source: x-article
tags:
- writing
- research
- ai-collaboration
read_time: 2 min read
cover_image: /assets/images/articles/G8bVfIzWgAAKidf.jpg
published_at_utc: '2025-12-18T05:16:35.000Z'
---

*Originally published on [X](https://x.com/RichardKCollin2/status/2001521956894515404) on 2025-12-17*

---

![Article cover image](/assets/images/articles/G8bVfIzWgAAKidf.jpg)

# AI assisted access to global data on the Internet - draft

2 min read

With GPT 5.2 looking at JSOC (Joint Science Operations Center) at Stanford University for NASA.

RichardKCollin2 wrote:  Can you give me the query to get the count of all AIA 193 images taken by Solar Dynamic Observatory for Dec 1, 2024?

GPT 5.2 Answers:  [ Most of the OpenAI interactive content is not accessible in its content specific form because OpenAI does not have a decent content management system on their interface. None of the AIs do.  And copy and paste does not keep track of what the original data means after it get interpreted and places on their site in those limited hand crafted htlm panels of the AI conversation sessions online ].

Here are two practical “queries” you can use to get the record count of SDO/AIA 193 Å images for 2024-12-01 (Dec 1, 2024).

1) JSOC RecordSet string (paste into JSOC “RecordSet” box, then click Recount)

Use the AIA Level 1 EUV 12-second series (aia.lev1_euv_12s) and select the 193 Å channel with [193]: (JSOC)

aia.lev1_euv_12s[2024.12.01_00:00:00/1d][193]

This is the same recordset selection pattern JSOC uses (time-range then wavelength selector), and “Recount” returns the number of records. (Peter Young)

2) Direct HTTP query to JSOC that returns the count (JSON)

JSOC exposes jsoc_info over HTTP; you can request a recordset summary with op=rs_summary. (Google Groups)

curl example (robust URL-encoding):

curl -sG "http://jsoc.stanford.edu/cgi-bin/ajax/jsoc_info" \

--data-urlencode "op=rs_summary" \

--data-urlencode "ds=aia.lev1_euv_12s[2024.12.01_00:00:00/1d][193]" \

--data-urlencode "seg=**NONE**" \

--data-urlencode "link=**NONE**"

That JSON response includes the record count (field name varies by op/version; if you don’t immediately see it, print the whole JSON and search for n or count). (JSOC)

[ Here is what it shows on the screen:  And the actual files you need are shown in colored html insets that have to be manually copied or clocked.]


---

*Images from the original article (inline position not available via the API):*

![](/assets/images/articles/G8bUbc3WYAAI0cY.png)
