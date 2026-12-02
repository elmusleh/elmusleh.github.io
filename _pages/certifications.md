---
title: "Certifications, Workshops, and Awards"
permalink: /certifications/
description: "Awards, specialized workshops, and certifications across robotics, embedded systems, AI, and software engineering."
author_profile: true
redirect_from: 
  - /certificate
  - /awards
  - /courses
  - /accomplishments
  - /workshops
layout: archive
---

{% include base_path %}

This page serves as the complete record of my hackathon awards, academic honors, specialized workshops, and technical certifications, organized with core engineering credentials first and earlier general coursework preserved below.

## Awards

---
{% assign awards = site.certifications | where: "type", "award" | sort: "date" | reverse %}
{% if awards.size > 0 %}
  {% for post in awards %}
    {% include certification-compact.html %}
  {% endfor %}
{% endif %}

<br>

## Workshops

---
{% assign workshops = site.certifications | where: "type", "workshop" | sort: "date" | reverse %}
{% if workshops.size > 0 %}
  {% for post in workshops %}
    {% include certification-compact.html %}
  {% endfor %}
{% endif %}

<br>

## Core Engineering Certifications

---
Organized by domain and sorted newest first.

### Generative AI &amp; Machine Learning

{% assign ai_certifications = site.certifications | where: "category", "AI/ML" | sort: "date" | reverse %}
{% if ai_certifications.size > 0 %}
  {% for post in ai_certifications %}
    {% include certification-compact.html %}
  {% endfor %}
{% endif %}

### Programming Languages

{% assign programming_certifications = site.certifications | where: "category", "Programming Languages" | sort: "date" | reverse %}
{% if programming_certifications.size > 0 %}
  {% for post in programming_certifications %}
    {% include certification-compact.html %}
  {% endfor %}
{% endif %}

### DevOps

{% assign devops_certifications = site.certifications | where: "category", "DevOps" | sort: "date" | reverse %}
{% if devops_certifications.size > 0 %}
  {% for post in devops_certifications %}
    {% include certification-compact.html %}
  {% endfor %}
{% endif %}

<br>

## Earlier &amp; Additional Courses (Full Archive)

---

{% assign cybersecurity_certifications = site.certifications | where: "category", "Cybersecurity" | sort: "date" | reverse %}
{% if cybersecurity_certifications.size > 0 %}
<details class="cert-archive-group">
  <summary>Cybersecurity &amp; Ethical Hacking ({{ cybersecurity_certifications.size }})</summary>
  <div class="cert-archive-group__body">
  {% for post in cybersecurity_certifications %}
    {% include certification-compact.html %}
  {% endfor %}
  </div>
</details>
{% endif %}

{% assign quantum_certifications = site.certifications | where: "category", "Quantum Computing" | sort: "date" | reverse %}
{% if quantum_certifications.size > 0 %}
<details class="cert-archive-group">
  <summary>Quantum Computing ({{ quantum_certifications.size }})</summary>
  <div class="cert-archive-group__body">
  {% for post in quantum_certifications %}
    {% include certification-compact.html %}
  {% endfor %}
  </div>
</details>
{% endif %}

{% assign professional_certifications = site.certifications | where: "category", "Professional & Other Skills" | sort: "date" | reverse %}
{% if professional_certifications.size > 0 %}
<details class="cert-archive-group">
  <summary>Professional, Academic &amp; Other Courses ({{ professional_certifications.size }})</summary>
  <div class="cert-archive-group__body">
  {% for post in professional_certifications %}
    {% include certification-compact.html %}
  {% endfor %}
  </div>
</details>
{% endif %}
