import os
from abc import ABC, abstractmethod
from dataclasses import dataclass
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.language_models.chat_models import BaseChatModel
from langchain_ollama import ChatOllama

load_dotenv()

@dataclass
class AgentData:
    provider_name: str
    model_name: str
    temperature: str

class AgentCreator(ABC):
    """
    The Creator class declares the factory method that returns an object of an Agent class.
    It can also contain core business logic that relies on the Agent.
    """

    @abstractmethod
    def create_agent(self, agent_data: AgentData) -> BaseChatModel:
        """Returns an instance of BaseChatModel based on the specified agent_data

        Args:
            agent_data (AgentData): 

        Returns:
            BaseChatModel:
        """
        pass

    def initialize_agent(self, agent_data: AgentData) -> BaseChatModel:
        """
        An optional operation showing how the creator can execute business logic 
        around the creation phase (e.g., logging, validation, wrapping).
        """
        llm = self.create_agent(agent_data)
        
        print(f"Log: Successfully initialized {agent_data.model_name} via {agent_data.provider_name}")
        return llm
    
class GeminiCreator(AgentCreator):
    def create_agent(self, agent_data: AgentData) -> BaseChatModel:
        gemini_api_key = os.getenv("GEMINI_API_KEY")
        return ChatGoogleGenerativeAI(
            model=agent_data.model_name, 
            google_api_key=gemini_api_key,
            temperature=agent_data.temperature
        )
        
class OllamaCloudCreator(AgentCreator):
    def create_agent(self, agent_data: AgentData) -> BaseChatModel:
        ollama_api_key = os.getenv("OLLAMA_API_KEY")
        return ChatOllama(
            model=agent_data.model_name,
            base_url="https://ollama.com",
            temperature=agent_data.temperature,
            headers={"Authorization": f"Bearer {ollama_api_key}"},
        )
        
class OllamaLocalCreator(AgentCreator):
    def create_agent(self, agent_data: AgentData) -> BaseChatModel:
        return ChatOllama(
            model=agent_data.model_name, 
            base_url="http://localhost:11434", 
            temperature=agent_data.temperature
        )

CREATOR_REGISTRY = {
    "GEMINI": GeminiCreator(),
    "OLLAMA_CLOUD": OllamaCloudCreator(),
    "OLLAMA_LOCAL": OllamaLocalCreator()
}

def get_agent(agent_data: AgentData) -> BaseChatModel:
    creator = CREATOR_REGISTRY.get(agent_data.provider_name)
    creator : AgentCreator
    
    if not creator:
        raise ValueError(f"{agent_data.provider_name} is not available in our model list")
        
    return creator.initialize_agent(agent_data)
    