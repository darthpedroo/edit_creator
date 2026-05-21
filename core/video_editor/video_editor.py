import ffmpeg

class VideoEditor():
    
    def create_video(self, video_inputs:list[str], audio_inputs:list[str]):
        
        video_input = ffmpeg.input(video_inputs[0])
        audio_input = ffmpeg.input(audio_inputs[0])
        video_stream = video_input.video
        audio_stream = audio_input.audio
        (
            ffmpeg
            .output(
                video_stream, 
                audio_stream, 
                'output.mp4', 
                vcodec='copy',      
                acodec='aac',       
                shortest=None      
            )
            .overwrite_output() 
            .run()
        )