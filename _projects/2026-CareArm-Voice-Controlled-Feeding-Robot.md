---
title: "CareArm: Voice-Controlled Assistive Feeding Robot"
excerpt: "A 7+1 DOF robot arm (ST3215 servos) that brings food to a user's mouth on English or German voice command. Safety-first: MediaPipe mouth-open gate, gripper-camera grasp verification, hardware safety bridge, and LLM guardrails. Built at the 2nd Berlin Robotics & AI Hackathon (Nov 2026)."
collection: projects
date: 2026-11-22
authors: ["Mohammad El Musleh"]
tags: [Robotics, Assistive Technology, Python, MediaPipe, OpenCV, AprilTag, LLM, MCP, Claude, Safety-Critical Systems, Hackathon, Computer Vision]
---

<div class="notice--info" markdown="1">
**🤖 AI Disclosure:** This project write-up was drafted with AI assistance and reviewed by me for accuracy.
</div>

## Overview

**CareArm** is a voice-controlled assistive feeding robot built by a team of three (Jan Schulz, Jafer Sharfeddin, Mohammad El-Musleh) at the **2nd Berlin Robotics & AI Hackathon** (HackLab × BRISA, 21–22 Nov 2026; participation, no placement).

A user requests food by voice in English or German. Claude selects actions through a 15-tool MCP server, and a 7+1 DOF ElRobot arm brings food to 5–10 cm from the face—handing it over only when a dedicated face camera confirms an open mouth.

## My Contributions

- **Hardware Safety Bridge**: Built the deterministic layer between software commands and the 8 ST3215 servos—startup preflight checks, hard joint limits, overload guard, and torque-off with read-back verification.
- **Mouth-Open Safety Gate**: Implemented MediaPipe face-landmark mouth-open detection with per-user calibration, stopping the arm whenever the face is lost.
- **Gripper-Camera Grasp Verification**: Verified that food is held between the jaws by combining colour contrast in the jaw region with servo-load feedback.
- **LLM Guardrails & Observability**: Added off-topic and prompt-injection filtering plus a live trace of every agent decision.
- **System Integration & Documentation**: Built the voice/vision web console, architecture diagrams, and pitch materials; verified with 170 offline `pytest` tests passing at event end.

## Tech Stack

- **Hardware**: NormaCore ElRobot 7+1 DOF arm (ST3215 serial servos) + 3 live USB cameras (table, gripper, face)
- **AI & Tooling**: Claude via custom 15-tool MCP server, OpenAI speech-to-text (EN/DE)
- **Computer Vision**: MediaPipe Face Landmarker, MediaPipe Object Detection (EfficientDet-Lite0), OpenCV, AprilTag calibration
- **Testing**: `pytest` (170 offline tests passing)

## Honest Scope

- During the live demo, the arm replayed **recorded waypoint sequences** taught by guiding a leader arm by hand, while the 3-camera vision pipeline ran live on the robot.
- AprilTag/inverse-kinematics trajectories and learned grasp policies were planned next steps, not demonstrated.
- Bench timing figures were not independently validated.

## Links

- **Live Demo Video:** [youtu.be/h6ilZ18guAE](https://youtu.be/h6ilZ18guAE)
- **Pitch Presentation:** [CareArm_Presentation.pdf](https://github.com/elmusleh/carearm-feeding-robot/blob/main/docs/pitch/CareArm_Presentation.pdf)
- **System Architecture Diagram:** [carearm_overview.pdf](https://github.com/elmusleh/carearm-feeding-robot/blob/main/docs/diagrams/carearm_overview.pdf)
- **Source Code:** [github.com/elmusleh/carearm-feeding-robot](https://github.com/elmusleh/carearm-feeding-robot)
