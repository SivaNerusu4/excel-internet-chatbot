import pandas as pd
from rapidfuzz import fuzz
import wikipedia
from pathlib import Path
import os

# ================= CONFIG =================
EXCEL_PATH = Path("data.xlsx")   # ADMIN MAINTAINED FILE
MATCH_THRESHOLD = 55
MAX_MATCHES = 5

# ================= GLOBAL STATE =================
DF = pd.DataFrame()
LAST_MODIFIED_TIME = None


# ================= LOAD EXCEL (AUTO RELOAD) =================
def load_excel():
    global DF, LAST_MODIFIED_TIME

    if not EXCEL_PATH.exists():
        DF = pd.DataFrame()
        LAST_MODIFIED_TIME = None
        print("⚠️ Excel file not found")
        return

    modified_time = os.path.getmtime(EXCEL_PATH)

    # Reload only if file changed
    if LAST_MODIFIED_TIME != modified_time:
        try:
            DF = pd.read_excel(EXCEL_PATH, engine="openpyxl")
            DF = DF.dropna(axis=1, how="all").dropna(how="all")
            DF = DF.fillna("").astype(str)
            LAST_MODIFIED_TIME = modified_time
            print(f"✅ Excel reloaded ({len(DF)} rows, {len(DF.columns)} columns)")
        except Exception as e:
            print("❌ Excel load error:", e)
            DF = pd.DataFrame()


# ================= SEARCH LOGIC =================
def search_structured(query: str) -> dict:
    if not query or not query.strip():
        return {"matches": [], "wiki": "Please enter a valid query."}

    # 🔄 Auto reload check
    load_excel()

    query = query.strip().lower()

    if DF.empty:
        return wiki_fallback(query)

    matches = []

    # Search ALL rows & ALL columns
    for _, row in DF.iterrows():
        best_score = 0
        best_col = ""
        best_val = ""

        for col in DF.columns:
            cell = row[col].lower()
            score = fuzz.token_set_ratio(query, cell)

            if score > best_score:
                best_score = score
                best_col = col
                best_val = row[col]

        if best_score >= MATCH_THRESHOLD:
            matches.append({
                "score": best_score,
                "matched_column": best_col,
                "matched_value": best_val,
                "row": row.to_dict()
            })

    if matches:
        matches.sort(key=lambda x: -x["score"])
        return {"matches": matches[:MAX_MATCHES]}

    return wiki_fallback(query)


# ================= INTERNET FALLBACK =================
def wiki_fallback(query: str) -> dict:
    try:
        summary = wikipedia.summary(query, sentences=2)
        return {"matches": [], "wiki": summary}
    except Exception:
        return {"matches": [], "wiki": "No match found in Excel or on the Internet."}
