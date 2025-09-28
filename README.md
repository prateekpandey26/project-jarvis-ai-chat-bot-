# Project Jarvis

## Overview
Project Jarvis is a Python-based application designed to manage and interact with a music library. It consists of several modules for handling music data, a client interface, and a main entry point for running the application.

## Project Structure
- `main.py`: The main entry point of the application.
- `client.py`: Handles client-side logic or user interaction.
- `musicLibrary.py`: Contains the logic for managing the music library (add, remove, search, etc.).
- `__pycache__/`: Stores Python bytecode cache files.

## Features
- Manage a music library (add, remove, search songs, etc.)
- Modular code structure for easy maintenance
- Simple command-line interface


## Requirements
- Python 3.10 or higher
- The following Python packages:
  - `speechrecognition`
  - `pyttsx3`
  - `requests`
   - `requests` (for Gemini API)
  - `gtts`
  - `pygame`
  - `pocketsphinx` (for speech recognition)

## Installation
1. **Clone or download this repository.**
2. **Install the required packages:**
   Open a terminal in the project directory and run:
   ```powershell
   pip install speechrecognition pyttsx3 requests gtts pygame pocketsphinx
   ```

## How to Run
1. **Set up your Gemini 2.5 Pro API key:**
   - In `main.py` and `client.py`, replace `YOUR_GEMINI_API_KEY` with your own Gemini API key.

2. **Run the main application:**
   ```powershell
   python main.py
   ```
   - Follow the on-screen instructions to interact with Jarvis.

3. **(Optional) Run the client script:**
   ```powershell
   python client.py
   ```

## Notes
- Make sure your microphone is set up and working for speech recognition features.
- Internet connection is required for Gemini and some music features.

## Contributing
Feel free to fork this repository and submit pull requests for new features or bug fixes.

## License
This project is licensed under the MIT License.
