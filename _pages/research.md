---
layout: page
permalink: /research/
title: research
nav: true
nav_order: 1
---

{% comment %} The papers come from _bibliography/papers.bib, in the order they appear in that file. {% endcomment %}

## published and accepted papers

<div class="publications">

{% bibliography --group_by none --query @article %}

</div>

## selected working papers

<div class="publications">

{% bibliography --group_by none --query @unpublished %}

</div>
