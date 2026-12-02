---
title: "Autonomous Elevator-Riding Robot (ROS 2)"
excerpt: "A TurtleBot3 Burger that autonomously calls, boards, rides, and exits an elevator in Gazebo Harmonic simulation. Built for DIT Case Study ROS Robot Programming (MRO-11) using ROS 2 Jazzy, Nav2, AMCL, and slam_toolbox with 73 automated CI checks."
collection: projects
date: 2026-11-15
authors: ["Mohammad El Musleh"]
tags: ["AI-Assisted Development", "Autonomous Navigation", "C++", "CI/CD", "Docker", "Gazebo", "GitHub Actions", "LiDAR", "Nav2", "Python", "ROS 2", "SLAM", "State Machine"]
---

<div class="notice--info" markdown="1">
**🤖 AI Disclosure:** This project write-up was drafted with AI assistance and reviewed by me for accuracy.
</div>

## Overview

Built for the **Case Study ROS Robot Programming** course (MRO-11) at Deggendorf Institute of Technology (Winter 2026) in a team of three. A simulated TurtleBot3 Burger navigates a multi-floor building, calls an elevator, boards under door and occupancy guards, rides to the target floor, and exits autonomously.

![Gazebo Harmonic two-floor building and lift cabin simulation](/images/projects/simulation-upper-floor.png)

## Mission Architecture

![Simplified ROS 2 elevator mission state machine with global failure rule](/images/projects/simple-mission-state-machine.png)

## My Role & Honest Scope

I directed and reviewed AI coding agents that generated the Gazebo world, SLAM map, localization configuration, and ROS 2 package code while learning ROS 2, and I led simulation testing, tuning, and verification. The codebase, map, and localization were AI-assisted work that I directed and reviewed rather than hand-written from scratch, and all validation ran in simulation (including a higher-fidelity physics contact mode).

## Technical Details

- **Robot & Simulator**: TurtleBot3 Burger (differential drive, simulated LiDAR) in Gazebo Harmonic
- **ROS 2 Stack**: ROS 2 Jazzy, Nav2 (BT Navigator, DWB controller, NavFn planner), AMCL localization with `slam_toolbox` map
- **Building & Multi-Robot Config**: YAML-defined floors, doors, and call buttons; optional two-robot mode with an exclusive cabin queue
- **Verification**: 73 automated checks across 4 GitHub Actions CI matrix variants (ROS 2 Humble/Jazzy × Gazebo Classic/Harmonic)

- **Repository:** Private academic repository (`autonomous-elevator-riding-robot`)
