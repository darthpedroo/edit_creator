import re

def strict_sanitize(word: str) -> str:
    # 1. Quitamos espacios al inicio y al final
    title = word.strip()
    
    # 2. Emulamos el reemplazo que hace yt-dlp con el ampersand
    title = title.replace('&', 'and')
    
    # 3. Permitimos: Letras (A-Z, a-z), Números (0-9), Espacios (\s), 
    # Guiones bajos (_), Guiones (-) Y PUNTOS (\.)
    title = re.sub(r'[^A-Za-z0-9\s_\-\.]', '', title)
    
    # 4. Cambiamos cualquier grupo de espacios por un solo guión bajo
    title = re.sub(r'\s+', '_', title)
    
    return title