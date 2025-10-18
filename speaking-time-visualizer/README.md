# Speaking Time Visualizer

This project aims to detect and distinguish the voices of different people in a meeting, measure their speaking time and plot it live in a bar chart.

## Setup

1.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

2.  **Download the audio file:**
    Download the audio file from [here](https://upload.wikimedia.org/wikipedia/commons/b/b4/051122_Interview_with_Richard_Stallman_at_WSIS.ogg) and save it as `interview.ogg` in the `speaking-time-visualizer/data` directory.

3.  **Convert the audio file to WAV:**
    Run the following command to convert the audio file to the correct format:
    ```bash
    python -c "import ffmpeg; ffmpeg.input('speaking-time-visualizer/data/interview.ogg').output('speaking-time-visualizer/data/interview.wav', acodec='pcm_s16le', ac=1, ar='16k').run()"
    ```

## Usage

Run the `main.py` script to perform speaker diarization and generate the speaking time visualization:
```bash
python speaking-time-visualizer/src/main.py
```
