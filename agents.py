from dataclasses import dataclass
from langchain.tools import tool
from langchain.agents import create_agent
from core.agent.agent_factory import AgentData, get_agent
from langchain.tools import tool
from settings import OPTIONS
from core.video_downloader.video_downloader import VideoDownloader

agent_data = OPTIONS["OLLAMA_CLOUD"]
video_downloader = VideoDownloader()
llm = get_agent(agent_data)

@dataclass
class DownloaderAgentResponseFormat:
    filename: str

@tool
def download_video(query:str, file_format:str)->str:
    """Downloads a video to a folder

    Args:
        query (str): The video it should search in youtube
        file_format (str): The file format (mp3, mp4)

    Returns:
        str: The location of the video.
    """
    download_folder = "./assets"
    filename = video_downloader.download_video(query, file_format,download_folder)
    return f"{download_folder}/{filename}"

video_downloader_agent = create_agent(
    model=llm,
    tools=[download_video],
    system_prompt= 
    """
    Sos un agente que descarga videos de youtube usando una tool.
    Cuando te llegue un video tenes que generar una query para youtube y llamar a la tool de descargar el video. 
    Mantén las consultas concisas, directas y enfocadas exclusivamente en palabras clave de búsqueda. No agregues saludos, explicaciones ni formato adicional. Tu respuesta final debe mapearse estrictamente a la estructura solicitada.
    """,
    response_format=DownloaderAgentResponseFormat
    )

@tool
def download_video_tool(request:str)->str:
    """Calls a specialized agent to download a video

    Args:
        request (str): The video that you want to download

    Returns:
        str: A file providing the location of the video
    """
    response = video_downloader_agent.invoke(
    {
        "messages": [
            {
                "role": "user",
                "content": request,
            }
        ]
    },
    )
    
    return response["structured_response"].filename

SUPERVISOR_PROMPT = """
Sos un agente supervisor que tiene como objetivo interactuar con la API de youtube
Por el momento tu unica funcion es descargar videos de youtube usando las tools y devolverle al usuario la ubicación donde se descargaron.
"""

supervisor_agent = create_agent(
    model =llm,
    tools=[download_video_tool],
    system_prompt=SUPERVISOR_PROMPT,
)


request = input("¿Que querés crear?\n")
response = supervisor_agent.invoke(
    {
        "messages": [
            {
                "role": "user",
                "content": request,
            }
        ]
    },
)

print(response["messages"][-1].content)
