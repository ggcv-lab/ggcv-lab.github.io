---
permalink: /research/
title: "Research"
subtitle: "Two complementary areas of computer vision for built and natural environments."
---

{% include base_path %}

{% for area in site.data.research_areas %}
<section class="research-area" id="{{ area.id }}">
  <h2>{{ area.title }}</h2>
  <p class="lab-lead">{{ area.tagline }}</p>
  <div class="research-lists">
    <div><strong>Current focus</strong><ul class="lab-chips">{% for f in area.focus %}<li>{{ f }}</li>{% endfor %}</ul></div>
    <div><strong>Applications</strong><ul class="lab-chips">{% for a in area.applications %}<li>{{ a }}</li>{% endfor %}</ul></div>
  </div>
  <div class="media-row">
    {% capture img_hint %}media/research/{{ area.id }}/cover.jpg{% endcapture %}
    {% capture vid_hint %}media/research/{{ area.id }}/demo.mp4{% endcapture %}
    {% include media-figure.html src=area.cover alt=area.title hint=img_hint %}
    {% include media-figure.html src=area.video poster=area.video_poster kind="video" hint=vid_hint %}
  </div>
  <h3>Selected publications</h3>
  <ul class="pub-list">
  {% for s in site.data.publications.sections %}{% for p in s.items %}{% if area.selected contains p.key %}
    {% include pub-item.html pub=p %}
  {% endif %}{% endfor %}{% endfor %}
  </ul>
</section>
{% endfor %}

<p>See all <a href="{{ base_path }}/publications/">publications</a>.</p>
