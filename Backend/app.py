# app.py
# This creates the API that React will call

from flask import Flask, request, jsonify
from flask_cors import CORS
from translater import translate_to_hindi

app = Flask(__name__)
CORS(app)  # Allow React (port 3000) to talk to Flask (port 5000)

# This is the URL React will call: POST /translate
@app.route('/translate', methods=['POST'])
def translate():
    # Step 1: Get the English text from React
    data = request.get_json()
    english_text = data.get('text', '')
    
    if not english_text:
        return jsonify({'error': 'No text provided'}), 400
    
    # Step 2: Translate it
    hindi_text = translate_to_hindi(english_text)
    
    # Step 3: Send Hindi text back to React
    return jsonify({'translation': hindi_text})

if __name__ == '__main__':
    app.run(port=5000, debug=True)