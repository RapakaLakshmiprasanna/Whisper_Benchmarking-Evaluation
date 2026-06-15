import whisper
import time
import os
import csv

audio_folder = "audio_samples"
output_folder = "outputs"

os.makedirs(output_folder, exist_ok=True)

models = ["tiny", "base", "small"]

audio_files = [
    "clear_audio.mp4",
    "noisy_audio.mp4",
    "accent_audio.mp4",
    "long_audio.mp4"
]

results = []

for model_name in models:

    print(f"\n{'='*50}")
    print(f"Loading model: {model_name}")
    print(f"{'='*50}")

    model = whisper.load_model(model_name)

    for audio_file in audio_files:

        audio_path = os.path.join(audio_folder, audio_file)

        print(f"\nProcessing: {audio_file}")

        start_time = time.time()

        result = model.transcribe(audio_path)

        end_time = time.time()

        processing_time = round(end_time - start_time, 2)

        transcript = result["text"].strip()

        transcript_file = os.path.join(
            output_folder,
            f"{model_name}_{audio_file}.txt"
        )

        with open(transcript_file, "w", encoding="utf-8") as f:
            f.write(transcript)

        results.append([
            model_name,
            audio_file,
            processing_time
        ])

        print(f"Time: {processing_time} sec")

csv_file = os.path.join(output_folder, "benchmark_results.csv")

with open(csv_file, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)

    writer.writerow([
        "Model",
        "Audio File",
        "Processing Time (sec)"
    ])

    writer.writerows(results)

print("\nBenchmark Completed Successfully!")