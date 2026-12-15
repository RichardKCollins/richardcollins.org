---
title: "AI assisted access to global data on the Internet - draft"
date: '2025-12-17T23:16:00Z'
author: Richard Collins
handle: '@RichardKCollin2'
original_url: https://x.com/RichardKCollin2/status/2001521956894515404
platform: x
source: x-article
format: x-content-state-html
tags:
- writing
- research
- ai-collaboration
read_time: 1 min read
cover_image: /assets/images/articles/G8bVfIzWgAAKidf.jpg
published_at_utc: '2025-12-18T05:16:35.000Z'
---

<p class="x-unstyled">With GPT 5.2 looking at JSOC (Joint Science Operations Center) at Stanford University for NASA.<br>
<br>
<strong>RichardKCollin2 wrote:  C</strong>an you give me the query to get the count of all AIA 193 images taken by Solar Dynamic Observatory for Dec 1, 2024?<br>
<br>
<strong>GPT 5.2 Answers:  </strong>[ Most of the OpenAI interactive content is not accessible in its content specific form because OpenAI does not have a decent content management system on their interface. None of the AIs do.  And copy and paste does not keep track of what the original data means after it get interpreted and places on their site in those limited hand crafted htlm panels of the AI conversation sessions online ].<br>
<br>
Here are two practical “queries” you can use to get the <strong>record count</strong> of <strong>SDO/AIA 193 Å</strong> images for <strong>2024-12-01</strong> (Dec 1, 2024).</p>

<h3 class="x-header-two">1) JSOC RecordSet string (paste into JSOC “RecordSet” box, then click <strong>Recount</strong>)</h3>

<p class="x-unstyled">Use the AIA Level 1 EUV 12-second series (aia.lev1_euv_12s) and select the 193 Å channel with [193]: (<a href="https://jsoc.stanford.edu/AIA/AIA_lev1.html?utm_source=chatgpt.com" target="_blank" rel="noopener">JSOC</a>)</p>

<p class="x-unstyled">aia.lev1_euv_12s[2024.12.01_00:00:00/1d][193]</p>

<p class="x-unstyled">This is the same recordset selection pattern JSOC uses (time-range then wavelength selector), and “Recount” returns the number of records. (<a href="https://pyoung.org/quick_guides/aia_eis_wiki.html?utm_source=chatgpt.com" target="_blank" rel="noopener">Peter Young</a>)</p>

<h3 class="x-header-two">2) Direct HTTP query to JSOC that returns the count (JSON)</h3>

<p class="x-unstyled">JSOC exposes jsoc_info over HTTP; you can request a recordset summary with op=rs_summary. (<a href="https://groups.google.com/g/sunpy/c/KoB5dVnj-EA/discussion?utm_source=chatgpt.com" target="_blank" rel="noopener">Google Groups</a>)</p>

<p class="x-unstyled"><strong>curl example (robust URL-encoding):</strong></p>

<p class="x-unstyled">curl -sG &quot;<a href="http://jsoc.stanford.edu/cgi-bin/ajax/jsoc_info" target="_blank" rel="noopener">http://jsoc.stanford.edu/cgi-bin/ajax/jsoc_info</a>&quot; \<br>
  --data-urlencode &quot;op=rs_summary&quot; \<br>
  --data-urlencode &quot;ds=aia.lev1_euv_12s[2024.12.01_00:00:00/1d][193]&quot; \<br>
  --data-urlencode &quot;seg=**NONE**&quot; \<br>
  --data-urlencode &quot;link=**NONE**&quot;</p>

<p class="x-unstyled">That JSON response includes the record count (field name varies by op/version; if you don’t immediately see it, print the whole JSON and search for n or count). (<a href="https://jsoc.stanford.edu/jsocwiki/AjaxJsocConnect?utm_source=chatgpt.com" target="_blank" rel="noopener">JSOC</a>)<br>
<br>
[ Here is what it shows on the screen:  And the actual files you need are shown in colored html insets that have to be manually copied or clocked.]<br>
<br>
</p>

<figure class="x-media"><a href="/assets/images/articles/G8bUbc3WYAAI0cY.png"><img src="/assets/images/articles/G8bUbc3WYAAI0cY.png" width="818" height="809" alt="" loading="lazy"></a></figure>

<p class="x-blank">&nbsp;</p>
