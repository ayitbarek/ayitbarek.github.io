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
.yp .yp-cite:has(+ .yp-cite),.yp .yp-cite + .yp-cite{border-left:3px solid #badefa;padding-left:12px;margin-top:10px}
.yp .yp-review{border-left:3px solid #ffd200;padding-left:9px;font:bold 14px/1.45 Arial,sans-serif;margin-bottom:10px;color:#244d68}
.yp a{color:#00539f;text-decoration:underline;text-underline-offset:3px;margin-left:10px}
.yp a:hover{color:#003354}
@media(max-width:650px){.yp .yp-main{margin:25px 3%}.yp article{grid-template-columns:1fr;gap:7px}.yp .yp-year{font:bold 15px Arial,sans-serif}.yp label:first-child{flex-basis:100%}.yp select{min-width:0}.yp a{display:block;margin:8px 0 0}}
 .yp .yp-switch{display:flex;flex-wrap:wrap;margin:0 0 25px;gap:4px 22px;border-bottom:1px solid #bad3e7}
.yp .yp-switch button{height:auto;padding:12px 2px;margin:0;background:none;border:0;border-bottom:4px solid transparent;border-radius:0;font:600 17px/1.4 Arial,sans-serif;color:#345878;text-align:left}
.yp .yp-switch button[aria-pressed="true"]{border-color:#ffd200;color:#003c73}
.yp .yp-switch button:hover{color:#00539f;background:#eef7fc}
.yp .yp-section{font:normal clamp(26px,2.5vw,34px)/1.2 Georgia,serif;margin:30px 0 17px}
.yp h3{font:normal clamp(21px,1.75vw,27px)/1.27 Georgia,serif;color:#103b60;max-width:76ch;margin:0;padding:0;border:0}
.yp .yp-auth strong{color:#003c73}
.yp .yp-note{color:#365471;font-size:15px;margin-bottom:20px}
</style>

<div class="yp">
  <div class="yp-head">
    <p class="yp-by">Yitbarek Lab · University of Delaware</p>
    <h1>Publications</h1>
  </div>
  <div class="yp-main">
    <div class="yp-switch" role="group" aria-label="Publication type" hidden>
      <button type="button" aria-controls="journals" aria-pressed="true">Journal articles</button>
      <button type="button" aria-controls="abstracts" aria-pressed="false">Conference Abstracts &amp; Proceedings</button>
    </div>
    <section id="journals" aria-labelledby="journals-title">
      <h2 class="yp-section" id="journals-title">Journal articles</h2>
      <div class="yp-filters" hidden>
        <label>Search<input type="search" placeholder="Title, author, topic or venue"></label>
        <label>Year<select><option value="">All years</option></select></label>
        <button type="button">Clear filters</button>
      </div>
      <p class="yp-count" role="status" aria-live="polite"></p>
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
{% assign status = pub.status | downcase %}
{% unless j contains 'under review' or status contains 'under review' %}
      <article data-year="{{ pub.year | escape }}">
        <div class="yp-year">{{ pub.year | escape }}</div>
        <div>

          <h3>{{ pub.title | strip | escape }}</h3>
          <p class="yp-auth">{{ authors | escape }}</p>
          <p class="yp-cite"><i>{{ journal | split: ' - Under Review' | first | escape }}</i>{% unless vol == '' or vol contains '.na' %} <strong>{{ vol | escape }}</strong>{% unless issue == '' or issue contains '.na' %}({{ issue | escape }}){% endunless %}{% endunless %}{% unless pages == '' or pages contains '.na' %}, {{ pages | escape }}{% endunless %}{% if pub.patent_office %} Patent {{ pub.patent_office | escape }} {{ pub.patent_number | escape }} ({{ pub.publication_date | escape }}){% endif %}{% if doi contains 'https://doi.org/10.' %} <a href="{{ doi | escape }}">DOI {{ doi | remove_first: 'https://doi.org/' | escape }}</a>{% elsif pub.title contains 'Efficacy of needle-free injection on antibody production' %} <a href="https://pubmed.ncbi.nlm.nih.gov/25829562/">PubMed 25829562</a>{% endif %}</p>
        </div>
      </article>
{% endunless %}
{% endfor %}
    </section>
    <section id="abstracts" aria-labelledby="abstracts-title">
      <h2 class="yp-section" id="abstracts-title">Conference Abstracts &amp; Proceedings</h2>
      <div class="yp-filters" hidden>
        <label>Search<input type="search" placeholder="Title, author, topic or venue"></label>
        <label>Year<select><option value="">All years</option></select></label>
        <button type="button">Clear filters</button>
      </div>
      <p class="yp-count" role="status" aria-live="polite"></p>
{% assign titles = site.data.abstracts | group_by: "title" %}
{% for work in titles %}
{% assign years = work.items | group_by: "year" %}
{% for edition in years %}
{% assign teams = edition.items | group_by: "authors" %}
{% for team in teams %}
{% assign item = team.items | first %}
      <article data-year="{{ item.year | escape }}">
        <div class="yp-year">{{ item.year | escape }}</div>
        <div>
          <h3>{{ item.title | escape | replace: 'Clostridium perfringens', '<i>Clostridium perfringens</i>' }}</h3>
          <p class="yp-auth">{{ item.authors | escape | replace: 'Yitbarek A', '<strong>Yitbarek A</strong>' }}</p>
{% assign previous_url = '' %}
{% for talk in team.items %}
          <p class="yp-cite"><i>{{ talk.meeting | escape }}</i>{% if talk.location %} · {{ talk.location | escape }}{% endif %}{% if talk.reference %} · {{ talk.reference | escape }}{% endif %}{% if talk.url %}{% unless talk.url == previous_url %} <a href="{{ talk.url | escape }}">{{ talk.link_label | escape }}</a>{% endunless %}{% endif %}</p>
{% assign previous_url = talk.url %}
{% endfor %}
        </div>
      </article>
{% endfor %}
{% endfor %}
{% endfor %}
    </section>
  </div>
</div>

<script>
(function(){
 const root=document.querySelector('.yp');
 if(!root)return;
 const bar=root.querySelector('.yp-switch');
 const keys=Array.from(bar.querySelectorAll('button'));
 const clean=s=>s.normalize('NFD').toLowerCase().replace(/[\u0300-\u036f]/g,'').replace(/[–—-]/g,' ');
 const lists=keys.map(button=>{
   const panel=root.querySelector('#'+button.getAttribute('aria-controls'));
   const records=Array.from(panel.querySelectorAll('article'),el=>({el,year:el.dataset.year,text:clean(el.textContent)}));
   const field=panel.querySelector('input'),year=panel.querySelector('select'),count=panel.querySelector('.yp-count');
   button.textContent+=' ('+records.length+')';
   [...new Set(records.map(r=>r.year).filter(Boolean))].sort().reverse().forEach(y=>year.add(new Option(y,y)));
   function update(){
     const words=clean(field.value).trim().split(/\s+/);
     let total=0;
     records.forEach(r=>{
       r.el.hidden=!!((year.value && year.value!==r.year)||!words.every(w=>r.text.includes(w)));
       if(!r.el.hidden)total++;
     });
     count.textContent=total?total+' of '+records.length+' records':'No matches. Try another term or clear the filters.';
   }
   field.addEventListener('input',update);
   year.addEventListener('change',update);
   panel.querySelector('.yp-filters button').addEventListener('click',()=>{field.value='';year.value='';update();field.focus()});
   panel.querySelector('.yp-filters').hidden=false;
   update();
   return panel;
 });
 function show(i){
   lists.forEach((panel,k)=>{panel.hidden=k!==i;keys[k].setAttribute('aria-pressed',String(i===k))});
 }
 keys.forEach((button,i)=>button.addEventListener('click',()=>{show(i);try{history.replaceState(null,'','#'+lists[i].id)}catch(e){}}));
 show(location.hash==='#abstracts'?1:0);
 bar.hidden=false;
})();
</script>
