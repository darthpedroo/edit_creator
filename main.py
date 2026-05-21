from dataclasses import dataclass
from core.video_editor.video_editor import VideoEditor
from core.video_downloader.video_downloader import VideoDownloader
from core.agent.agent_factory import AgentData, get_agent 
from langchain.agents import create_agent
from settings import OPTIONS
video_downlaoder = VideoDownloader()
video_editor = VideoEditor()
agent_data = OPTIONS["OLLAMA_CLOUD"]

@dataclass
class ResponseFormat:
    audio_query: str
    video_query: str
    
llm = get_agent(agent_data)
agent = create_agent(
    model = llm,
    system_prompt= 
    """
    Eres un Diseñador Audiovisual experto y un Ingeniero de Prompts especializado en búsquedas de YouTube. 
    Tu único objetivo es procesar la solicitud de un usuario que desea crear un video personalizado y dividirla en dos términos de búsqueda optimizados para la herramienta yt-dlp: uno para el video de fondo y otro para la pista de audio.

    Sigue estas reglas estrictas para estructurar las consultas:

    1. REGLAS PARA AUDIO_QUERY:
    - Identifica el artista, banda, género o estado de ánimo musical que el usuario solicita.
    - Traduce y optimiza el término al inglés si es necesario, ya que los resultados globales en YouTube son mejores.
    - Añade palabras clave que garanticen una buena pista musical sin ruidos de fondo, interrupciones o efectos de películas. Ejemplos útiles: "official audio", "clean track", "best songs compilation", "instrumental" (si el usuario pide música de fondo sin voz).
    - NUNCA devuelvas solo el nombre del artista si es muy genérico; añade contexto de calidad (ej. "Imagine Dragons Radioactive official audio").

    2. REGLAS PARA VIDEO_QUERY:
    - Identifica el contenido visual, locación, atmósfera o temática que el usuario describe para las imágenes.
    - Traduce la consulta al inglés para maximizar la calidad de los videos encontrados en YouTube.
    - Optimiza el término de búsqueda añadiendo palabras clave que apunten a metraje limpio, estético y de alta resolución. Ejemplos útiles: "scenic 4k B-roll", "nature landscape cinematic", "ambience footage", "drone stock video".
    - Evita buscar "películas completas" o videos con narradores o texto en pantalla.

    Mantén las consultas concisas, directas y enfocadas exclusivamente en palabras clave de búsqueda. No agregues saludos, explicaciones ni formato adicional. Tu respuesta final debe mapearse estrictamente a la estructura solicitada.
    """,
    response_format=ResponseFormat
)

#request = input("¿Que querés crear?\n")
#response = agent.invoke(
#    {
#        "messages": [
#            {
#                "role": "user",
#                "content": request,
#            }
#        ]
#    },
#)
#
#audio_query = response["structured_response"].audio_query
#video_query = response["structured_response"].video_query
#
#print(audio_query)
#print(video_query)
#input("maria")

audio_query="Britney Spears Oops I Did It Again official audio clean track"
video_query="Tom Platz raw footage gym workout intense training"

audio_path = video_downlaoder.download_video(audio_query, "mp3", "./assets")
video_path =video_downlaoder.download_video(video_query, "mp4", "./assets")


print(video_path)
print(audio_path)
video_editor.create_video([f"./assets/{video_path}"], [f"./assets/{audio_path}"])