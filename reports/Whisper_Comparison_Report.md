# Whisper Benchmarking & Evaluation – Comparison Report

## Project Objective

The objective of this project is to evaluate OpenAI Whisper speech recognition models for interview transcription tasks. Three Whisper models (Tiny, Base, and Small) were benchmarked and compared based on transcription accuracy and processing speed.

---

## Models Evaluated

1. Whisper Tiny
2. Whisper Base
3. Whisper Small

---

## Test Audio Samples

| Audio Sample | Description                           | Duration      |
| ------------ | ------------------------------------- | ------------- |
| Clear Audio  | Clean speech without background noise | ~18 sec       |
| Noisy Audio  | Speech with background noise          | ~14 sec       |
| Accent Audio | Different accent/speaking style       | ~14 sec       |
| Long Audio   | Extended interview-style recording    | ~1 min 32 sec |

---

## Benchmark Results

### Processing Time Comparison

| Model | Clear Audio | Noisy Audio | Accent Audio | Long Audio |
| ----- | ----------- | ----------- | ------------ | ---------- |
| Tiny  | 1.26 sec    | 0.76 sec    | 0.80 sec     | 6.39 sec   |
| Base  | 1.42 sec    | 5.24 sec    | 1.04 sec     | 4.36 sec   |
| Small | 3.84 sec    | 3.27 sec    | 3.13 sec     | 13.32 sec  |

---

## Accuracy Comparison

### Clear Audio

| Model | Observation                                             |
| ----- | ------------------------------------------------------- |
| Tiny  | Several recognition errors in names and technical terms |
| Base  | Better than Tiny but missed technical words             |
| Small | Most accurate transcription                             |

### Best Performer: Small

---

### Noisy Audio

| Model | Observation                             |
| ----- | --------------------------------------- |
| Tiny  | Multiple transcription errors           |
| Base  | Significant loss of sentence meaning    |
| Small | Maintained understandable transcription |

### Best Performer: Small

---

### Accent Audio

| Model | Observation                                   |
| ----- | --------------------------------------------- |
| Tiny  | Struggled with accent recognition             |
| Base  | Partial transcription accuracy                |
| Small | Most accurate and context-aware transcription |

### Best Performer: Small

---

### Long Audio

| Model | Observation                             |
| ----- | --------------------------------------- |
| Tiny  | Understandable but several inaccuracies |
| Base  | Improved accuracy over Tiny             |
| Small | Near-human-level transcription quality  |

### Best Performer: Small

---

## Overall Comparison

| Criteria               | Tiny      | Base   | Small     |
| ---------------------- | --------- | ------ | --------- |
| Speed                  | Excellent | Good   | Moderate  |
| Accuracy               | Low       | Medium | High      |
| Noise Handling         | Poor      | Poor   | Good      |
| Accent Handling        | Poor      | Medium | Good      |
| Long Audio Performance | Medium    | Good   | Excellent |

---

## Sample Output

```json
{
  "transcript": "Hello, my name is Lakshmi Prasanna. I am a third year B.Tech student specializing in artificial intelligence and machine learning.",
  "processing_time": 3.84
}
```

---

## Conclusion

The Whisper Small model achieved the highest transcription accuracy across all test scenarios, including noisy environments, accented speech, and long recordings. Although it required more processing time compared to Tiny and Base models, it consistently generated the most reliable transcriptions.

For interview transcription systems where accuracy is the primary requirement, Whisper Small is the recommended model. Tiny may be preferred for faster processing when computational resources are limited.
