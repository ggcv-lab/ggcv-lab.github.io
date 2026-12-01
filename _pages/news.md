---
permalink: /news/
title: "News"
subtitle: "Publications, appointments, and events."
---

{% for post in site.categories.news %}
<div class="news-item" id="{{ post.slug }}">
{{ post.content }}
</div>
{% unless forloop.last %}<hr>{% endunless %}
{% endfor %}
