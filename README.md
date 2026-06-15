# Whisper Benchmarking & Evaluation

## Project Overview

This project evaluates OpenAI Whisper speech recognition models (Tiny, Base, and Small) for interview transcription tasks. The objective is to compare transcription accuracy and processing speed under different audio conditions such as clear speech, background noise, different accents, and long recordings.

## Objective

Interview responses are recorded as audio and need to be converted into text accurately. Accurate speech-to-text conversion is essential for downstream tasks such as candidate evaluation, communication analysis, interview summarization, and automated feedback generation.

## Features

* Installed and tested OpenAI Whisper models
* Evaluated Tiny, Base, and Small models
* Compared transcription accuracy
* Measured processing time
* Tested multiple audio conditions
* Generated benchmark results and transcripts

## Audio Samples Used

1. Clear Audio
2. Noisy Audio
3. Accent Audio
4. Long Audio

## Models Evaluated

* Whisper Tiny
* Whisper Base
* Whisper Small

## Technologies Used

* Python 3.11
* OpenAI Whisper
* PyTorch
* FFmpeg
* Pandas
* Jupyter Notebook
* VS Code

## Project Structure

WhisperBenchmarking-Evaluation/

├── benchmark.py

├── benchmark.ipynb

├── requirements.txt

├── audio_samples/

├── outputs/

│   ├── benchmark_results.csv

│   └── transcripts

└── reports/

## How to Run

1. Clone the repository
2. Install dependencies:

pip install -r requirements.txt

3. Ensure FFmpeg is installed and added to PATH
4. Place audio files inside the audio_samples folder
5. Run:

python benchmark.py

## Results Summary

The Small model achieved the highest transcription accuracy across all audio samples, including noisy, accented, and long recordings. The Tiny model was the fastest, while the Base model provided a balance between speed and accuracy.

## Conclusion

Among the evaluated models, Whisper Small produced the most accurate transcriptions and is recommended for interview transcription systems where accuracy is the primary requirement.
