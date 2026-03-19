<div align="center">
  <img src="https://railway.app/button.svg" alt="Deploy on Railway" height="40" />
  <h1>🤖 AgentDock: Enterprise AI Agent Infrastructure</h1>
  <p><strong>The fastest way to build, scale, and deploy autonomous AI agents.</strong></p>
  <p>Stop wasting weeks configuring queues, vector databases, and async workers. Start building your AI product today.</p>
</div>

---

## 🌟 Why AgentDock?

Building AI agents is easy. Scaling them is hard.

When you transition from a simple local script to a production environment, you immediately hit roadblocks: LLM API timeouts, memory management, task queuing, and database scaling.

**AgentDock** solves this instantly by providing a fully-configured, production-ready infrastructure stack:

*   ⚡️ **FastAPI Gateway**: High-performance REST API for task ingestion.
*   🧠 **pgvector Memory**: Persistent semantic memory for your agents using PostgreSQL.
*   📦 **Redis + Celery**: Battle-tested asynchronous background workers that prevent LLM timeouts.
*   📊 **Next.js Dashboard**: A beautiful, real-time UI (Tailwind + Next.js) to monitor your agents.

Whether you're building a highly parallel web scraper, an autonomous research assistant, or a team of coding agents, AgentDock gives you the enterprise-grade foundation you need—deployed in 1 click.

---

## 🚀 One-Click Deployment (Recommended)

This project is perfectly configured for **[Railway](https://railway.app/)**, the premier platform for deploying full-stack apps instantly.

[![Deploy on Railway](https://railway.app/button.svg)](https://railway.app/new/template?template=YOUR_TEMPLATE_ID_HERE)

*The `railway.json` at the root of this repository will automatically provision PostgreSQL, Redis, your Python API, your background workers, and your Next.js dashboard!* 

---

## 💻 Local Development

Want to test it locally before deploying? It's effortless:

### 1. Clone & Configure
```bash
git clone https://github.com/your-username/agentdock.git
cd agentdock
cp .env.example .env
```
*(Add your `OPENAI_API_KEY` to the `.env` file)*

### 2. Launch the Stack
```bash
make dev
```
*(This starts the DB, Queue, API, Worker, and Dashboard using Docker Compose)*

### 3. Initialize Database
```bash
make migrate
```

---

## 🛠️ How it Works

### 1. Define an Agent
```bash
curl -X POST http://localhost:8000/api/agents \
  -H "Content-Type: application/json" \
  -d '{"name": "ResearchBot", "tools": ["web_search"], "memory_type": "pgvector"}'
```

### 2. Dispatch a Task
```bash
curl -X POST http://localhost:8000/api/tasks \
  -H "Content-Type: application/json" \
  -d '{"agent_id": "<YOUR_AGENT_ID>", "input_prompt": "Analyze market trends for AI infrastructure in 2026."}'
```
*The API instantly returns a task ID. In the background, the Celery worker picks it up, queries the LLM, utilizes the vector DB for context, and executes the tools.*

### 3. Monitor on the Dashboard
Open `http://localhost:3000` to watch your agents work in real-time!

---

## 📈 Built for Scale
To process hundreds of tasks concurrently, simply increase your worker instances:
*   **Locally:** `docker-compose up --scale worker=5`
*   **On Railway:** Drag the replica slider in your service settings!

## 📄 License
MIT - Use it, build a SaaS, and conquer the world.