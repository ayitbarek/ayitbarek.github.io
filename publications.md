---
layout: default
title: Publications
permalink: /publications/
---

<style>
.yp{max-width:1370px;margin:0 auto 50px;font:17px/1.55 Arial,sans-serif;color:#213b50;text-align:left}
.yp *{box-sizing:border-box}
.yp h1,.yp h2,.yp p{padding:0;margin:0;border:0;color:inherit;text-align:left;font:inherit}
.yp .yp-head{background:linear-gradient(110deg,#d9edff,#c8e5fc 60%,#badefa);border-top:4px solid #00539f;padding:clamp(26px,4vw,58px) 7%}
.yp .yp-by{font:600 clamp(18px,1.65vw,24px)/1.45 Arial,sans-serif;color:#00539f}
.yp h1{font:normal clamp(36px,5.5vw,78px)/1.15 Georgia,serif;color:#103b60;letter-spacing:-.035em;margin-top:10px}
.yp h1:after{display:block;content:"";width:72px;height:4px;background:#ffd200;margin-top:17px}
.yp .yp-main{margin:32px 7%}
.yp [hidden]{display:none!important}
.yp .yp-filters{display:flex;gap:14px;align-items:flex-end;flex-wrap:wrap}
.yp label{display:block;font-weight:600;font-size:15px;color:#103b60}
.yp label:first-child{flex:1 1 260px}
.yp input,.yp select,.yp button{display:block;margin-top:5px;border:1px solid #85a4bc;background:white;color:#103b60;border-radius:4px;font:16px Arial,sans-serif;height:46px;padding:0 12px}
.yp input{width:100%}
.yp select{min-width:130px}
.yp button{background:#00539f;color:white;border-color:#00539f;cursor:pointer}
.yp button:hover{background:#003965}
.yp :focus-visible{outline:3px solid #0063ac;outline-offset:3px}
.yp .yp-count{color:#395e7b;margin:18px 0 10px;font-size:15px}
.yp article{display:grid;grid-template-columns:70px 1fr;gap:20px;border-top:1px solid #bfd6e7;padding:24px 0;overflow-wrap:anywhere}
.yp .yp-year{font:normal 23px/1.25 Georgia,serif;color:#00539f}
.yp h2{font:normal clamp(21px,1.75vw,27px)/1.27 Georgia,serif;color:#103b60;max-width:76ch}
.yp .yp-auth{font-size:16px;line-height:1.5;margin:9px 0;color:#344f65}
.yp .yp-cite{font-size:16px}
.yp .yp-review{border-left:3px solid #ffd200;padding-left:9px;font:bold 14px/1.45 Arial,sans-serif;margin-bottom:10px;color:#244d68}
.yp a{color:#00539f;text-decoration:underline;text-underline-offset:3px;margin-left:10px}
.yp a:hover{color:#003354}
@media(max-width:650px){.yp .yp-main{margin:25px 3%}.yp article{grid-template-columns:1fr;gap:7px}.yp .yp-year{font:bold 15px Arial,sans-serif}.yp label:first-child{flex-basis:100%}.yp select{min-width:0}.yp a{display:block;margin:8px 0 0}}
</style>

<div class="yp">
  <div class="yp-head">
    <p class="yp-by">Yitbarek Lab · University of Delaware</p>
    <h1>Publications</h1>
  </div>
  <div class="yp-main">
    <div class="yp-filters" hidden>
      <label>Search publications<input id="yp-query" type="search" placeholder="Title, topic, author or journal"></label>
      <label>Year<select id="yp-year"><option value="">All years</option></select></label>
      <button id="yp-reset" type="button">Clear filters</button>
    </div>
    <p class="yp-count" role="status" aria-live="polite"></p>
    <div class="yp-list">
{% for pub in site.data.publications %}
{% assign authors = pub.authors | strip %}
{% assign prefix = pub.number | plus: 0 | round | append: '. ' %}
{% assign n = prefix | size %}
{% assign start = authors | slice: 0, n %}
{% if start == prefix %}{% assign authors = authors | remove_first: prefix %}{% endif %}
{% assign vol = pub.volume | append: '' | strip %}
{% assign issue = pub.issue | append: '' | strip %}
{% assign pages = pub.pages | append: '' | strip %}
{% assign doi = pub.doi | strip %}
{% assign journal = pub.journal | strip %}
{% assign j = journal | downcase %}
      <article data-year="{{ pub.year | escape }}">
        <div class="yp-year">{{ pub.year | escape }}</div>
        <div>
          {% if j contains 'under review' %}<p class="yp-review">Manuscript under review</p>{% endif %}
          <h2>{{ pub.title | strip | escape }}</h2>
          <p class="yp-auth">{{ authors | escape }}</p>
          <p class="yp-cite"><i>{{ journal | split: ' - Under Review' | first | escape }}</i>{% unless vol == '' or vol contains '.na' %} <strong>{{ vol | escape }}</strong>{% unless issue == '' or issue contains '.na' %}({{ issue | escape }}){% endunless %}{% endunless %}{% unless pages == '' or pages contains '.na' %}, {{ pages | escape }}{% endunless %}{% if pub.patent_office %} Patent {{ pub.patent_office | escape }} {{ pub.patent_number | escape }} ({{ pub.publication_date | escape }}){% endif %}{% if doi contains 'https://doi.org/10.' %} <a href="{{ doi | escape }}">DOI {{ doi | remove_first: 'https://doi.org/' | escape }}</a>{% elsif pub.title contains 'Efficacy of needle-free injection on antibody production' %} <a href="https://pubmed.ncbi.nlm.nih.gov/25829562/">PubMed 25829562</a>{% endif %}</p>
        </div>
      </article>
{% endfor %}
    </div>
  </div>
</div>

<script>
(function(){
  const root=document.querySelector('.yp');
  if(!root)return;
  const query=root.querySelector('#yp-query'),year=root.querySelector('#yp-year'),count=root.querySelector('.yp-count');
  const normalize=s=>s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[–—-]/g,' ');
  const records=Array.from(root.querySelectorAll('article'),el=>({el,year:el.dataset.year,text:normalize(el.innerText)}));
  [...new Set(records.map(r=>r.year).filter(Boolean))].sort().reverse().forEach(y=>year.add(new Option(y,y)));
  function update(){
    const words=normalize(query.value).trim().split(/\s+/);
    let total=0;
    records.forEach(r=>{
      r.el.hidden=!!((year.value && year.value!==r.year)||!words.every(w=>r.text.includes(w)));
      if(!r.el.hidden)total++;
    });
    count.textContent=total?total+' of '+records.length+' records':'No matches. Try a shorter search or clear the filters.';
  }
  query.addEventListener('input',update);
  year.addEventListener('change',update);
  root.querySelector('#yp-reset').addEventListener('click',()=>{query.value='';year.value='';update();query.focus()});
  root.querySelector('.yp-filters').hidden=false;
  update();
})();
</script>
