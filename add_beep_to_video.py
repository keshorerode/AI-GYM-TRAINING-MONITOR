import moviepy.editor as mpy
import numpy as np

# Path to your video and beep sound
VIDEO_PATH = 'output_sample.mp4'  # Change to your video file
BEEP_PATH = 'beep.wav'            # Path to a short beep .wav file
OUTPUT_PATH = 'output_with_beep.mp4'

# List of beep times (in seconds) where incorrect posture occurs
# You need to generate this list during your exercise analysis
BEEP_TIMES = [2.5, 5.0, 7.2]  # Example: beep at 2.5s, 5.0s, 7.2s

# Load video and beep sound
video = mpy.VideoFileClip(VIDEO_PATH)
beep = mpy.AudioFileClip(BEEP_PATH)

# Create a silent audio track of the same duration as the video
silent = mpy.AudioClip(lambda t: 0*t, duration=video.duration)

# Overlay beeps at the specified times
beep_clips = [beep.set_start(t) for t in BEEP_TIMES]
beep_audio = mpy.CompositeAudioClip([silent] + beep_clips)

# Set the new audio to the video
video_with_beep = video.set_audio(beep_audio)

# Write the result
video_with_beep.write_videofile(OUTPUT_PATH, codec='libx264', audio_codec='aac')
