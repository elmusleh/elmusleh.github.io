---
title: "TurtleBot3 AutoRace (ROS 2)"
excerpt: "Autonomous driving simulation for DIT Advanced Methods in Robotics (MRO-07, Task 1). Traffic-light start gate, bird's-eye lane tracking, SIFT+RANSAC traffic-sign recognition (7 signs), and LiDAR slalom in ROS 2 Humble, Gazebo Classic, and Docker."
collection: projects
date: 2026-11-10
authors: ["Mohammad El Musleh"]
tags: ["AI-Assisted Development", "Autonomous Navigation", "C++", "CI/CD", "Computer Vision", "Docker", "Gazebo", "GitHub Actions", "LiDAR", "Python", "ROS 2"]
---

<div class="notice--info" markdown="1">
**🤖 AI Disclosure:** This project write-up was drafted with AI assistance and reviewed by me for accuracy.
</div>

## Overview

Built for **Task 1 of Advanced Methods in Robotics** (MRO-07) at Deggendorf Institute of Technology (Winter 2026). A simulated TurtleBot3 Burger autonomously navigates a race track featuring a traffic-light start gate, curved lane markings, seven traffic-sign classes, and a LiDAR obstacle slalom.

## My Role & Honest Scope

I directed and reviewed AI coding agents that generated the perception and ROS 2 package code while learning ROS 2, and I led simulation testing, tuning, and verification. All work ran in simulation and was AI-assisted rather than hand-coded from scratch.

## Technical Details

- **Platform**: TurtleBot3 Burger in Gazebo Classic (ROS 2 Humble) inside a reproducible Docker environment
- **Perception & Control**:
  - Camera-based traffic-light start gate detection
  - Bird's-eye homography lane tracking with polynomial fit
  - Classical SIFT + RANSAC traffic-sign recognition (7 sign classes)
  - Simulated LiDAR-based reactive slalom navigation
- **Automation**: Automated checks via GitHub Actions CI

- **Repository:** [github.com/elmusleh/turtlebot3_autorace](https://github.com/elmusleh/turtlebot3_autorace)
