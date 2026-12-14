---
permalink: /
title: "Geospatial and Geometric Computer Vision Lab"
hero: true
redirect_from:
  - /about/
  - /about.html
---

{% include base_path %}{% assign lab = site.data.lab %}{% assign pi = site.data.people.pi %}

<p class="lab-lead">The <strong>{{ lab.name }}</strong> is part of the <a href="{{ lab.group_url }}">{{ lab.group }}</a> in the {{ lab.department }} at <strong>{{ lab.university }}</strong>. We develop AI and computer vision methods for studying built and natural environments, from 3D reconstruction of cities to satellite monitoring of forests and croplands.</p>

<h2>Research</h2>
<div class="lab-feature-grid">
{% for area in site.data.research_areas %}{% assign demo = false %}{% for pr in area.projects %}{% if pr.id == lab.featured_project %}{% assign demo = pr %}{% endif %}{% endfor %}
<section class="lab-feature">
  {% if demo %}<iframe class="lab-demo" src="{{ base_path }}{{ demo.demo }}" title="{{ demo.title }}: interactive demo" loading="lazy" allow="fullscreen"></iframe>
  {% elsif area.video and area.video != "" %}<video class="lab-autoplay" src="{{ base_path }}{{ area.video }}"{% if area.video_poster and area.video_poster != "" %} poster="{{ base_path }}{{ area.video_poster }}"{% endif %} muted autoplay loop playsinline preload="metadata"></video>{% endif %}
  <h3><a href="{{ base_path }}/research/#{{ area.id }}">{{ area.title }}</a></h3>
  <p>{{ area.tagline }}</p>
  <p><a href="{{ base_path }}/research/#{{ area.id }}">More &rarr;</a></p>
</section>
{% endfor %}
</div>

<div class="lab-home-grid">
  <div>
    <h2>Latest news</h2>
    {% include news-list.html limit=6 %}
    <p><a href="{{ base_path }}/news/">All news</a></p>
  </div>
  <div>
    <div class="lab-box">
      <h3>Lab lead</h3>
      <div class="lab-lead-person">
        <img src="{{ base_path }}{{ pi.photo }}" alt="{{ pi.name }}">
        <p><strong>{{ pi.name }}</strong><br>{{ pi.title }}</p>
      </div>
      <p><a href="{{ base_path }}/people/#{{ pi.id }}">Profile</a> · <a href="{{ base_path }}/files/CV_Gao.pdf">CV</a></p>
      {% if pi.email %}<p class="lab-lead-email">Email: {{ pi.email }}</p>{% endif %}
    </div>
  </div>
</div>
