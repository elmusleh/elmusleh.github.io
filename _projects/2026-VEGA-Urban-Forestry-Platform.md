---
title: "VEGA: Urban Forestry Sensor Platform"
excerpt: "Built at VEGA-HackXplore Hackathon (Karlsruhe, Jun 2026). Battery-aware ESP32 soil-moisture sensor nodes with MOSFET power gating, a Python Flask REST API with Open-Meteo weather integration, SQLite storage, and a React monitoring dashboard."
collection: projects
date: 2026-06-21
authors: ["Mohammad El Musleh"]
tags: [Embedded Systems, ESP32, IoT, C++, Python, Flask, React, SQLite, Sensors, Hackathon]
---

<div class="notice--info" markdown="1">
**🤖 AI Disclosure:** This project write-up was drafted with AI assistance and reviewed by me for accuracy.
</div>

## Overview

Built during the **VEGA-HackXplore Hackathon** in Karlsruhe (Jun 2026), this smart-city urban forestry platform monitors municipal tree health and prioritizes irrigation by combining field soil-moisture telemetry with local weather forecasts.

## Architecture

- **Edge Hardware & Firmware (ESP32, C++)**: Capacitive soil-moisture sensor nodes using MOSFET GPIO power-gating to cut sensor power between readings, paired with ESP32 deep sleep and Wi-Fi HTTP telemetry to conserve battery life.
- **Backend API (Python / Flask / SQLite)**: REST API ingesting node telemetry, storing sensor history in SQLite, and enriching irrigation priorities with Open-Meteo weather data.
- **Web Dashboard (React 19 + Vite)**: Live operator view highlighting which city trees require watering first.

## Links

- **Repository:** [github.com/elmusleh/VEGA-HackXplore-Hackathon-2026](https://github.com/elmusleh/VEGA-HackXplore-Hackathon-2026)
