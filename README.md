# Excel-backed Chatbot

This small Flask app answers user queries by searching an Excel file (`data.xlsx`) for related question rows and returning their answers. If no close match is found in Excel it will try to provide a short Wikipedia summary.

Quick steps (macOS / zsh):

1. Create a virtual environment and activate it:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Ensure `data.xlsx` exists and has at least two columns named `question` and `answer`.

4. Run the Flask app:

```bash
python app.py
```

5. Open http://127.0.0.1:5000 in a browser and ask a question.

Notes:
- The fuzzy-match sensitivity can be adjusted in `chatbot.py` via `MATCH_THRESHOLD`.
- If your Excel file is large, consider pre-processing or using a more scalable search (e.g., vector store).
