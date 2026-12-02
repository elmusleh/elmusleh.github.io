---
title: "Transformation of UML State Machine Diagram into Graph Database to Generate Test Cases"
collection: publications
category: manuscripts
excerpt: "Master's thesis with Uppsala University & NEVS AB introducing a Neo4j, Python, and GraphQL toolchain to transform UML state machines into graph models for automated automotive test-case generation."
date: 2020-11-11
venue: "Uppsala University & NEVS AB (DiVA)"
paperurl: "https://www.diva-portal.org/smash/get/diva2:1503406/FULLTEXT01.pdf"
citation: "El Musleh, M. (2020). Transformation of UML State Machine Diagram into Graph Database to Generate Test Cases (Master's Thesis, Uppsala University & NEVS AB)."
bibtexurl: "/files/publications/2020/bibtex-ElMusleh2020UML.bib"
authors: ["Mohammad El Musleh"]
tags: ["GraphQL", "Neo4j", "Python", "React", "Requirements Traceability", "State Machine", "UML", "Unit Testing"]
---

Manual software test design is costly, time-consuming, and heavily dependent on individual test engineers. This Master's thesis—completed at Uppsala University in collaboration with **NEVS AB**—introduces a structured approach to transform {% include skill.html text="UML" %} behavioral {% include skill.html text="State Machine" %} diagrams into a {% include skill.html text="Neo4j" %} graph database and automatically generate test cases from requirement specifications.

## Architecture & Validation

- Mapped state-machine transitions, guards, and states onto graph nodes and edges with explicit transformation rules.
- Implemented a proof-of-concept toolchain using {% include skill.html text="Neo4j" %}, {% include skill.html text="GraphQL" %}, {% include skill.html text="Python" %}, and {% include skill.html text="React" %}.
- Validated the framework and methodology on demonstration models; the published thesis has since been cited by other researchers.

- **Source Code:** [github.com/elmusleh/uml-req2test](https://github.com/elmusleh/uml-req2test)
