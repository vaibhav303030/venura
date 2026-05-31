# run.py

import sys
sys.path.insert(0, '.')

from flask import Flask, request, jsonify
from flask_cors import CORS
from transformers import MarianMTModel, MarianTokenizer
import os

app = Flask(__name__)
CORS(app)

# Get current folder path automatically
FOLDER = os.path.dirname(os.path.abspath(__file__))

# Load your fine-tuned model
MODEL_PATH = os.path.join(FOLDER, "my_hindi_model")

print("Loading your trained model...")
tokenizer = MarianTokenizer.from_pretrained(MODEL_PATH)
model     = MarianMTModel.from_pretrained(MODEL_PATH)
print("Model ready!")

def translate_to_hindi(text):
    text = text.strip()

    # Wrap single words in a sentence
    if len(text.split()) == 1 and len(text) < 8:
        text = "My name is " + text

    tokens = tokenizer(
        [text],
        return_tensors="pt",
        padding=True,
        truncation=True
    )

    translated = model.generate(
        **tokens,
        num_beams=4,
        length_penalty=0.6,
        early_stopping=True
    )

    result = tokenizer.decode(translated[0], skip_special_tokens=True)
    return result

@app.route('/translate', methods=['POST'])
def translate():
    data = request.get_json()
    english_text = data.get('text', '')

    if not english_text:
        return jsonify({'error': 'No text provided'}), 400

    hindi_text = translate_to_hindi(english_text)
    return jsonify({'translation': hindi_text})

if __name__ == '__main__':
    app.run(port=5000, debug=True)