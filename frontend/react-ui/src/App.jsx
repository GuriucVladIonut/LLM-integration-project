import { useState } from "react";
import axios from "axios";

function App() {
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");
  const [imageUrl, setImageUrl] = useState("");
  const [audioUrl, setAudioUrl] = useState("");
  const [loading, setLoading] = useState(false);

  const API_BASE = "http://localhost:8000";

  const askBackend = async () => {
    if (!question.trim()) return;
    setLoading(true);
    setAnswer("");
    setImageUrl("");
    setAudioUrl("");
    try {
      const res = await axios.post(`${API_BASE}/ask`, { question });
      const reply = res.data.answer;
      setAnswer(reply);

      // cere imagine pentru carte (extrage titlul din răspuns)
      const match = reply.match(/Îți recomand cartea: \*\*(.+?)\*\*/);
      if (match) {
        const title = match[1];
        const imgRes = await axios.get(`${API_BASE}/image/${encodeURIComponent(title)}`, {
          responseType: "blob",
        });
        const imgUrl = URL.createObjectURL(imgRes.data);
        setImageUrl(imgUrl);

        // cere și audio
        const audioRes = await axios.post(
          `${API_BASE}/tts`,
          { text: reply, engine: "pyttsx3", filename: "tts_output.mp3" },
          { responseType: "blob" }
        );
        const audioUrl = URL.createObjectURL(audioRes.data);
        setAudioUrl(audioUrl);
      }
    } catch (err) {
      setAnswer("Eroare: " + err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={{ padding: "20px", maxWidth: "800px", margin: "auto" }}>
      <h1>📚 Smart Librarian</h1>
      <textarea
        value={question}
        onChange={(e) => setQuestion(e.target.value)}
        rows={3}
        style={{ width: "100%" }}
        placeholder="Ex: Vreau o carte despre libertate și control social"
      />
      <br />
      <button onClick={askBackend} disabled={loading}>
        {loading ? "Caut..." : "Cere recomandare"}
      </button>

      {answer && (
        <div style={{ marginTop: "20px", whiteSpace: "pre-line" }}>
          <h3>Răspuns:</h3>
          <p>{answer}</p>
        </div>
      )}

      {imageUrl && (
        <div style={{ marginTop: "20px" }}>
          <h3>Imagine generată:</h3>
          <img src={imageUrl} alt="Book illustration" style={{ maxWidth: "100%" }} />
        </div>
      )}

      {audioUrl && (
        <div style={{ marginTop: "20px" }}>
          <h3>Audio:</h3>
          <audio controls src={audioUrl}></audio>
        </div>
      )}
    </div>
  );
}

export default App;
