# AccuKnox – AI Security Engineer Assignments

**Abhishek V** · B.E. AI & ML, Dayananda Sagar College of Engineering

## Files

| File | Question |
|---|---|
| `PS1_Q1_API_Data_Retrieval_and_Storage.py` | PS1 Q1: fetch books from Open Library API → SQLite → display |
| `PS1_Q2_Data_Processing_and_Visualization.py` | PS1 Q2: fetch student scores (`scores.json`) → average → bar chart |
| `PS1_Q3_CSV_Data_Import_to_Database.py` | PS1 Q3: CSV → SQLite |
| `PS1_Q4_Most_Complex_Python_Code.py` | PS1 Q4: anime recommender (user-based collaborative filtering + Streamlit) |
| `PS1_Q5_Most_Complex_Database_Code.sql` | PS1 Q5: SQL with joins, aggregates, string functions, subquery, CASE |
| `PS2_Q2_LangChain_RAG_Chatbot.py` | PS2 Q2: LangChain RAG chatbot example |

Supporting files: `scores.json` (API data for PS1 Q2), `data/` (sample anime dataset for PS1 Q4), `printer_manual.pdf` (sample document for PS2 Q2).

## Run

```bash
pip install -r requirements.txt

python PS1_Q1_API_Data_Retrieval_and_Storage.py
python PS1_Q2_Data_Processing_and_Visualization.py
python PS1_Q3_CSV_Data_Import_to_Database.py
streamlit run PS1_Q4_Most_Complex_Python_Code.py
sqlite3 :memory: < PS1_Q5_Most_Complex_Database_Code.sql

export OPENAI_API_KEY=your_key
python PS2_Q2_LangChain_RAG_Chatbot.py
```

PS1 Q4 ships with a small sample of the Kaggle *Anime Recommendations Database*. For the full dataset, place `anime.csv` and `rating.csv` in `data/`.
