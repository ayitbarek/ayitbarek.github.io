---
layout: default
title: Facilities
permalink: /facilities/
---

<style>
.yf{max-width:1370px;margin:0 auto 44px;color:#203a4e;font:17px/1.6 Arial,sans-serif;text-align:left}
.yf *{box-sizing:border-box}
.yf h1,.yf h2,.yf p{margin:0;padding:0;border:none;text-align:left;color:inherit;font:inherit}
.yf .yf-lead{background:linear-gradient(110deg,#d9edff,#f3faff);border-top:4px solid #00539f;padding:clamp(26px,4vw,54px) 7%}
.yf .yf-by{font:bold clamp(17px,1.6vw,22px)/1.4 Arial,sans-serif;color:#00539f}
.yf h1,.yf h2{font:normal clamp(27px,2.65vw,37px)/1.16 Georgia,serif;color:#103b60;text-wrap:balance}
.yf h1{font-size:clamp(37px,5vw,68px);margin:10px 0 18px}
.yf h1:after{content:"";display:block;width:70px;height:4px;background:#ffd200;margin-top:16px}
.yf .yf-intro{max-width:72ch;font-size:clamp(18px,1.5vw,21px)}
.yf .yf-body{width:88%;margin:auto}
.yf .yf-site{display:grid;grid-template-columns:1.1fr 1fr;gap:5%;align-items:center;padding:clamp(28px,3.5vw,50px) 0;border-bottom:1px solid #c8dbe8}
.yf .yf-site img{display:block;width:100%;height:auto;margin:0;padding:0;border:0;box-shadow:none}
.yf .yf-place{font:bold 14px/1.4 Arial,sans-serif;color:#00539f;letter-spacing:.06em;text-transform:uppercase}
.yf h2{margin:7px 0 13px}
.yf a{color:#004b89;text-decoration:underline;text-underline-offset:4px;text-decoration-thickness:1px}
.yf a:hover{text-decoration-thickness:2px}
.yf a:focus-visible{outline:2px solid #00539f;outline-offset:4px}
.yf .yf-more{margin-top:14px;font-size:16px;font-weight:600}
.yf .yf-note{border-left:3px solid #ffd200;padding-left:13px;margin-top:16px;font-size:16px}
.yf .yf-affil{padding:24px 0;font-size:16px}
@media(min-width:851px){.yf .yf-site:nth-child(2){grid-template-columns:1fr 1.1fr}.yf .yf-site:nth-child(2) img{grid-column:2;grid-row:1}}
@media(max-width:850px){.yf .yf-site{grid-template-columns:1fr;gap:20px}.yf .yf-body{max-width:680px}}

.yf .yf-lead {
  display:grid;
  grid-template-columns:minmax(0,1fr) min(16%,150px);
  column-gap:4%;
  align-items:center;
}
.yf .yf-lead::before {
  content:"";
  grid-column:2;
  grid-row:1 / 3;
  width:100%;
  aspect-ratio:160 / 148;
  background:center / contain no-repeat url("data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAxNjAgMTQ4IiB3aWR0aD0iMTYwIiBoZWlnaHQ9IjE0OCIgc3Ryb2tlPSIjMTAzZTY3IiBzdHJva2Utd2lkdGg9IjIuNyIgc3Ryb2tlLWxpbmVjYXA9InJvdW5kIiBzdHJva2UtbGluZWpvaW49InJvdW5kIiBmaWxsPSJub25lIj4KPGNpcmNsZSBjeD0iNzkiIGN5PSI3MyIgcj0iNjEiIGZpbGw9IiNlOGY1ZmYiIHN0cm9rZT0ibm9uZSIvPgo8IS0tIFBvdWx0cnkgcmVzZWFyY2ggaG91c2UgLS0+CjxwYXRoIGZpbGw9IiM5MGM3ZWQiIGQ9Ik00OCA1M0w5OSA0M0wxMjkgNjFWMTA1TDYyIDExN0w0NyA5NloiLz4KPHBhdGggZmlsbD0iI2ZhZmNmZiIgZD0iTTEyIDY4TDM4IDQ1TDY1IDY1VjExNkgxMloiLz4KPHBhdGggZmlsbD0iIzU5YTJkNyIgZD0iTTM4IDQyTDEwMSAzMkwxMzQgNTZMNjUgNjlaIi8+CjxwYXRoIGZpbGw9IiNiNmRkZjYiIGQ9Ik03IDY4TDM3IDQwTDY5IDY0TDY1IDcwTDM4IDQ5TDEyIDc0WiIvPgo8cGF0aCBkPSJNNTYgNDRMODIgNjNNNzQgNDFMMTAwIDU5TTkxIDM4TDExNiA1NiIgc3Ryb2tlPSIjMzU4MmIzIiBzdHJva2Utd2lkdGg9IjIiLz4KPHJlY3QgeD0iMjEiIHk9Ijg4IiB3aWR0aD0iMTYiIGhlaWdodD0iMjgiIHJ4PSIxLjUiIGZpbGw9IiM3MWFlZDkiLz4KPHBhdGggc3Ryb2tlPSIjMzI2ZTllIiBkPSJNMjYgOTN2MTdNMzIgOTN2MTciLz4KPGNpcmNsZSBjeD0iMzkiIGN5PSI3MCIgcj0iOC41IiBmaWxsPSIjZDdlY2ZiIi8+PHBhdGggZD0iTTM0IDY4aDEwTTM0IDcyaDEwIiBzdHJva2Utd2lkdGg9IjIiLz4KPHBhdGggZmlsbD0iI2ZmZiIgZD0iTTczIDc2TDg2IDc0Vjg0TDczIDg2WiBNOTMgNzNMMTA2IDcxVjgxTDkzIDgzWiIvPgo8cGF0aCBkPSJNNiAxMTdINjQiIHN0cm9rZT0iIzM3N2JhNiIvPgo8IS0tIE1pY3Jvc2NvcGUgaW4gdGhlIGZvcmVncm91bmQgLS0+CjxwYXRoIGQ9Ik0xMjQgNzZDMTQ3IDgyIDE0NiAxMTEgMTI2IDExNyIgc3Ryb2tlPSIjMTAzZTY3IiBzdHJva2Utd2lkdGg9IjEyIi8+CjxwYXRoIGQ9Ik0xMjQgNzZDMTQ3IDgyIDE0NiAxMTEgMTI2IDExNyIgc3Ryb2tlPSIjN2JiOWU0IiBzdHJva2Utd2lkdGg9IjYuNSIvPgo8ZyB0cmFuc2Zvcm09InJvdGF0ZSgzMyAxMTUgNzMpIj4KPHJlY3QgeD0iMTA3IiB5PSI0NyIgd2lkdGg9IjE0IiBoZWlnaHQ9IjM0IiByeD0iMyIgZmlsbD0iIzY5YWVkZSIvPgo8cmVjdCB4PSIxMDUiIHk9IjQzIiB3aWR0aD0iMTgiIGhlaWdodD0iNiIgcng9IjIiIGZpbGw9IiNkOWVmZmYiLz4KPHBhdGggZD0iTTEwOCA4MUgxMjBWODlIMTA4WiIgZmlsbD0iI2ZmZDIwMCIvPgo8cGF0aCBkPSJNMTExIDg5SDExN1Y5NUgxMTFaIiBmaWxsPSIjZmZmIi8+CjwvZz4KPGNpcmNsZSBjeD0iMTI2IiBjeT0iNzgiIHI9IjYiIGZpbGw9IiNmZmQyMDAiLz4KPHBhdGggZD0iTTkzIDk5TDExNSAxMDUiIHN0cm9rZS13aWR0aD0iNyIvPjxwYXRoIGQ9Ik05NCA5OEwxMTMgMTAzIiBzdHJva2U9IiNiZmU3ZmYiIHN0cm9rZS13aWR0aD0iMi40Ii8+CjxwYXRoIGZpbGw9IiM0MzhlYzQiIGQ9Ik0xMTEgMTA3TDEyMCAxMDlMMTI3IDEyNEgxMTNaIi8+CjxwYXRoIGZpbGw9IiM5ZGQyZjMiIGQ9Ik0xMDIgMTIzSDEzNVExMzkgMTIzIDE0MSAxMjhMMTQyIDEzMkg5NEw5NiAxMjhROTggMTIzIDEwMiAxMjNaIi8+CjxjaXJjbGUgY3g9IjIxIiBjeT0iMzMiIHI9IjQiIGZpbGw9IiNmZmQyMDAiIHN0cm9rZT0iIzMzN2JiMCIgc3Ryb2tlLXdpZHRoPSIyIi8+CjxjaXJjbGUgY3g9IjEzNSIgY3k9IjI3IiByPSIzIiBmaWxsPSIjZmZmIiBzdHJva2U9IiMzMzdiYjAiIHN0cm9rZS13aWR0aD0iMiIvPgo8L3N2Zz4K");
}
.yf .yf-lead .yf-by { grid-area:1 / 1; align-self:end; }
.yf .yf-lead h1 { grid-area:2 / 1; align-self:start; }
.yf .yf-lead .yf-intro { grid-column:1 / -1; }
@media(max-width:600px) {
  .yf .yf-lead { grid-template-columns:minmax(0,1fr) 24%; }
  .yf .yf-lead h1 { font-size:clamp(29px,8vw,44px); }
  .yf .yf-lead .yf-by { font-size:clamp(15px,4.2vw,17px); }
}
</style>
<div class="yf">
<div class="yf-lead">
<p class="yf-by">Yitbarek Lab<br>University of Delaware</p>
<h1>Research Facilities</h1>
<p class="yf-intro">Our lab conducts broiler trials in research pens at both Newark and Georgetown. We also use colony houses in Newark and commercial poultry houses in Georgetown. To study how chickens respond to infection and vaccination, we use BSL-2 and BSL-3 isolators in Newark. The <strong>Charles C. Allen Jr. Biotechnology Laboratory</strong> houses the BSL-3 isolators.</p>
</div>
<div class="yf-body">
<div class="yf-site">
<img src="/poultry-farm-aerial.jpeg" width="700" height="354" alt="Aerial view of poultry houses and research buildings on the Newark campus">
<div>
<p class="yf-place">Newark, Delaware</p>
<h2>Poultry Research and Teaching Unit</h2>
<p>In Newark, we conduct broiler trials in research pens and colony houses. The unit’s BSL-2 isolators and laboratories support our studies of how gut microbes and nutrition influence immune responses in chickens. The unit also supports hands-on teaching in poultry care and production.</p>
<p class="yf-note">UD’s Blue Hen mascots live here, too.</p>
<p class="yf-more"><a href="https://www.udel.edu/academics/colleges/canr/about/facilities-labs/poultry-facilities/">Explore the poultry facilities</a></p>
</div>
</div>
<div class="yf-site">
<img src="/Images/allen-lab.jpeg" width="800" height="450" alt="Front entrance of the Charles C. Allen Jr. Biotechnology Laboratory" loading="lazy">
<div>
<p class="yf-place">Newark, Delaware</p>
<h2>Charles C. Allen Jr. Biotechnology Laboratory</h2>
<p>The USDA-licensed Allen Laboratory is part of the National Animal Health Laboratory Network and supports poultry disease research and diagnostic testing. Its biosafety level 3 (BSL-3) isolators support research on poultry diseases such as avian influenza and Newcastle disease.</p>
<p class="yf-more"><a href="https://www.udel.edu/academics/colleges/canr/about/facilities-labs/allen-lab/">Learn about the Allen Laboratory</a></p>
</div>
</div>
<div class="yf-site">
<img src="/CarvelCenter.jpg" width="1350" height="630" alt="Aerial view of the Carvel Center and surrounding fields in Georgetown" loading="lazy">
<div>
<p class="yf-place">Georgetown, Delaware</p>
<h2>Carvel Research and Education Center</h2>
<p>Carvel’s BSL-2 poultry houses support broiler trials at two scales. We can compare groups of birds in research pens and study flock health under commercial production conditions.</p>
<p class="yf-more"><a href="https://www.udel.edu/academics/colleges/canr/carvel/current-research/">Explore research at Carvel</a></p>
</div>
</div>
<p class="yf-affil">The Yitbarek Lab is part of the <a href="https://www.udel.edu/academics/colleges/canr/departments/animal-and-food-sciences/">Department of Animal and Food Sciences</a> in the <a href="https://www.udel.edu/canr/">College of Agriculture and Natural Resources</a>.</p>
</div>
</div>
