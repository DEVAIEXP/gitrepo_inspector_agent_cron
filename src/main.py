import os
import logging
import requests
from dotenv import load_dotenv
from blaxel.core.jobs import bl_start_job
from opentelemetry import trace

load_dotenv() 

logger = logging.getLogger(__name__)
tracer = trace.get_tracer(__name__)

def trigger_agent_cycle(provider: str = "gemini", model: str = "gemini-2.0-flash", **kwargs) -> None:
    """
    The Job function. Triggered by Cron.
    Arguments (provider, model) come from the 'tasks' array in blaxel.toml.
    """
    with tracer.start_as_current_span(name="trigger_agent_job"):
        # 1. Configuration
        agent_url = os.getenv("AGENT_URL")
        blaxel_api_key = os.getenv("BLAXEL_API_KEY")
        default_repo = os.getenv("DEFAULT_REPO", "https://github.com/gradio-app/gradio")
        
        if not agent_url or not blaxel_api_key:
            logger.error("❌ Environment variables (AGENT_URL, BLAXEL_API_KEY) are missing.")
            return # Stop here

        logger.info(f"⏰ Cron Job triggering Agent at {agent_url} using {provider}...")
        
        # 2. Construct Payload
        payload = {
            "repo_url": default_repo,
            "provider": provider, # Uses the argument or default
            "model": model        # Uses the argument or default
        }

        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {blaxel_api_key}"
        }

        # 3. Execute Request
        try:
            with requests.post(agent_url, json=payload, headers=headers, timeout=600) as response: # stream=True,
                response.raise_for_status()
                logger.info("✅ Connected. Streaming logs...")
                
                for line in response.iter_lines():
                    if line:
                        logger.info(f"🤖 {line.decode('utf-8')}")
                        
        except Exception as e:
            logger.error(f"❌ Trigger failed: {e}")
            raise e # Raise ensures Blaxel marks the job as Failed

if __name__ == "__main__":
    bl_start_job.start(trigger_agent_cycle)