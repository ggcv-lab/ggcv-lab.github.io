---
permalink: /people/
title: "People"
---

{% include base_path %}
{% assign pi = site.data.people.pi %}

<h2 id="{{ pi.id }}">Lab Lead</h2>
<div class="pi-card">
  <img src="{% if pi.photo != '' %}{{ base_path }}{{ pi.photo }}{% else %}{{ base_path }}/media/placeholders/person-placeholder.svg{% endif %}" alt="{{ pi.name }}">
  <div class="pi-card__body">
    <h3>{{ pi.name }}</h3>
    <p><strong>{{ pi.title }}</strong></p>
    <ul class="pi-card__roles">{% for r in pi.roles %}<li>{{ r }}</li>{% endfor %}</ul>
    {{ pi.bio | markdownify }}
    <p class="pi-card__links">{% for l in pi.links %}<a href="{% if l.url contains '://' or l.url contains 'mailto:' %}{{ l.url }}{% else %}{{ base_path }}{{ l.url }}{% endif %}">{{ l.label }}</a>{% endfor %}</p>
    {% if pi.email %}<p class="pi-card__email">Email: {{ pi.email }}</p>{% endif %}
  </div>
</div>

{% for g in site.data.people.groups %}{% if g.members.size > 0 %}
<h2>{{ g.title }}</h2>
<div class="people-grid">
  {% for m in g.members %}
  <div class="person">
    {% if m.photo and m.photo != '' %}<img src="{{ base_path }}{{ m.photo }}" alt="{{ m.name }}">{% endif %}
    <p class="person__name">{{ m.name }}</p>
    <p class="person__role">{{ m.role }}</p>
    {% if m.note %}<p class="person__note">{% if m.note_url %}<a href="{{ m.note_url }}">{{ m.note }}</a>{% else %}{{ m.note }}{% endif %}</p>{% endif %}
  </div>
  {% endfor %}
</div>
{% endif %}{% endfor %}
