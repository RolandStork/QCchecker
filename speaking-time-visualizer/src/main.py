from simple_diarizer.diarizer import Diarizer
from collections import defaultdict
import matplotlib.pyplot as plt

def get_audio_source():
    """Returns the path to the audio file to be processed."""
    # This function can be modified to capture live audio from a microphone
    return "speaking-time-visualizer/data/interview.wav"

def process_audio(audio_file):
    """Processes the audio file to calculate and plot speaking time."""
    # 1. Run speaker diarization
    diarization_result = run_diarization(audio_file)

    # 2. Calculate speaking time
    speaking_time = calculate_speaking_time(diarization_result)
    print("\nSpeaking time per speaker:")
    for speaker, time in speaking_time.items():
        print(f"Speaker {speaker}: {time:.2f} seconds")

    # 3. Plot speaking time
    plot_speaking_time(speaking_time)

def run_diarization(audio_file):
    """Runs speaker diarization using the simple_diarizer library."""
    print("Starting speaker diarization...")
    diarizer = Diarizer(embed_model='xvec', cluster_method='sc')
    segments = diarizer.diarize(audio_file)
    return segments

def calculate_speaking_time(diarization_result):
    """Calculates the cumulative speaking time for each speaker."""
    speaking_time = defaultdict(float)
    for segment in diarization_result:
        duration = segment['end'] - segment['start']
        speaking_time[segment['label']] += duration
    return speaking_time

def plot_speaking_time(speaking_time):
    """Creates a bar chart of the speaking time for each speaker."""
    speakers = list(speaking_time.keys())
    times = list(speaking_time.values())

    plt.figure(figsize=(10, 6))
    plt.bar(speakers, times, color='skyblue')
    plt.xlabel('Speaker')
    plt.ylabel('Speaking Time (seconds)')
    plt.title('Speaking Time per Speaker')
    plt.savefig('speaking-time-visualizer/speaking_time.png')
    print("\nBar chart saved to speaking-time-visualizer/speaking_time.png")

if __name__ == '__main__':
    audio_file = get_audio_source()
    process_audio(audio_file)
