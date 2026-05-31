# prepare_data.py

import pandas as pd
import os

FOLDER = os.path.dirname(os.path.abspath(__file__))

EN_FILE  = os.path.join(FOLDER, "IITB.en-hi.en")
HI_FILE  = os.path.join(FOLDER, "IITB.en-hi.hi")
CSV_FILE = os.path.join(FOLDER, "iitb_data.csv")

print(f"Looking in folder: {FOLDER}")

if not os.path.exists(EN_FILE):
    print(f"ERROR: Cannot find IITB-en-hi.en in {FOLDER}")
    exit()

if not os.path.exists(HI_FILE):
    print(f"ERROR: Cannot find IITB-en-hi.hi in {FOLDER}")
    exit()

print("Both files found!")

print("Reading English sentences...")
with open(EN_FILE, "r", encoding="utf-8") as f:
    english_sentences = f.readlines()

print("Reading Hindi sentences...")
with open(HI_FILE, "r", encoding="utf-8") as f:
    hindi_sentences = f.readlines()

english_sentences = [s.strip() for s in english_sentences]
hindi_sentences   = [s.strip() for s in hindi_sentences]

print(f"Total English sentences: {len(english_sentences)}")
print(f"Total Hindi sentences:   {len(hindi_sentences)}")

# Changed to 5000
english_sentences = english_sentences[:20000]
hindi_sentences   = hindi_sentences[:20000]

df = pd.DataFrame({
    "english": english_sentences,
    "hindi":   hindi_sentences
})

df = df.dropna()
df = df[df["english"].str.strip() != ""]
df = df[df["hindi"].str.strip() != ""]

df.to_csv(CSV_FILE, index=False)
print(f"Total pairs saved: {len(df)}")
print(f"CSV saved at: {CSV_FILE}")
print("prepare_data.py done successfully!")