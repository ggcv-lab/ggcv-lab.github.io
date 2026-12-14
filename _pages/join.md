---
permalink: /join/
title: "Join Us"
subtitle: "Opportunities for visiting researchers, PhD students, postdocs, and master's students."
---

{% include base_path %}{% assign lab = site.data.lab %}{% assign fund = site.data.funding %}

<div class="join-grid">
<div class="lab-box" markdown="1">

### Visiting fellows and researchers

We host **self-funded** visiting master's students, PhD students, and postdocs. Common funding routes include:

- **Erasmus+** mobility for students and staff of European partner institutions
- **Marie Skłodowska-Curie Actions (MSCA) Postdoctoral Fellowships**
- **Fulbright** grants to Finland

</div>
<div class="lab-box" markdown="1">

### PhD students

We are seeking highly motivated PhD students with a history of publications in top AI and computer vision venues, such as **CVPR, ICCV, ECCV, NeurIPS, ICLR, and ICML**.

We welcome applicants who bring their own funding. See [how to join](#how-to-join) and [funding](#funding) below.

</div>
<div class="lab-box" markdown="1">

### Postdocs

We host postdocs who bring their own fellowship, such as an **MSCA Postdoctoral Fellowship** or a Finnish foundation grant. Contact us well before the fellowship deadline so that host support can be agreed. **Academy Research Fellows** are hosted at the department level and establish their own research group at Aalto.

</div>
<div class="lab-box" markdown="1">

### Master's theses

Master's programmes at Aalto University are course-based. We therefore only supervise master's theses of students enrolled at Aalto. Aalto students interested in 3D reconstruction or remote sensing topics are welcome to get in touch.

</div>
</div>

<h2 id="how-to-join">How to join</h2>

<div class="join-steps">
<div class="lab-box" markdown="1">

### PhD students

- Aalto does not offer general PhD scholarships. Doctoral studies are **free of tuition fees**.
- The study right is applied for through the [Aalto Doctoral Programme in Engineering](https://www.aalto.fi/en/study-options/aalto-doctoral-programme-in-engineering), separately from funding. Applications open **four times a year**, with decisions in about a month.
- 2026 application periods: {% for w in fund.admission_windows_2026 %}{{ w }}{% unless forloop.last %}; {% endunless %}{% endfor %}. The 2027 periods are not yet published and are expected to follow the same pattern (January, May, September, November).
- The application needs a **funding plan** (source, amount, start and end dates) and a supervising professor who has agreed beforehand.
- **Direct route:** contact us directly. A position in the lab can start as soon as your scholarship starts, without waiting for the next application period. The formal study-right application still follows the periods above.

See [how to apply for doctoral studies](https://www.aalto.fi/en/doctoral-education/how-to-apply-for-doctoral-studies) for the full requirements.

</div>
<div class="lab-box" markdown="1">

### Postdocs

- There are no admission rounds. A postdoc joins through a **host agreement**, and the fellowship application is the way in. For most fellowships the lab is the host. For the Academy Research Fellowship the host agreement is at the department level, and you establish your own research group at Aalto.
- Fellowships paid through Aalto, such as the Academy Research Fellowship and MSCA Postdoctoral Fellowships, need host support agreed **before submission**. Contact us well before the deadline.

</div>
</div>

<h2 id="funding">Funding</h2>

<p class="fund-intro">Schemes that cover a stipend or most of it, as of {{ fund.as_of }}. Calls change every year, so check each funder's page before applying, including its rules on combining grants. Labels: {% include funding-tag.html status="confirmed" %} read on the funder's or Aalto's page; {% include funding-tag.html status="expected" %} based on last year's call; {% include funding-tag.html status="planned" %} announced but not yet open; {% include funding-tag.html status="unverified" %} third-party figure.</p>

<p class="fund-jump"><a href="#funding-phd">PhD students</a><a href="#funding-postdoc">Postdocs</a><a href="#deadlines">Upcoming deadlines</a></p>

<h3 id="funding-phd">PhD students</h3>

<h4 class="fund-group">Already in Finland or admitted at Aalto</h4>
<p class="fund-note">These need admission to a Finnish doctoral programme, residence in Finland, or a Finnish affiliation. International students can use them after admission or arrival, not from abroad.</p>
<div class="fund-grid">
{% for f in fund.phd_finland %}{% include funding-card.html item=f %}{% endfor %}
</div>

<h4 class="fund-group">Applying from abroad</h4>
<p class="fund-note">We know of no Finnish scheme that international students can win from abroad to fund a full PhD stipend at Aalto. External scholarships, for example from your home country, are welcome.</p>

<h3 id="funding-postdoc">Postdocs</h3>

<h4 class="fund-group">Already in Finland</h4>
<p class="fund-note">These need a Finnish PhD, residence in Finland, or a Finnish affiliation.</p>
<div class="fund-grid">
{% for f in fund.postdoc_finland %}{% include funding-card.html item=f %}{% endfor %}
</div>

<h4 class="fund-group">Applying from abroad</h4>
<div class="fund-grid">
{% for f in fund.postdoc_international %}{% include funding-card.html item=f %}{% endfor %}
</div>

<h2 id="deadlines">Upcoming deadlines</h2>

<div class="fund-table">
<table>
  <thead><tr><th>Date</th><th>Scheme</th><th>For</th><th>Status</th></tr></thead>
  <tbody>
  {% for c in fund.calendar %}<tr><td>{{ c.date }}</td><td>{{ c.scheme }}</td><td>{{ c.for }}</td><td>{% include funding-tag.html status=c.status %}</td></tr>
  {% endfor %}
  </tbody>
</table>
</div>

More options are listed on Aalto's [Funding your doctoral studies](https://www.aalto.fi/en/doctoral-education/funding-your-doctoral-studies) page.

<h2 id="contact">Contact</h2>

<div class="lab-box lab-box--note" markdown="1">

**Please contact us if you have a realistic funding plan, for example through one of the schemes above.** Otherwise, please wait for open calls for funded positions in our projects. Exceptions are made for exceptional candidates with a strong publication record in top venues.

</div>

Email [{{ lab.email }}]({{ "mailto:" | append: lab.email }}) with your CV, a short description of your research interests, and the programme, scholarship, or fellowship you plan to apply to.
