#!/usr/bin/env python3
"""
Generate assets/skills-feed.json from Jekyll portfolio collections.
Reads front-matter tags and inline {% include skill.html %} references across
experience, projects, publications, and education, normalizing canonical skill names.
"""

import json
import os
import re
import yaml

COLLECTION_LABELS = {
    'experience': 'Experience',
    'projects': 'Project',
    'publications': 'Publication',
    'education': 'Education',
}

# Canonical alias map so spelling/case drift never fragments the skills matrix.
ALIASES = {
    'c (programming language)': 'C',
    'c programming': 'C',
    'embedded c': 'C',
    'c++ programming': 'C++',
    'python (programming language)': 'Python',
    '.net framework': '.NET',
    'can bus': 'CAN Bus',
    'can communication': 'CAN Bus',
    'embedded systems': 'Embedded Systems',
    'embedded': 'Embedded Systems',
    'object-oriented programming (oop)': 'OOP',
    'solid design principles': 'SOLID Principles',
    'solid principles': 'SOLID Principles',
    'clean code practices': 'Clean Code',
    'clean coding': 'Clean Code',
    'agile methodologies': 'Agile',
    'unit test': 'Unit Testing',
    'unit tested': 'Unit Testing',
    'multithreaded applications': 'Multithreading',
    'ai-assisted': 'AI-Assisted Development',
    'ai-assisted development': 'AI-Assisted Development',
    'vibe coding': 'AI-Assisted Development',
    'react.js': 'React',
    'apollo graphql': 'GraphQL',
    'graphql api': 'GraphQL',
    'internet protocol suite (tcp/ip)': 'TCP/IP',
    'unified modeling language (uml)': 'UML',
    'hil testing': 'MIL/HIL Testing',
    'mil testing': 'MIL/HIL Testing',
    'mil': 'MIL/HIL Testing',
    'hil': 'MIL/HIL Testing',
    'state machine': 'State Machine',
    'state machine diagram': 'State Machine',
    'sensor fusion': 'Sensor Fusion',
    'imu sensor': 'IMU',
    'signal analysis': 'Signal Processing',
    'signal filtering': 'Signal Processing',
    'keil uvision': 'Keil μVision',
    'keil μvision': 'Keil μVision',
    'stm32cubemx': 'STM32',
    'control system': 'Control Systems',
    'smart contract': 'Smart Contracts',
    'smart contracts': 'Smart Contracts',
    'blockchain': 'Blockchain',
    'nvidia jetson': 'NVIDIA Jetson',
    'microcontroller': 'Embedded Systems',
    'mcu': 'Embedded Systems',
    'hardware': 'Hardware Setup',
    'pci-express': 'PCIe',
    'pci-e 16x': 'PCIe',
    'mini pci-e 16x': 'PCIe',
    'gpus': 'GPU',
    'pitchbend': 'Pitchbend',
    'octaves': 'MIDI',
    'octave': 'MIDI',
    'resistance': 'Resistance Sensing',
    'api': 'REST API',
}

# Drop overly granular/noisy inline words that are not standalone skills.
IGNORED_TAGS = {
    'hackathon', 'laptop', 'smartphones', 'physical activity', 'group planning',
    'graphics processing', 'integrated graphics', 'decentralized', 'insurer contract',
    'behavioral signals', 'behavioral risk', 'behavioral engine', 'browser fingerprint engine',
    'voltage divider', 'chromatic scale', 'requirement', 'test data', 'graphics',
    'physical installation', 'security', 'network monitoring', 'web3',
    'microsoft visual studio code', 'visual studio code', 'cascading style sheets (css)',
    'html5', 'software development', 'software lifecycle', 'peer reviews',
    'code refactoring', 'user interface design', 'v-model', 'xml', 'json',
    'debugging', 'supply chain',
}


def parse_front_matter(content):
    """Parse YAML front matter from a Markdown file."""
    if content.startswith('---'):
        parts = content.split('---', 2)
        if len(parts) >= 3:
            try:
                data = yaml.safe_load(parts[1]) or {}
                return data, parts[2]
            except yaml.YAMLError:
                return {}, content
    return {}, content


def extract_inline_skills(body):
    """Extract inline skill tags from {% include skill.html text="..." %}."""
    return re.findall(r'{%\s*include\s+skill\.html\s+text="([^"]+)"\s*%}', body)


def normalize_tag(raw_tag):
    """Return canonical skill name, or None if ignored."""
    if not isinstance(raw_tag, str):
        return None
    cleaned = raw_tag.strip()
    if not cleaned:
        return None
    low = cleaned.lower()
    if low in IGNORED_TAGS:
        return None
    return ALIASES.get(low, cleaned)


def generate_skills_feed(repo_root):
    """Generate assets/skills-feed.json from portfolio collections."""
    collections = ['experience', 'projects', 'publications', 'education']
    all_docs = []

    for collection in collections:
        collection_path = os.path.join(repo_root, '_' + collection)
        if not os.path.isdir(collection_path):
            continue

        for filename in sorted(os.listdir(collection_path)):
            if not filename.endswith(('.md', '.html')):
                continue

            file_path = os.path.join(collection_path, filename)
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
            except (IOError, UnicodeDecodeError):
                continue

            front_matter, body = parse_front_matter(content)
            if not front_matter:
                continue

            title = str(front_matter.get('title', '')).strip()
            venue = str(front_matter.get('venue', '')).strip()
            raw_date = front_matter.get('date', '')
            date_str = str(raw_date) if raw_date else ''
            url = front_matter.get('url', '')
            if not url:
                slug = os.path.splitext(filename)[0]
                url = f"/{collection}/{slug}/"

            fm_tags = front_matter.get('tags', [])
            if not isinstance(fm_tags, list):
                fm_tags = []

            inline_tags = extract_inline_skills(body)
            canonical_tags = []
            seen = set()
            for raw in fm_tags + inline_tags:
                norm = normalize_tag(raw)
                if norm and norm.lower() not in seen:
                    seen.add(norm.lower())
                    canonical_tags.append(norm)

            canonical_tags.sort(key=lambda s: s.lower())

            if canonical_tags:
                all_docs.append({
                    'title': title,
                    'venue': venue,
                    'collection': COLLECTION_LABELS[collection],
                    'date': date_str,
                    'url': url,
                    'tags': canonical_tags,
                })

    all_docs.sort(key=lambda x: (x.get('date', ''), x.get('title', '')), reverse=True)

    skills_feed_path = os.path.join(repo_root, 'assets', 'skills-feed.json')
    with open(skills_feed_path, 'w', encoding='utf-8') as f:
        json.dump(all_docs, f, indent=2, ensure_ascii=False)
        f.write('\n')

    unique_tags = {t for doc in all_docs for t in doc['tags']}
    print(f"Generated {skills_feed_path}: {len(all_docs)} documents, {len(unique_tags)} canonical skills")


if __name__ == '__main__':
    repo_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    generate_skills_feed(repo_root)
