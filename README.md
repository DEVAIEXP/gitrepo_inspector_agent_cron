<p align="center">
  <img src="https://huggingface.co/datasets/DEVAIEXP/assets/resolve/main/gitrepo_inspector_mcp_logo.PNG" alt="GitRepo Inspector Logo" width="300"/>
</p>

# ⏰ GitRepo Inspector: Cron Trigger

**A lightweight, scheduled job to autonomously trigger the Workflow Agent.**

[![Powered by Blaxel Jobs](https://img.shields.io/badge/Powered%20by-Blaxel%20Jobs-blueviolet)](https://docs.blaxel.ai/Jobs/Overview)
[![System Component](https://img.shields.io/badge/Role-System%20Scheduler-lightgrey)](https://huggingface.co/spaces/MCP-1st-Birthday/gitrepo_inspector_dashboard)

> **💡 Part 2b of the GitRepo Inspector Ecosystem**

---

## 🎯 Purpose of This Job

This repository contains a simple, scheduled job. Its sole responsibility is to **trigger the GitRepo Inspector Workflow Agent** on a recurring schedule.

It acts as the heartbeat of the system's automation, ensuring that the analysis process runs continuously without any manual intervention. It is the final piece that makes the entire triage system fully autonomous.

---

## ✨ How It Works

1.  **Scheduled Trigger**: As defined in `blaxel.toml`, the Blaxel platform automatically executes this job **every 5 minutes**.
2.  **HTTP Request**: The Python script (`main.py`) sends a secure HTTP POST request to the deployed Workflow Agent's endpoint.
3.  **Initiate Analysis**: This request signals the Workflow Agent to start its analysis cycle: checking the queue for new issues, using MCP tools, and saving reports.

---

## 🚀 Deployment & Usage

This is a backend component designed to be deployed once to the Blaxel platform. There is no direct user interaction.

### Deployment

To deploy the job, use the Blaxel CLI from the root of this repository:

```bash
bl deploy
```

Once deployed, the cron trigger configured in `blaxel.toml` will be active, and the job will run automatically on its schedule.

### Configuration

The job's behavior is controlled by environment variables set in `blaxel.toml`:

-   `AGENT_URL`: The endpoint URL of the **Workflow Agent** to be triggered.
-   `DEFAULT_REPO`: The repository to analyze if the agent's round-robin logic is not used.
-   `BLAXEL_API_KEY`: A secret key required to authorize the request to the agent.

---

## 💻 Technology Stack

-   **Runtime**: Python
-   **Platform**: Blaxel Jobs