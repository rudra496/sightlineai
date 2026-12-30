# 👁️ SightlineAI

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.22118700.svg)](https://doi.org/10.5281/zenodo.22118700)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](./LICENSE)
[![Python 3.11+](https://img.shields.io/badge/Python-3.11+-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-Modern_API-009688.svg)](https://fastapi.tiangolo.com/)
[![AI Models](https://img.shields.io/badge/AI-Gemini%20%7C%20Qwen-purple.svg)](#ai-architecture)

<div align="center">

**AI-Powered Accessibility Guidance Platform for the Visually Impaired**

Empowering independent navigation through multimodal artificial intelligence.

[🌐 Live Demo](https://rudrasarker.is-a.dev/sightlineai/) •
[📖 Documentation](./docs/) •
[🐛 Report Issue](https://github.com/rudra496/sightlineai/issues) •
[🤝 Collaborate / Sponsor](https://rudrasarker.is-a.dev/site/contact.html#collaborate)

</div>

---

## 🌟 Overview

SightlineAI is an open-source accessibility platform designed to help blind and visually impaired individuals better understand, navigate, and interact with their surroundings.

By combining computer vision, OCR, conversational AI, and navigation intelligence, SightlineAI transforms ordinary devices into intelligent accessibility companions capable of delivering real-time environmental awareness and guidance.

---

## 🚀 Key Features

- 👁️ Real-time scene understanding
- 📄 OCR and document reading assistance
- ⚠️ Obstacle and hazard awareness
- 🗺️ Context-aware navigation support
- 💬 Conversational AI assistance
- 🌐 Multi-language accessibility support
- 🔄 Offline fallback capabilities
- ⚡ Real-time WebSocket communication

---

## AI Architecture

### Research Value (End-Cloud Collaboration)

SightlineAI demonstrates an end-cloud collaborative multi-terminal architecture that decouples lightweight sensory ingestion at the edge from multimodal reasoning in the cloud.

| Provider | Capability |
| :--- | :--- |
| **Google Gemini** | Multimodal reasoning, scene understanding, accessibility guidance |
| **Qwen** | Vision analysis, conversational intelligence, contextual assistance |

This provider-agnostic design improves flexibility, reliability, and graceful fallback when external APIs are unavailable.

---

## 🏗️ System Workflow

```text
Camera / Voice Input
          ↓
Visual & Context Processing
          ↓
Gemini / Qwen AI Analysis
          ↓
Risk & Accessibility Assessment
          ↓
Voice and Text Guidance
```

---

## 🌍 Impact

According to the World Health Organization, approximately **2.2 billion people globally** live with near or distance vision impairment. SightlineAI explores affordable, open-source assistive technology aligned with the UN SDGs:

- 💚 **SDG 3** – Good Health & Well-Being
- ❤️ **SDG 10** – Reduced Inequalities
- 💛 **SDG 11** – Sustainable Cities & Communities

---

## 🛠️ Technology Stack

| Category | Technologies |
| :--- | :--- |
| **Backend** | Python, FastAPI |
| **Frontend** | HTML, CSS, JavaScript |
| **AI Models** | Google Gemini, Qwen |
| **Vision** | OCR, Computer Vision |
| **Infrastructure** | Docker, Redis (optional) |
| **Database** | SQLite, PostgreSQL (optional) |
| **Navigation** | OpenStreetMap |

---

## ⚙️ Quick Start

```bash
git clone https://github.com/rudra496/sightlineai.git
cd sightlineai
cp .env.example .env
pip install -r requirements.txt
python -m app.main
```

---

## 🤝 Contributing

Contributions are welcome in accessibility improvements, AI model adapters, documentation, localization, bug fixes, and UI/UX improvements. See [`docs/`](./docs/) for architecture and security documentation.

---

## 📄 License

Released under the [MIT License](./LICENSE).

---

## 👨‍💻 Maintainer

**Rudra Sarker** — Industrial & Production Engineering, Shahjalal University of Science and Technology (SUST)

- 🌐 Portfolio: [rudrasarker.is-a.dev/site](https://rudrasarker.is-a.dev/site/)
- 🐙 GitHub: [github.com/rudra496](https://github.com/rudra496)
- 💼 LinkedIn: [linkedin.com/in/rudrasarker](https://www.linkedin.com/in/rudrasarker)
- 🤝 Collaborations & Reviews: [Contact / Media Kit](https://rudrasarker.is-a.dev/site/contact.html#collaborate)
- 📧 Email: [rudrasarker130@gmail.com](mailto:rudrasarker130@gmail.com)

---

Built for accessibility. Built for independence. Built for impact.
