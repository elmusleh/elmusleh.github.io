---
title: "Steps Detection and Position Estimate from Data Collected Using Smartphone Sensors"
collection: publications
category: conferences
excerpt: "Uses smartphone IMU sensors with MATLAB signal filtering and sensor fusion to detect walking, ascending stairs, and descending stairs and estimate user position."
date: 2020-02-01
venue: "Department of Information Technology, Uppsala University"
paperurl: "https://www.academia.edu/44489313/Steps_detection_and_position_estimate_from_data_collected_using_smartphone_sensors"
citation: "El Musleh, M. (2020). Steps Detection and Position Estimate from Data Collected Using Smartphone Sensors. Uppsala University."
authors: ["Mohammad El Musleh"]
tags: ["Embedded Systems", "IMU", "MATLAB", "Sensor Fusion", "Signal Processing"]
---

This research paper investigates automatic activity detection and position estimation using smartphone-integrated {% include skill.html text="IMU" %} sensors for health monitoring. Three activities were analysed: walking, ascending stairs, and descending stairs.

## Method & Key Outcomes

- Analysed raw smartphone {% include skill.html text="IMU" %} telemetry in {% include skill.html text="MATLAB" %} using root mean square (RMS) thresholding, step-length boundaries, and double integration for position estimation.
- Applied {% include skill.html text="Signal Processing" %} and {% include skill.html text="Sensor Fusion" %} techniques to reduce sensor bias and refine step and stair-climbing detection.

- **Source Code:** [github.com/elmusleh/phoneIMU](https://github.com/elmusleh/phoneIMU)
