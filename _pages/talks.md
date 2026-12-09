---
layout: page
permalink: /talks/
title: talks
nav: true
nav_order: 2
---

{% comment %}
  The entries of the two year-by-year lists come from _data/talks.yml: to add or change
  a talk or a conference, edit that file. This page only lays them out.
{% endcomment %}

#### Research Talks

<dl class="by-year">
{%- for y in site.data.talks -%}
{%- if y.talks -%}
<dt>{{ y.year }}</dt><dd>{%- for t in y.talks -%}{{ t | escape }}{%- unless forloop.last -%}&nbsp;· {% endunless -%}{%- endfor -%}</dd>
{%- endif -%}
{%- endfor -%}
</dl>

#### Other Conferences Attended

<dl class="by-year">
{%- for y in site.data.talks -%}
{%- if y.conferences -%}
<dt>{{ y.year }}</dt><dd>{%- for c in y.conferences -%}{{ c | escape }}{%- unless forloop.last -%}&nbsp;· {% endunless -%}{%- endfor -%}</dd>
{%- endif -%}
{%- endfor -%}
</dl>

#### Media Contributions

[Faculti.net](https://faculti.net/transfer-learning-and-textual-analysis-of-accounting-disclosures/)<br>
_Interview: Machine Learning in Disclosure Research_

[The FinReg Blog - Duke University School of Law](https://sites.law.duke.edu/thefinregblog/2022/06/14/changes-in-risk-factor-disclosures-and-the-variance-risk-premium/)<br>
_"Changes in Risk Factor Disclosures and the Variance Risk Premium"_
