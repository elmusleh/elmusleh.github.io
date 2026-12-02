---
permalink: /
title: "About me"
author_profile: true
description: "Software Engineer | Robotics Master's Student — industrial firmware, embedded systems, and autonomous robotics."
redirect_from: 
  - /about/
  - /about.html
  - /resume
  - /cv
---

{% include base_path %}

I am a software engineer with nearly four years of industrial experience in C#, C++, and embedded systems (Bosch Thermoteknik AB and ALTEN GmbH), currently pursuing an M.Eng. in Intelligent Robotics at Deggendorf Institute of Technology after completing an M.Sc. in Embedded Systems at Uppsala University.

My work sits where software meets real hardware—from production firmware-update and CAN diagnostic tooling relied on by 100+ service technicians across Europe, to hands-on robotics, real-time control, computer vision, and modern CI/CD and AI-assisted engineering workflows.

## Technical Skills

<div id="cv-skills-cloud" class="skills-container" style="visibility: hidden"
     data-feed-url='{{ "/assets/skills-feed.json" | relative_url }}'
     data-skills-url='{{ "/skills/" | relative_url }}'>
  <!-- Static fallback for SEO and no-JS environments -->
  {% assign all_docs = site.education | concat: site.experience | concat: site.projects | concat: site.publications %}
  {% assign raw_tags = "" | split: "" %}
  {% for doc in all_docs %}
    {% if doc.tags %}
      {% assign raw_tags = raw_tags | concat: doc.tags %}
    {% endif %}
  {% endfor %}
  {% assign unique_tags = raw_tags | uniq | sort %}
  {% for tag in unique_tags %}
    <a href="{{ '/skills/' | relative_url }}?tag={{ tag | cgi_escape }}" class="cv-skill-badge">{{ tag }}</a>
  {% endfor %}
</div>

<noscript><style>#cv-skills-cloud{visibility:visible!important}</style></noscript>
<script src="{{ '/assets/js/skills-cloud.js' | relative_url }}?v={{ site.time | date: '%s' }}"></script>

## Work Experience

{% for post in site.experience reversed %}

### [{{ post.title }}]({{ post.url }})

<p><em>{{ post.venue }} | {% include duration-calculator.html start_date=post.date end_date=post.end_date %}</em></p>
  {% if post.bullets %}
  <ul>
    {% for bullet in post.bullets %}
      <li>{{ bullet }}</li>
    {% endfor %}
  </ul>
  {% endif %}
{% endfor %}

## Education

{% for post in site.education reversed %}

### [{{ post.title }}]({{ post.url }})

<p><em>{{ post.venue }} | {{ post.excerpt | strip_html | strip_newlines }}</em></p>
  {% if post.bullets %}
  <ul>
    {% for bullet in post.bullets %}
      <li>{{ bullet }}</li>
    {% endfor %}
  </ul>
  {% endif %}
{% endfor %}

## Language Skills

{% assign ranked_languages = site.languages | sort: "title" | sort: "level_order" | reverse | slice: 0, 3 %}
{% if ranked_languages.size > 0 %}
<ul>
{% for post in ranked_languages %}
  <li><a href="{{ post.url }}">{{ post.title }}</a> — <em>{{ post.proficiency }}</em></li>
{% endfor %}
</ul>
{% else %}
No language entries available yet.
{% endif %}

## Certifications, Workshops, and Awards

### Hackathon Awards

- [**1st Place: BYOD Smart Automation Hackathon**]({{ base_path }}/certifications/2026-09-20-iaa-transportation-hackathon/) — IAA Transportation / prototype.club (*Sep 2026*)
- [**1st Place: AI & Robotics Hackathon (Smart Robotics Track)**]({{ base_path }}/projects/2026-JETANK-Autonomous-Bottle-Cap-Collector/) — Hacklab Berlin (*Jun 2026*)
- [**3rd Place: SmartRegion Track (Black Forest Hackathon)**]({{ base_path }}/files/certifications/award/Black%20Forest%20Hackathon%20May%202026.pdf) — BadenCampus / Nagarro (*May 2026*)
- [**1st Place: Carlsberg Hackathon**]({{ base_path }}/files/certifications/award/Carlsberg%E2%80%99s%20Hackathon.pdf) — Carlsberg Group (*Nov 2020*)

### Academic Honors

- **Four Certificates of Honor** during bachelor's studies for maintaining a high GPA — Near East University (*Jun 2018*)
  - High Honour (GPA 3.64/4, 3.52/4)
  - Honour (GPA 3.30/4, 3.22/4)

### Certifications & Workshops

{% assign non_award_certs = site.certifications | where_exp: "item", "item.type != 'award'" | sort: "date" | reverse | slice: 0, 6 %}
{% if non_award_certs.size > 0 %}
<ul>
{% for post in non_award_certs %}
  <li><a href="{{ post.url }}">{{ post.title }}</a> — <em>{{ post.issued_by | default: post.platform }} | {{ post.date | date: "%B %Y" }}</em></li>
{% endfor %}
</ul>
{% else %}
No certifications entries available yet.
{% endif %}

<div class="cv-download-links">
<a href="{{ '/certifications/' | relative_url }}" class="btn btn--info">🎓️ View all certifications &amp; workshops</a>
</div>

## Publications

{% assign latest_publications = site.publications | sort: "date" | reverse | slice: 0, 3 %}
{% for post in latest_publications %}

### [{{ post.title }}]({{ post.url }})

<p><em>{{ post.citation | default: post.excerpt | strip_newlines | truncatewords: 50 }}</em></p>
{% endfor %}

<div class="cv-download-links">
<a href="{{ '/publications/' | relative_url }}" class="btn btn--info">📄 View all publications</a>
</div>

## Projects

{% assign latest_projects = site.projects | sort: "date" | reverse | slice: 0, 3 %}
{% for post in latest_projects %}

### [{{ post.title }}]({{ post.url }})

<p><em>{{ post.excerpt | markdownify | strip_html | strip_newlines | truncatewords: 50 }}</em></p>
{% endfor %}

<div class="cv-download-links">
<a href="{{ '/projects/' | relative_url }}" class="btn btn--info">🛠️ View all projects</a>
</div>
