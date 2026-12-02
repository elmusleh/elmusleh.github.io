#!/usr/bin/env node
/**
 * Unit tests for skills-page.js URL decoding and matching against assets/skills-feed.json.
 * Ensures Liquid cgi_escape-encoded multi-word tags (e.g. Vector+CANalyzer) and special
 * characters (C++, C#, CI/CD) decode and match accurately without false single-letter matches.
 */

import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const repoRoot = path.resolve(__dirname, '..');

const feed = JSON.parse(fs.readFileSync(path.join(repoRoot, 'assets', 'skills-feed.json'), 'utf8'));
const skillsPageSrc = fs.readFileSync(path.join(repoRoot, 'assets', 'js', 'skills-page.js'), 'utf8');

// Sanity-check that skills-page.js still decodes '+' as space before decodeURIComponent
assert.match(
  skillsPageSrc,
  /decodeURIComponent\(raw\.replace\(\/\\\+\/g,\s*' '\)\)/,
  'skills-page.js must convert + to space before decodeURIComponent'
);

const keys = Array.from(new Set(feed.flatMap((doc) => doc.tags || [])));

function parseUrlTag(search) {
  if (!search || search.length <= 1) return null;
  const params = search.substring(1).split('&');
  for (const part of params) {
    const pair = part.split('=');
    if (pair[0] !== 'tag' || pair.length < 2) continue;
    const raw = pair.slice(1).join('=');
    return decodeURIComponent(raw.replace(/\+/g, ' ')).trim();
  }
  return null;
}

function normalizeProgrammingLanguage(language) {
  if (!language || typeof language !== 'string') return '';
  return language
    .toLowerCase()
    .replace(/\(programming language\)/g, '')
    .replace(/\(language\)/g, '')
    .replace(/\bprogramming\b/g, '')
    .replace(/\s+/g, '')
    .trim();
}

function findMatchingSkill(allKeys, activeTag) {
  const exact = allKeys.find((k) => k === activeTag);
  if (exact) return exact;

  const lowerTag = activeTag.toLowerCase();
  const ci = allKeys.find((k) => k.toLowerCase() === lowerTag);
  if (ci) return ci;

  const norm = normalizeProgrammingLanguage(activeTag);
  const normMatch = allKeys.find((k) => normalizeProgrammingLanguage(k) === norm);
  if (normMatch) return normMatch;

  if (lowerTag.length >= 3) {
    const partial = allKeys.find((k) => {
      const lowerKey = k.toLowerCase();
      return lowerKey.length >= 3 && (lowerKey.includes(lowerTag) || lowerTag.includes(lowerKey));
    });
    if (partial) return partial;
  }
  return null;
}

const decodeCases = [
  ['?tag=Vector+CANalyzer', 'Vector CANalyzer'],
  ['?tag=CAN+Bus', 'CAN Bus'],
  ['?tag=ROS+2', 'ROS 2'],
  ['?tag=C%2B%2B', 'C++'],
  ['?tag=C%23', 'C#'],
  ['?tag=C', 'C'],
  ['?tag=.NET', '.NET'],
  ['?tag=CI%2FCD', 'CI/CD'],
  ['?tag=MIL%2FHIL+Testing', 'MIL/HIL Testing'],
  ['?tag=Embedded+Systems', 'Embedded Systems'],
  ['?tag=AI-Assisted+Development', 'AI-Assisted Development'],
  ['?tag=SOLID+Principles', 'SOLID Principles'],
];

for (const [query, expected] of decodeCases) {
  const decoded = parseUrlTag(query);
  assert.equal(decoded, expected, `Expected ${query} to decode to ${expected}, got ${decoded}`);
  const matched = findMatchingSkill(keys, decoded);
  assert.equal(matched, expected, `Expected ${decoded} to match ${expected} in skills-feed.json, got ${matched}`);
}

// Ensure C++ / C# never collapse into C, and unknown terms with 'c' never match 'C'
assert.equal(findMatchingSkill(keys, 'NonExistentTopic'), null, 'Unknown topic containing "c" must not match "C"');
assert.notEqual(findMatchingSkill(keys, 'C++'), 'C');
assert.notEqual(findMatchingSkill(keys, 'C#'), 'C');

// Verify Vector CANalyzer resolves to real experience pages
const canalyzerDocs = feed.filter((d) => d.tags.includes('Vector CANalyzer'));
assert.ok(canalyzerDocs.length >= 2, 'Expected Vector CANalyzer on both Bosch and ALTEN pages');

console.log(`OK: ${decodeCases.length} skill URL decode/match cases + anti-collision checks passed.`);
