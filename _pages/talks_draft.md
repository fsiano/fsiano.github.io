---
layout: page
permalink: /draft/talks/
title: talks
nav: false
sitemap: false
---

{% comment %}
  DRAFT of a single page that replaces the "talks" and "conferences" tabs.
  The entries come from _data/talks.yml; this page only lays them out.
{% endcomment %}

#### Invited Presentations and Discussions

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
