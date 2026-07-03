# Note App

A simple single-page note-taking application with a Python backend and SQLite storage.

## Setup

1. Open a terminal in `d:\PROJECTS\note-app`
2. Create a virtual environment:
   ```bash
   python -m venv venv
   venv\\Scripts\\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Start the server:
   ```bash
   python app.py
   ```

## Usage

- Open `http://127.0.0.1:5000` in your browser.
- Write a note and click **Save Note**.
- The note is sent to the backend, stored in SQLite, and displayed immediately.
