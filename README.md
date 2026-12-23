# Pranav Garg

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/supremeinferno/supremeinferno/7daaf7e3c9aa73ac46d95f57052599d17852809b/assets/portrait-dark.svg">
  <img src="https://raw.githubusercontent.com/supremeinferno/supremeinferno/7daaf7e3c9aa73ac46d95f57052599d17852809b/assets/portrait-light.svg" align="right" width="36%" alt="ASCII portrait of Pranav Garg">
</picture>

Third-year CS undergrad at Thapar Institute, Patiala. I build AI tools and systems in Go, from an orbit model written from scratch to a meeting assistant that answers only from what was said.

Right now I'm trying to make agents actually useful.

<!-- closest:start -->
**Overhead today:** 2023-091F and STARLINK-34026 are predicted to pass 46 m apart (give or take a kilometre) at 14.3 km/s, 23 Dec 00:03 UTC. My [satellite tracker](https://supremeinferno.github.io/orbitscreen/) picks this daily from 21,000+ objects.
<!-- closest:end -->

[LinkedIn](https://www.linkedin.com/in/pranavgarg317)

### Work

**[earthlapse](https://github.com/supremeinferno/earthlapse)** turns free Sentinel-2 satellite images into a timelapse of any place on Earth: one cloud-free picture per year since 2017, from one command. AI agents can use it through its MCP server, and it measures the open water in an area each year. Python.

**[orbitscreen](https://github.com/supremeinferno/orbitscreen)** finds satellites about to pass close to each other. The SGP4 orbit model is written from scratch in Go, and it checks 32,000+ objects over 7 days in 5 minutes on a laptop. Given the same orbit data, it finds every close approach that CelesTrak's reference service does. [Live](https://supremeinferno.github.io/orbitscreen/)

**[ASL translator](https://github.com/Sachin0P/WLASL-translator)** reads American Sign Language from a webcam and writes each sign as a word. The 100-word model gets 85% right on 3,557 test clips, nearly all from people it never saw in training. On the website, video stays in the browser and only body keypoints reach the server. PyTorch, MediaPipe and Go, built with [Sachin](https://github.com/Sachin0P).

**[satnogs-pipeline](https://github.com/supremeinferno/satnogs-pipeline)** watches the batteries of five small satellites through radio data shared by volunteers. It works out when each one is in sunlight, so it can warn about a battery that drains when it should be charging. Go, RabbitMQ and PostgreSQL, on Docker Compose or Kubernetes. [Live](https://supremeinferno.github.io/satnogs-pipeline/)

**[Morrow](https://github.com/supremeinferno/Morrow)** turns a meeting recording into a summary, decisions and action items, then lets you ask it questions. Whisper transcribes, and a RAG chatbot answers only from the transcript. [Live](https://trymorrow.vercel.app)

**[Drishti AI](https://github.com/supremeinferno/Drishti-AI)** tells a blind or low-vision person what is around them, how far away and in which direction. YOLOv8 and ByteTrack follow each object, and danger is always spoken first. Working prototype on a laptop webcam.

Also: [emotion detection](https://github.com/supremeinferno/emotion-detection-opencv) from webcam video, a [hostel management app](https://github.com/supremeinferno/hostel-management-system) in Go and Oracle PL/SQL, and [campfires](https://github.com/oronanschel/friends-game) for the browser game friends-game.

### Tools

Python, Go, JavaScript, SQL · PyTorch, YOLOv8, OpenCV, LangChain, Chroma · FastAPI, React, PostgreSQL, RabbitMQ · Docker, Kubernetes, Prometheus
