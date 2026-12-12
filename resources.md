---
layout: default
title: Resources
permalink: /resources/
---

<style>
.lab-resources { max-width: 1370px; margin: 0 auto 44px; color: #203a4e; font: 17px/1.6 Arial, sans-serif; }
.lab-resources .resources-header { padding: clamp(26px, 4vw, 54px) 7%; background: linear-gradient(110deg, #d9edff, #edf7ff); border-top: 4px solid #00539f; }
.lab-resources .resources-header p { margin: 0; color: #00539f; font-weight: 600; }
.lab-resources h1, .lab-resources h2 { color: #103b60; font-family: Georgia, serif; font-weight: normal; text-align: left; border: 0; }
.lab-resources h1 { font-size: clamp(40px, 5vw, 68px); margin: 8px 0; }
.lab-resources h1::after { content: ""; display: block; width: 70px; height: 4px; margin-top: 12px; background: #ffd200; }
.lab-resources .resources-body { margin: 32px 7%; max-width: 78ch; }
.lab-resources section + section { margin-top: 32px; padding-top: 8px; border-top: 1px solid #c4dbe9; }
.lab-resources dt { font-weight: 600; margin-top: 14px; }
.lab-resources dd { margin-left: 0; }
.lab-resources a { color: #004b89; text-underline-offset: 3px; }
</style>

<div class="lab-resources">
  <div class="resources-header">
    <p>Yitbarek Lab · University of Delaware</p>
    <h1>Resources</h1>
  </div>
  <div class="resources-body">
    <section>
      <h2>16S microbiome analysis</h2>
      <p>We use 16S rRNA gene sequencing to study bacterial communities in the chicken gut.</p>
      <dl>
        <dt><a href="https://benjjneb.github.io/dada2/tutorial.html">DADA2 tutorial</a></dt>
        <dd>We filter and denoise sequencing reads to identify amplicon sequence variants (ASVs) and count them in each sample.</dd>
        <dt><a href="https://github.com/picrust/picrust2/wiki">PICRUSt2 documentation</a></dt>
        <dd>We use the 16S sequences and their abundances to predict the functional potential of the microbial community.</dd>
      </dl>
    </section>
    <section>
      <h2>RNA-seq analysis</h2>
      <p>We use <a href="https://usegalaxy.org/">Galaxy</a> to analyze single-end Illumina RNA-seq reads and compare gene expression across experimental groups in chickens.</p>
      <dl>
        <dt><a href="https://github.com/s-andrews/FastQC">FastQC</a> and <a href="https://docs.seqera.io/multiqc">MultiQC</a></dt>
        <dd>We check read quality for each sample with FastQC, then compare the reports side by side with MultiQC.</dd>
        <dt><a href="https://github.com/alexdobin/STAR">STAR</a></dt>
        <dd>We align reads to the chicken reference genome, including reads that span splice junctions.</dd>
        <dt><a href="https://subread.sourceforge.net/featureCounts.html">featureCounts</a></dt>
        <dd>We count the reads assigned to each annotated gene in each sample.</dd>
        <dt><a href="https://bioconductor.org/packages/DESeq2/">DESeq2</a></dt>
        <dd>We use raw gene counts to test for differences in expression between groups. DESeq2 accounts for differences in sequencing depth during the analysis.</dd>
      </dl>
      <p><a href="https://training.galaxyproject.org/topics/transcriptomics/tutorials/ref-based/tutorial.html">Hands-on tutorial from the Galaxy Training Network</a></p>
    </section>
  </div>
</div>
