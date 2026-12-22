# Pranav Garg

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/supremeinferno/supremeinferno/main/assets/portrait-dark.svg">
  <img src="https://raw.githubusercontent.com/supremeinferno/supremeinferno/main/assets/portrait-light.svg" align="right" width="36%" alt="ASCII portrait of Pranav Garg">
</picture>

Third-year CS undergrad in Patiala. I build AI tools and systems in Go, from an orbit model written from scratch to a meeting assistant that answers only from what was said.

Right now I'm trying to make agents actually useful.

[LinkedIn](https://www.linkedin.com/in/pranavgarg317) · [Live satellite tracker](https://supremeinferno.github.io/orbitscreen/)

### Work

**[orbitscreen](https://github.com/supremeinferno/orbitscreen)** finds satellites about to pass close to each other. The SGP4 orbit model is written from scratch in Go, and it checks 32,000+ objects over 7 days in 5 minutes on a laptop. Given the same orbit data, it finds every close approach that CelesTrak's reference service does. [Live](https://supremeinferno.github.io/orbitscreen/)

**[satnogs-pipeline](https://github.com/supremeinferno/satnogs-pipeline)** watches the batteries of five small satellites through radio data shared by volunteers. It works out when each one is in sunlight, so it can warn about a battery that drains when it should be charging. Go, RabbitMQ and PostgreSQL, on Docker Compose or Kubernetes. [Live](https://supremeinferno.github.io/satnogs-pipeline/)

**[Morrow](https://github.com/supremeinferno/Morrow)** turns a meeting recording into a summary, decisions and action items, then lets you ask it questions. Whisper transcribes, and a RAG chatbot answers only from the transcript. [Live](https://trymorrow.vercel.app)

**[Drishti AI](https://github.com/supremeinferno/Drishti-AI)** tells a blind or low-vision person what is around them, how far away and in which direction. YOLOv8 and ByteTrack follow each object, and danger is always spoken first. Working prototype on a laptop webcam.

Also: [emotion detection](https://github.com/supremeinferno/emotion-detection-opencv) from webcam video, and a [hostel management app](https://github.com/supremeinferno/hostel-management-system) in Go and Oracle PL/SQL.

### Tools

Python, Go, JavaScript, SQL · YOLOv8, OpenCV, LangChain, Chroma · FastAPI, React, PostgreSQL, RabbitMQ · Docker, Kubernetes, Prometheus
