# Audio Steganography Tool 🕵️‍♂️🎧

A Python-based cybersecurity tool designed to hide (encode) and extract (decode) secret messages within `.wav` audio files using the **Least Significant Bit (LSB)** steganography technique.

## 📌 Project Overview
In digital forensics and cybersecurity, data concealment is just as critical as encryption. This tool allows users to embed secret text into an audio file without altering its audible quality or file structure. Because it manipulates data at the bit level rather than injecting executable code, this method easily bypasses standard antivirus heuristic scans.

## ⚙️ How It Works (LSB Steganography)
The tool reads the binary data of the audio file. It modifies the Least Significant Bit (the final, least impactful 0 or 1) of each audio frame to embed the binary representation of the secret text. Since the change is so minuscule, the human ear cannot detect any difference between the original and the encoded audio.

## 🚀 Features
- **Encoder (`stegano.py`):** Converts a secret text message into binary and seamlessly embeds it into a `.wav` file.
- **Decoder (`cozucu.py`):** Scans an encoded `.wav` file, extracts the hidden bits, and reconstructs the original secret message.
- **Zero Dependencies:** Built entirely using Python's standard `wave` and `os` libraries. No external packages required!

## 🛠️ Usage
1. Place your target audio file (e.g., `orijinal.wav`) in the project directory.
2. To hide a message, configure the text inside `stegano.py` and run:
   ```bash
python cozucu.py
