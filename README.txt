Year-3 AI Project Build: Tutor Pack

Each folder dayNN is the project as it should look at the END of that day.
Day 1 has no code. Use day25 to show the finished app on Day 1.

To run a folder:
  1. Copy it somewhere outside the zip and open it in VS Code.
  2. python -m venv .venv
  3. Windows:      .venv\Scripts\activate
     Mac or Linux: source .venv/bin/activate
  4. pip install -r requirements.txt      (from day07 onwards)
  5. python app.py                        (from day07 onwards)
     Open http://127.0.0.1:5000
  6. python -m pytest -q                  (from day18 onwards)

For AI answers (from day19), copy .env.example to .env and add your own key.
Use the Gemini lines, or the Choice B lines for another AI API.

The folders can be opened in VS Code or in Antigravity IDE. They are the
reference for the VS Code and Antigravity routes (not for AI Studio Build mode).
Never share or upload the .env file.

Some folders and files start with a dot (.github, .gitignore, .env.example).
Turn on "show hidden items" if you cannot see them.
