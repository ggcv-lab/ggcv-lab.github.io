---
permalink: /research/
title: "Research"
subtitle: "Two complementary areas of computer vision for built and natural environments."
---

{% include base_path %}

{% assign default_area = site.data.lab.default_research_area | default: site.data.research_areas.first.id %}
<div class="lab-tabs" role="tablist" data-default="{{ default_area }}">
  {% for area in site.data.research_areas %}<a role="tab" href="#{{ area.id }}" aria-controls="{{ area.id }}" aria-selected="{% if area.id == default_area %}true{% else %}false{% endif %}">{{ area.title }}</a>{% endfor %}
</div>

{% for area in site.data.research_areas %}
<section class="research-area" id="{{ area.id }}" role="tabpanel">
  <h2>{{ area.title }}</h2>
  <p class="lab-lead">{{ area.tagline }}</p>
  <div class="research-lists">
    <div><strong>Current focus</strong><ul class="lab-chips">{% for f in area.focus %}<li>{{ f }}</li>{% endfor %}</ul></div>
    <div><strong>Applications</strong><ul class="lab-chips">{% for a in area.applications %}<li>{{ a }}</li>{% endfor %}</ul></div>
  </div>
  {% unless area.research_media == false %}
  <div class="media-row">
    {% capture img_hint %}media/research/{{ area.id }}/cover.jpg{% endcapture %}
    {% capture vid_hint %}media/research/{{ area.id }}/demo.mp4{% endcapture %}
    {% if area.videos %}{% for v in area.videos %}{% include media-figure.html src=v.src poster=v.poster kind="video" caption=v.caption credit=v.credit %}{% endfor %}{% else %}
    {% if area.video == "" or area.research_image %}{% assign rimg = area.research_image | default: area.cover %}
    {% include media-figure.html src=rimg alt=area.title hint=img_hint %}{% endif %}
    {% include media-figure.html src=area.video poster=area.video_poster kind="video" hint=vid_hint %}{% endif %}
  </div>
  {% endunless %}
  {% for pr in area.projects %}{% include project-demo.html pr=pr %}{% endfor %}
  {% if area.gallery %}
  <h3>More projects</h3>
  <div class="lab-gallery">
    {% for g in area.gallery %}
    <div class="lab-gallery__item">
      <video class="lab-autoplay" src="{{ base_path }}{{ g.video }}"{% if g.poster %} poster="{{ base_path }}{{ g.poster }}"{% endif %} muted loop playsinline preload="none" controls></video>
      <h4>{{ g.title }}</h4>
      <p>{{ g.caption }}</p>
      {% if g.links %}<p class="lab-gallery__links">{% for l in g.links %}<a href="{{ l.url }}">{{ l.label }}</a>{% endfor %}</p>{% endif %}
    </div>
    {% endfor %}
  </div>
  {% endif %}
  <h3>Selected publications</h3>
  <ul class="pub-list">
  {% for s in site.data.publications.sections %}{% for p in s.items %}{% if area.selected contains p.key %}
    {% include pub-item.html pub=p %}
  {% endif %}{% endfor %}{% endfor %}
  </ul>
</section>
{% endfor %}

<p>See all <a href="{{ base_path }}/publications/">publications</a>.</p>

<script>
  /* Tabs: one research area at a time, selected by #geospatial / #geometric. */
  (function () {
    var tabs = [].slice.call(document.querySelectorAll(".lab-tabs [role=tab]"));
    var panels = tabs.map(function (t) { return document.getElementById(t.getAttribute("aria-controls")); });
    function show(id) {
      if (!panels.some(function (p) { return p.id === id; })) id = document.querySelector(".lab-tabs").getAttribute("data-default") || panels[0].id;
      tabs.forEach(function (t, i) {
        var on = panels[i].id === id;
        t.setAttribute("aria-selected", on ? "true" : "false");
        panels[i].hidden = !on;
      });
    }
    tabs.forEach(function (t) {
      t.addEventListener("click", function (e) {
        e.preventDefault();
        var id = t.getAttribute("aria-controls");
        try { history.replaceState(null, "", "#" + id); } catch (err) {}
        show(id);
      });
    });
    window.addEventListener("hashchange", function () { show(location.hash.slice(1)); });
    show(location.hash.slice(1));
  })();
</script>
