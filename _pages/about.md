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
{% include research-cards.html %}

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
    </div>
  </div>
</div>
