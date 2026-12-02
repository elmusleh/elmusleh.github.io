#!/usr/bin/env python3
"""
Auto-detect canonical technical skills across all Jekyll collections
(_experience, _projects, _publications, _education, _certifications, _posts)
and generate assets/skills-feed.json.

Usage:
  python3 scripts/generate_skills_feed.py              # regenerate assets/skills-feed.json
  python3 scripts/generate_skills_feed.py --sync-tags  # also sync canonical technical tags in portfolio front matter
  python3 scripts/generate_skills_feed.py --check      # exit non-zero if assets/skills-feed.json is stale (CI)
"""

import argparse
import json
import os
import re
import sys
import yaml

COLLECTION_LABELS = {
    'experience': 'Experience',
    'projects': 'Project',
    'publications': 'Publication',
    'education': 'Education',
    'certifications': 'Certification',
    'posts': 'Blog',
}

# Ordered (canonical_name, regex_pattern) for strict, boundary-safe auto-detection
# of genuine technical skills from page text (title, excerpt, bullets, body).
# NOTE: 'C' uses explicit context patterns so it never falsely matches C++, C#, or normal words.
SKILL_PATTERNS = [
    # Core Software Engineering
    ('C#', r'(?<![A-Za-z0-9_])(?:C#|Csharp|C-Sharp)(?![A-Za-z0-9_])'),
    ('.NET', r'(?<![A-Za-z0-9_])\.NET(?:\s*Framework|\s*MAUI)?(?![A-Za-z0-9_])'),
    ('C++', r'(?<![A-Za-z0-9_])C\+\+(?![A-Za-z0-9_])'),
    ('C', r'(?<![A-Za-z0-9_+#/])(?:Embedded\s+C|C/C\+\+|C\s+Programming|C\s+Certification|CodinGame\s+C\b|in\s+C\b|C\s*\(Programming\s+Language\))(?![+#])'),
    ('Python', r'\bPython\b'),
    ('TypeScript', r'\bTypeScript\b'),
    ('JavaScript', r'\b(?:JavaScript|ES6)\b'),
    ('Bash', r'\b(?:Bash|Shell\s+script(?:ing)?)\b'),
    ('OOP', r'\b(?:OOP|Object-Oriented\s+Programming|Classes\s+and\s+Objects)\b'),
    ('Multithreading', r'\b(?:Multithreading|Multi-?threaded|Concurrency)\b'),
    ('Unit Testing', r'\b(?:Unit\s+Test(?:ing|ed|s)?|pytest|TDD|Test\s+Automation|Test\s+Case\s+Generation)\b'),

    # Robotics & Control
    ('ROS 2', r'\bROS\s*2\b'),
    ('Nav2', r'\bNav2\b'),
    ('Gazebo', r'\bGazebo(?:\s+Harmonic|\s+Classic)?\b'),
    ('SLAM', r'\b(?:SLAM|slam_toolbox)\b'),
    ('Autonomous Navigation', r'\b(?:Autonomous\s+Navigation|Autonomous\s+Mobile\s+Systems|AMCL)\b'),
    ('PID Control', r'\bPID(?:\s+Control|\s+approach)?\b'),
    ('Control Systems', r'\b(?:Control\s+Engineering|Control\s+Systems\s+Engineering|LQR|MPC)\b'),
    ('Computer Vision', r'\bComputer\s+Vision\b'),
    ('MediaPipe', r'\bMediaPipe\b'),
    ('OpenCV', r'\bOpenCV\b'),
    ('AprilTag', r'\bAprilTag\b'),
    ('LiDAR', r'\bLiDAR\b'),
    ('MuJoCo', r'\bMuJoCo\b'),
    ('Robot Arm', r'\b(?:Robot(?:ic)?\s+Arm|ElRobot|7\+1\s*DOF|4-DOF)\b'),
    ('Sensor Fusion', r'\bSensor\s+Fusion\b'),
    ('Signal Processing', r'\b(?:Signal\s+Processing|Signal\s+Analysis|Signal\s+Filtering)\b'),

    # Hardware & Embedded Systems
    ('Embedded Systems', r'\b(?:Embedded\s+Systems?|Embedded\s+Firmware|Microcontroller\s+Programming)\b'),
    ('Real-Time Systems', r'\bReal-?Time\s+Systems?\b'),
    ('STM32', r'\bSTM32(?:Cube(?:MX)?|F10x)?\b'),
    ('ARM Cortex-M', r'\b(?:ARM\s+Cortex-M\d*|Cortex-M\d*|TM4C)\b'),
    ('FreeRTOS', r'\bFreeRTOS\b'),
    ('ESP32', r'\bESP32\b'),
    ('ATmega328p', r'\bATmega328[pP]\b'),
    ('Arduino', r'\bArduino\b'),
    ('Raspberry Pi', r'\bRaspberry\s+Pi\b'),
    ('NVIDIA Jetson', r'\b(?:NVIDIA\s+)?Jetson(?:\s+Nano)?\b'),
    ('CAN Bus', r'\b(?:CAN\s+[Bb]us|CAN\s+communication|CAN\s+flashing|CAN\s+baud|CAN\s+messages|CAN/UDS)\b'),
    ('Vector CANalyzer', r'\b(?:Vector\s+)?CANalyzer\b'),
    ('Vector CANoe', r'\b(?:Vector\s+)?CANoe\b'),
    ('MATLAB', r'\bMATLAB\b'),
    ('Simulink', r'\bSimulink\b'),
    ('Model-Based Design', r'\b(?:Model-Based\s+Design|Embedded\s+Coder)\b'),
    ('MIL/HIL Testing', r'\b(?:MIL/HIL|MIL\s+and\s+HIL|HIL\s+testing|MIL\s+testing|Hardware-in-the-Loop|Model-in-the-Loop)\b'),
    ('Keil μVision', r'\bKeil\s*(?:μ|u)Vision\b'),
    ('IMU', r'\b(?:IMU|MPU6050)\b'),
    ('PCIe', r'\b(?:PCIe|PCI-?Express|PCI-?E)\b'),
    ('3D Printing', r'\b(?:3D\s+Printing|Additive\s+Manufacturing)\b'),
    ('MIDI', r'\bMIDI\b'),

    # Architecture & Protocols
    ('SOLID Principles', r'\bSOLID(?:\s+(?:Design\s+)?Principles)?\b'),
    ('State Machine', r'\b(?:State\s+Machines?|FSM|Finite\s+State\s+Machine)\b'),
    ('UML', r'\b(?:UML|Unified\s+Modeling\s+Language)\b'),
    ('Requirements Traceability', r'\bRequirements?\s+Traceability\b'),
    ('TCP/IP', r'\bTCP/IP\b'),
    ('Networking', r'\b(?:Network\s+Installation|Network\s+Architecture|Structured\s+Cabling)\b'),
    ('Hardware Troubleshooting', r'\b(?:Hardware\s+Setup|Hardware\s+Integration|Troubleshooting)\b'),
    ('Bluetooth', r'\b(?:Bluetooth|HC-05|BLE)\b'),
    ('MQTT', r'\bMQTT\b'),
    ('Modbus', r'\bModbus\b'),
    ('REST API', r'\bREST\s+API\b'),
    ('Neo4j', r'\bNeo4j\b'),
    ('GraphQL', r'\bGraphQL\b'),
    ('PostgreSQL', r'\bPostgreSQL\b'),
    ('SQLite', r'\bSQLite\b'),
    ('Supabase', r'\bSupabase\b'),

    # Modern Dev & CI/CD
    ('Linux', r'\b(?:Linux|Ubuntu|Debian|Linux\s+Mint)\b'),
    ('Git', r'\bGit\b(?!Hub)'),
    ('GitHub Actions', r'\bGitHub\s+Actions\b'),
    ('Docker', r'\bDocker\b'),
    ('CI/CD', r'\bCI/CD\b'),
    ('Jira', r'\bJira\b'),
    ('Confluence', r'\bConfluence\b'),
    ('Agile', r'\b(?:Agile|Scrum)\b'),
    ('Visual Studio', r'\bVisual\s+Studio\b(?!\s+Code)'),
    ('Azure', r'\bAzure\b'),
    ('Playwright', r'\bPlaywright\b'),

    # AI, Web & Automation
    ('Claude', r'\bClaude\b'),
    ('MCP', r'\bMCP\b'),
    ('LLM', r'\bLLMs?\b'),
    ('Generative AI', r'\b(?:Generative\s+AI|GenAI)\b'),
    ('Machine Learning', r'\b(?:Machine\s+Learning|Neural\s+Networks?)\b'),
    ('Prompt Engineering', r'\bPrompt\s+Engineering\b'),
    ('RAG', r'\bRAG\b'),
    ('FAISS', r'\bFAISS\b'),
    ('AI-Assisted Development', r'\b(?:AI-Assisted|AI-augmented|GitHub\s+Copilot|Cursor)\b'),
    ('Whisper', r'\b(?:Whisper|VOSK)\b'),
    ('React', r'\bReact(?:\.js)?\b'),
    ('Svelte', r'\bSvelte\b'),
    ('Next.js', r'\bNext\.js\b'),
    ('Flask', r'\bFlask\b'),
    ('Node.js', r'\bNode\.js\b'),
    ('Node-RED', r'\bNode-RED\b'),
    ('Eclipse XFSC', r'\b(?:Eclipse\s+XFSC|ORCE)\b'),
    ('Solidity', r'\bSolidity\b'),
    ('Ethereum', r'\bEthereum\b'),
    ('Smart Contracts', r'\bSmart\s+Contracts?\b'),

    # Security & Additional Technical Domains
    ('Penetration Testing', r'\b(?:Penetration\s+Testing|Ethical\s+Hacking)\b'),
    ('Burp Suite', r'\bBurp\s+Suite\b'),
    ('Network Security', r'\b(?:Network\s+Hacking|Network\s+Security|Kali\s+Linux)\b'),
    ('Photoshop', r'\bPhotoshop\b'),
]

COMPILED_PATTERNS = [(name, re.compile(pat, re.IGNORECASE)) for name, pat in SKILL_PATTERNS]
# Case-sensitive overrides for short/acronym tokens so normal English words never trigger them.
CASE_SENSITIVE_SKILLS = {
    'C': re.compile(r'(?<![A-Za-z0-9_+#/])(?:Embedded\s+C|C/C\+\+|C\s+Programming|C\s+Certification|CodinGame\s+C\b|in\s+C\b|C\s*\(Programming\s+Language\))(?![+#])'),
    'SOLID Principles': re.compile(r'\bSOLID(?:\s+(?:Design\s+)?[Pp]rinciples)?\b'),
    'RAG': re.compile(r'\bRAG\b'),
    'MCP': re.compile(r'\bMCP\b'),
    'IMU': re.compile(r'\b(?:IMU|MPU6050)\b'),
    'OOP': re.compile(r'\b(?:OOP|Object-Oriented\s+Programming|Classes\s+and\s+Objects)\b'),
    'PID Control': re.compile(r'\bPID(?:\s+[Cc]ontrol|\s+approach)?\b'),
    'UML': re.compile(r'\b(?:UML|Unified\s+Modeling\s+Language)\b'),
    'LLM': re.compile(r'\bLLMs?\b'),
    'ROS 2': re.compile(r'\bROS\s*2\b'),
    'SLAM': re.compile(r'\b(?:SLAM|slam_toolbox)\b'),
    'Git': re.compile(r'\bGit\b(?!Hub)'),
}

CANONICAL_SET = {name.lower(): name for name, _ in SKILL_PATTERNS}

ALIASES = {
    'c (programming language)': 'C',
    'c programming': 'C',
    'embedded c': 'C',
    'c++ programming': 'C++',
    'python (programming language)': 'Python',
    '.net framework': '.NET',
    'can bus': 'CAN Bus',
    'can communication': 'CAN Bus',
    'object-oriented programming (oop)': 'OOP',
    'solid design principles': 'SOLID Principles',
    'agile methodologies': 'Agile',
    'unit test': 'Unit Testing',
    'unit tested': 'Unit Testing',
    'multithreaded applications': 'Multithreading',
    'ai-assisted': 'AI-Assisted Development',
    'vibe coding': 'AI-Assisted Development',
    'react.js': 'React',
    'apollo graphql': 'GraphQL',
    'graphql api': 'GraphQL',
    'internet protocol suite (tcp/ip)': 'TCP/IP',
    'unified modeling language (uml)': 'UML',
    'hil testing': 'MIL/HIL Testing',
    'mil testing': 'MIL/HIL Testing',
    'state machine diagram': 'State Machine',
    'imu sensor': 'IMU',
    'keil uvision': 'Keil μVision',
    'stm32cubemx': 'STM32',
    'control system': 'Control Systems',
    'smart contract': 'Smart Contracts',
    'pci-express': 'PCIe',
    'pci-e 16x': 'PCIe',
    'mini pci-e 16x': 'PCIe',
}


FM_RE = re.compile(r'\A---\r?\n(.*?)\r?\n---(?:\r?\n|\Z)', re.DOTALL)


def parse_front_matter(content):
    """Split YAML front matter and body using Jekyll's exact delimiter rules."""
    m = FM_RE.match(content)
    if not m:
        return {}, '', content
    fm_raw = m.group(1)
    body = content[m.end():]
    try:
        data = yaml.safe_load(fm_raw) or {}
        return data, fm_raw, body
    except yaml.YAMLError:
        return {}, '', content


def normalize_canonical(raw_tag):
    """Map an explicit tag to a canonical technical skill, or None if non-technical."""
    if not isinstance(raw_tag, str):
        return None
    low = raw_tag.strip().lower()
    if low in ALIASES:
        return ALIASES[low]
    if low in CANONICAL_SET:
        return CANONICAL_SET[low]
    return None


def detect_technical_skills(front_matter, body):
    """Auto-detect canonical technical skills from front matter, inline includes, and full text."""
    detected = set()

    # 1. Explicit canonical tags from front matter
    fm_tags = front_matter.get('tags', [])
    if isinstance(fm_tags, list):
        for t in fm_tags:
            canon = normalize_canonical(t)
            if canon:
                detected.add(canon)

    # 2. Inline {% include skill.html text="..." %}
    for inline in re.findall(r'{%\s*include\s+skill\.html\s+text="([^"]+)"\s*%}', body):
        canon = normalize_canonical(inline)
        if canon:
            detected.add(canon)

    # 3. Auto-detect from title, excerpt, bullets, and cleaned body prose
    bullets = front_matter.get('bullets', [])
    bullets_text = '\n'.join(str(b) for b in bullets) if isinstance(bullets, list) else ''
    searchable = '\n'.join([
        str(front_matter.get('title', '')),
        str(front_matter.get('excerpt', '')),
        bullets_text,
        body,
    ])
    # Strip URLs so repo slugs or query params do not create false positives
    searchable = re.sub(r'https?://\S+', ' ', searchable)
    # Strip Liquid tags except skill text
    searchable = re.sub(r'{%[^%]+%}', ' ', searchable)

    for name, regex in COMPILED_PATTERNS:
        pattern = CASE_SENSITIVE_SKILLS.get(name, regex)
        if pattern.search(searchable):
            detected.add(name)

    return sorted(detected, key=lambda s: s.lower())


def sync_front_matter_tags(file_path, content, detected_skills):
    """Update only the `tags:` field in YAML front matter, preserving exact --- line breaks."""
    m = FM_RE.match(content)
    if not m:
        return False

    fm_raw = m.group(1)
    body = content[m.end():]
    formatted_tags = '[' + ', '.join(json.dumps(s, ensure_ascii=False) for s in detected_skills) + ']'

    # Match existing tags block safely without consuming the closing delimiter
    bracket_re = re.compile(r'^tags:\s*\[[\s\S]*?\]\s*$', re.MULTILINE)
    multiline_re = re.compile(r'^tags:\s*(?:\n(?:\s*-\s*.*))+', re.MULTILINE)
    single_line_re = re.compile(r'^tags:[^\n]*$', re.MULTILINE)

    if bracket_re.search(fm_raw):
        new_fm = bracket_re.sub(f'tags: {formatted_tags}', fm_raw, count=1)
    elif multiline_re.search(fm_raw):
        new_fm = multiline_re.sub(f'tags: {formatted_tags}', fm_raw, count=1)
    elif single_line_re.search(fm_raw):
        new_fm = single_line_re.sub(f'tags: {formatted_tags}', fm_raw, count=1)
    else:
        new_fm = fm_raw.rstrip('\n') + f'\ntags: {formatted_tags}'

    new_fm = new_fm.strip('\n')
    new_content = f'---\n{new_fm}\n---\n' + body.lstrip('\r')
    if not new_content.endswith('\n'):
        new_content += '\n'

    if new_content != content:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(new_content)
        return True
    return False


def build_post_url(filename, front_matter):
    """Resolve Jekyll post URL matching permalink /:categories/:title/ or explicit permalink."""
    if front_matter.get('permalink'):
        url = str(front_matter['permalink'])
        return url if url.endswith('/') else url + '/'
    slug = os.path.splitext(filename)[0]
    m = re.match(r'^\d{4}-\d{2}-\d{2}-(.+)$', slug)
    title_slug = m.group(1) if m else slug
    return f'/posts/{title_slug}/'


def generate_skills_feed(repo_root, sync_tags=False, check_only=False):
    collections = ['experience', 'projects', 'publications', 'education', 'certifications', 'posts']
    syncable_collections = {'experience', 'projects', 'publications', 'education', 'certifications'}
    all_docs = []
    synced_files = 0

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

            front_matter, _fm_raw, body = parse_front_matter(content)
            if not front_matter:
                continue

            skills = detect_technical_skills(front_matter, body)

            if sync_tags and collection in syncable_collections:
                if sync_front_matter_tags(file_path, content, skills):
                    synced_files += 1

            if not skills:
                continue

            title = str(front_matter.get('title', '')).strip()
            venue = str(front_matter.get('venue', '') or front_matter.get('issued_by', '') or front_matter.get('platform', '')).strip()
            raw_date = front_matter.get('date', '')
            date_str = str(raw_date) if raw_date else ''
            if collection == 'posts':
                url = build_post_url(filename, front_matter)
            else:
                url = front_matter.get('url', '') or f"/{collection}/{os.path.splitext(filename)[0]}/"

            all_docs.append({
                'title': title,
                'venue': venue,
                'collection': COLLECTION_LABELS[collection],
                'date': date_str,
                'url': url,
                'tags': skills,
            })

    all_docs.sort(key=lambda x: (x.get('date', ''), x.get('title', '')), reverse=True)
    rendered = json.dumps(all_docs, indent=2, ensure_ascii=False) + '\n'
    skills_feed_path = os.path.join(repo_root, 'assets', 'skills-feed.json')

    if check_only:
        existing = ''
        if os.path.exists(skills_feed_path):
            with open(skills_feed_path, 'r', encoding='utf-8') as f:
                existing = f.read()
        if existing != rendered:
            print('ERROR: assets/skills-feed.json is out of date. Run: python3 scripts/generate_skills_feed.py', file=sys.stderr)
            return 1
        print(f'OK: assets/skills-feed.json is up to date ({len(all_docs)} documents).')
        return 0

    with open(skills_feed_path, 'w', encoding='utf-8') as f:
        f.write(rendered)

    unique_tags = {t for doc in all_docs for t in doc['tags']}
    print(f'Generated {skills_feed_path}: {len(all_docs)} documents, {len(unique_tags)} canonical technical skills'
          + (f' (synced tags in {synced_files} files)' if sync_tags else ''))
    return 0


def main():
    parser = argparse.ArgumentParser(description='Auto-detect technical skills and generate assets/skills-feed.json')
    parser.add_argument('--sync-tags', action='store_true', help='Write auto-detected canonical technical skills back into portfolio front matter tags')
    parser.add_argument('--check', action='store_true', help='Verify assets/skills-feed.json is up to date without modifying files')
    args = parser.parse_args()
    repo_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    raise SystemExit(generate_skills_feed(repo_root, sync_tags=args.sync_tags, check_only=args.check))


if __name__ == '__main__':
    main()
