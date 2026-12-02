#!/usr/bin/env python3
"""
Check parity between elmusleh.github.io and career-hub (CANDIDATE_PROFILE.md & cv/src/body.tex).

Verifies that contact identity, education, core professional experience, CV projects,
publications, hackathon awards, and languages stay synchronized between the website
(single source of truth) and career-hub.

Usage:
  python3 scripts/check_profile_parity.py
  python3 scripts/check_profile_parity.py --career-hub ~/dev/career/career-hub
"""

import argparse
import glob
import os
import re
import sys
import yaml


def parse_md(path):
    with open(path, 'r', encoding='utf-8') as f:
        txt = f.read()
    if txt.startswith('---'):
        parts = txt.split('---', 2)
        if len(parts) >= 3:
            return yaml.safe_load(parts[1]) or {}, parts[2]
    return {}, txt


def load_collection(repo_root, name):
    items = []
    for path in sorted(glob.glob(os.path.join(repo_root, f'_{name}', '*.md'))):
        fm, body = parse_md(path)
        items.append({'path': path, 'fm': fm, 'body': body})
    return items


def check_parity(site_root, hub_root):
    profile_path = os.path.join(hub_root, 'CANDIDATE_PROFILE.md')
    cv_path = os.path.join(hub_root, 'cv', 'src', 'body.tex')

    if not os.path.isfile(profile_path) or not os.path.isfile(cv_path):
        print(f'ERROR: career-hub files not found under {hub_root}', file=sys.stderr)
        return 2

    profile_txt = open(profile_path, 'r', encoding='utf-8').read()
    cv_txt = open(cv_path, 'r', encoding='utf-8').read()
    cfg = yaml.safe_load(open(os.path.join(site_root, '_config.yml'), 'r', encoding='utf-8'))
    about_txt = open(os.path.join(site_root, '_pages', 'about.md'), 'r', encoding='utf-8').read()

    education = load_collection(site_root, 'education')
    experience = load_collection(site_root, 'experience')
    projects = load_collection(site_root, 'projects')
    publications = load_collection(site_root, 'publications')
    languages = load_collection(site_root, 'languages')
    certifications = load_collection(site_root, 'certifications')

    issues = []
    passed = []

    def expect(condition, ok_msg, err_msg):
        if condition:
            passed.append(ok_msg)
        else:
            issues.append(err_msg)

    # 1. Contact identity parity
    email = cfg['author'].get('email', '').strip()
    linkedin = cfg['author'].get('linkedin', '').strip()
    github = cfg['author'].get('github', '').strip()
    expect(email in profile_txt and email in cv_txt,
           f'Contact email matches ({email})',
           f'Email mismatch: site has {email!r}, missing in profile/CV')
    expect(f'linkedin.com/in/{linkedin}' in profile_txt and f'linkedin.com/in/{linkedin}' in cv_txt,
           f'LinkedIn handle matches ({linkedin})',
           f'LinkedIn mismatch: site has {linkedin!r}')
    expect(f'github.com/{github}' in profile_txt and f'github.com/{github}' in cv_txt,
           f'GitHub handle matches ({github})',
           f'GitHub mismatch: site has {github!r}')

    # 2. Education parity (all 3 degrees)
    edu_blob = ' '.join(f"{e['fm'].get('title','')} {e['fm'].get('venue','')} {e['fm'].get('excerpt','')}" for e in education).lower()
    for label, needle in [
        ('DIT M.Eng. Intelligent Robotics', 'deggendorf institute of technology'),
        ('Uppsala M.Sc. Embedded Systems', 'uppsala university'),
        ('Near East B.Sc. Computer Engineering', 'near east university'),
    ]:
        expect(needle in edu_blob and needle in cv_txt.lower(),
               f'Education present in both: {label}',
               f'Education drift for {label}')

    # 3. Core professional experience parity (4 CV roles)
    exp_blob = ' '.join(f"{e['fm'].get('title','')} {e['fm'].get('venue','')} {e['fm'].get('excerpt','')}" for e in experience).lower()
    for label, needle in [
        ('Freelance / Mawqiei (Nov 2024 – Present)', 'mawqiei'),
        ('ALTEN GmbH (Feb 2022 – Oct 2024)', 'alten gmbh'),
        ('Bosch Thermoteknik AB (Mar 2021 – Jan 2022)', 'bosch thermoteknik'),
        ('NEVS AB (Feb 2020 – Dec 2020)', 'nevs ab'),
    ]:
        expect(needle in exp_blob and needle in cv_txt.lower(),
               f'Experience present in both: {label}',
               f'Experience drift for {label}')

    # 4. Core CV projects parity (all 7 projects across CV tracks)
    proj_blob = ' '.join(f"{p['fm'].get('title','')} {p['fm'].get('excerpt','')} {p['body']}" for p in projects).lower()
    for label, site_needle, cv_needle in [
        ('CareArm Assistive Feeding Robot', 'carearm', 'carearm'),
        ('Autonomous Elevator-Riding Robot (ROS 2)', 'autonomous elevator-riding robot', 'autonomous elevator-riding robot'),
        ('TurtleBot3 AutoRace (ROS 2)', 'turtlebot3 autorace', 'turtlebot3 autorace'),
        ('Independent YouTube Playlist Manager (IYPM)', 'independent youtube playlist manager', 'independent youtube playlist manager'),
        ('VEGA Urban Forestry Ecosystem', 'vega', 'vega'),
        ('ITQ / JETANK Bottle Cap Collector', 'jetank', 'jetank'),
        ('STM32 Elevator Control System', 'elevator control system using stm32', 'elevator control system using stm32'),
    ]:
        expect(site_needle in proj_blob and cv_needle in cv_txt.lower(),
               f'Project present in both: {label}',
               f'Project drift for {label}')

    # 5. Publications & dates parity
    pub_dates = {str(p['fm'].get('title', '')).lower(): str(p['fm'].get('date', '')) for p in publications}
    uml_ok = any('uml state machine' in t and d.startswith('2020-11') for t, d in pub_dates.items())
    imu_ok = any('smartphone sensors' in t and d.startswith('2020-02') for t, d in pub_dates.items())
    expect(uml_ok and 'nov. 2020' in cv_txt.lower(),
           'Publication date matches: NEVS M.Sc. thesis (Nov 2020)',
           f'NEVS thesis date drift on site: {pub_dates}')
    expect(imu_ok and 'feb. 2020' in cv_txt.lower(),
           'Publication date matches: Smartphone IMU paper (Feb 2020)',
           f'Smartphone IMU paper date drift on site: {pub_dates}')

    # 6. Awards parity (4 hackathon awards on homepage AND _certifications/)
    cert_awards_blob = ' '.join(
        f"{c['fm'].get('title','')} {c['fm'].get('issued_by','')}"
        for c in certifications if c['fm'].get('type') == 'award'
    ).lower()
    for label, needle in [
        ('IAA Transportation Hackathon (Sep 2026)', 'iaa transportation'),
        ('AI & Robotics Hackathon Berlin (Jun 2026)', 'ai & robotics hackathon'),
        ('Black Forest Hackathon (May 2026)', 'black forest hackathon'),
        ('Carlsberg Hackathon (Nov 2020)', 'carlsberg hackathon'),
    ]:
        in_home = needle in about_txt.lower()
        in_certs = needle in cert_awards_blob
        in_cv = re.search(re.escape(needle.replace('&', '\\&')), cv_txt, re.IGNORECASE) or needle in cv_txt.lower()
        expect(in_home and in_certs and bool(in_cv),
               f'Award synced across CV, homepage & /certifications/: {label}',
               f'Award drift for {label} (home={in_home}, certs={in_certs}, cv={bool(in_cv)})')

    # 7. Languages parity
    lang_names = {str(l['fm'].get('title', '')).lower() for l in languages}
    for lang in ['arabic', 'english', 'german']:
        expect(lang in lang_names and lang in cv_txt.lower(),
               f'Language present in both: {lang.title()}',
               f'Language missing: {lang.title()}')

    print(f'Profile parity check: {len(passed)} passed, {len(issues)} drift issue(s)')
    for msg in passed:
        print(f'  [OK]    {msg}')
    for msg in issues:
        print(f'  [DRIFT] {msg}', file=sys.stderr)

    return 0 if not issues else 1


def main():
    parser = argparse.ArgumentParser(description='Check parity between elmusleh.github.io and career-hub')
    parser.add_argument('--career-hub', default=os.path.expanduser('~/dev/career/career-hub'),
                        help='Path to career-hub repository (default: ~/dev/career/career-hub)')
    args = parser.parse_args()
    site_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    raise SystemExit(check_parity(site_root, os.path.expanduser(args.career_hub)))


if __name__ == '__main__':
    main()
