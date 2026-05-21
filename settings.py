from core.agent.agent_factory import AgentData 
OPTIONS = {
    "OLLAMA_CLOUD": AgentData(provider_name="OLLAMA_CLOUD" ,model_name="ministral-3:14b",temperature=1),
    "OLLAMA_LOCAL": AgentData(provider_name="OLLAMA_LOCAL" ,model_name="llama3.2:1b",temperature=1),
    "GEMINI": AgentData(provider_name="GEMINI" ,model_name="gemini-2.5-flash",temperature=1),
}