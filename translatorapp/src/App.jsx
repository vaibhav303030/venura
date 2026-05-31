// App.jsx
// This is what the user sees and interacts with

import { useState } from "react";

export default function App() {
  // State = variables that update the screen when they change
  const [inputText, setInputText]     = useState("");
  const [translation, setTranslation] = useState("");
  const [loading, setLoading]         = useState(false);
  const [error, setError]             = useState("");

  // This function runs when user clicks Translate
  async function handleTranslate() {
    if (!inputText.trim()) return;

    setLoading(true);
    setError("");
    setTranslation("");

    try { 
      // Step 1: Send English text to Python backend
      const response = await fetch("http://localhost:5000/translate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ text: inputText }),
      });

      // Step 2: Read the response
      const data = await response.json();

      // Step 3: Show the Hindi translation
      setTranslation(data.translation);

    } catch (err) {
      setError("Could not connect to backend. Is Flask running?");
    }

    setLoading(false);
  }

  return (
    <div style={{ maxWidth: 700, margin: "40px auto", padding: "0 20px" }}>
      <h1>English to Hindi Translator</h1>
      <p style={{ color: "gray" }}>Using Helsinki-NLP transformer model</p>

      {/* Input box */}
      <textarea
        rows={5}
        style={{ width: "100%", fontSize: 16, padding: 10, marginTop: 20 }}
        placeholder="Type English text here..."
        value={inputText}
        onChange={(e) => setInputText(e.target.value)}
      />

      {/* Translate button */}
      <button
        onClick={handleTranslate}
        disabled={loading}
        style={{ marginTop: 10, padding: "10px 24px", fontSize: 16 }}
      >
        {loading ? "Translating..." : "Translate"}
      </button>

      {/* Show error if any */}
      {error && <p style={{ color: "red", marginTop: 16 }}>{error}</p>}

      {/* Show Hindi translation */}
      {translation && (
        <div style={{
          marginTop: 24,
          padding: 16,
          background: "#fff8e1",
          borderRadius: 8,
          fontSize: 18,
        }}>
          <strong>Hindi:</strong>
          <p style={{ marginTop: 8 }}>{translation}</p>
        </div>
      )}
    </div>
  );
}