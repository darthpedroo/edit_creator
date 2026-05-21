import os
import yt_dlp

class VideoDownloader():
    
    def download_video(self, query: str, file_format: str, download_folder: str) -> str:
        final_ext = 'mp3' if file_format.lower() == 'mp3' else 'mp4'
        
        ydl_opts = {
            'outtmpl': os.path.join(download_folder, '%(title)s.%(ext)s'),
            'restrictfilenames': True,  # yt-dlp aplica su propia locura de regex aquí
            'windowsfilenames': True,   
        }

        if file_format.lower() == 'mp3':
            ydl_opts.update({
                'format': 'bestaudio/best',
                'postprocessors': [{
                    'key': 'FFmpegExtractAudio',
                    'preferredcodec': 'mp3',
                    'preferredquality': '192',
                }],
            })
        else:
            ydl_opts.update({
                'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best',
            })
            
        search_query = f"ytsearch1:{query}"
        
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info_dict = ydl.extract_info(search_query, download=False)
            first_entry = info_dict['entries'][0]
            
            full_path = ydl.prepare_filename(first_entry)
            
            base_name = os.path.splitext(os.path.basename(full_path))[0]
            filename = f"{base_name}.{final_ext}"
            
            ydl.download([search_query])
        
        return filename