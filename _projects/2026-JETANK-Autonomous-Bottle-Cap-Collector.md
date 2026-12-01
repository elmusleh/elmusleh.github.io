---
title: "ITQ: Autonomous Bottle Cap Collector (JETANK)"
excerpt: "1st place, AI & Robotics Hackathon Berlin (Jun 2026). Tracked mobile robot (NVIDIA Jetson Nano) with a 4-DOF arm for a bottle-cap collection task, live onboard camera detection, and FSM/PID + arm control in MuJoCo simulation."
collection: projects
date: 2026-06-15
authors: ["Mohammad El Musleh"]
tags: [Robotics, Hackathon, NVIDIA Jetson, Computer Vision, MuJoCo, FSM, PID Control, Robot Arm, Autonomous Navigation, Python, Jupyter]
---

<div class="notice--info" markdown="1">
**🤖 AI Disclosure:** This project write-up was drafted with AI assistance and reviewed by me for accuracy.
</div>

## Overview

**JETANK** was built during the **AI & Robotics Hackathon Berlin** (HackLab, Jun 2026), winning **1st Place in the Smart Robotics Track**. Over a 1.5-day sprint, I led our team on a tracked mobile robot equipped with a 4-DOF robotic arm running on an NVIDIA Jetson Nano.

## My Role

As team lead, I drove the core perception, navigation, and arm-control development while coordinating integration and testing with my teammates.

## Technical Details

- **Platform**: Tracked mobile robot (JETANK chassis) with a 4-DOF robotic arm
- **Compute**: Pre-configured NVIDIA Jetson Nano programmed over Wi-Fi in Jupyter notebooks
- **Onboard Vision**: Live camera-based bottle-cap detection running directly on the Jetson Nano
- **Navigation & Recovery**: Finite State Machine (FSM) with PID approach control and proactive collision recovery
- **Simulation**: 4-DOF arm control developed and tested in MuJoCo simulation

## Honest Scope

- Built as a rapid 1.5-day hackathon prototype rather than a finished production system.
- Onboard camera detection ran live on the robot; the MuJoCo 4-DOF arm control remained in simulation and was not validated end-to-end on physical hardware.
- The Jetson Nano operating system was pre-configured by the hackathon organizers.

## Outcome

- **1st Place**, Smart Robotics Track — AI & Robotics Hackathon Berlin (Jun 2026).
- Demonstrated live perception and embedded robotics integration under tight hackathon constraints.

- **Repository:** [github.com/elmusleh/ITQ_HackLab_Team_2](https://github.com/elmusleh/ITQ_HackLab_Team_2)
