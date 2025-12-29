import React, { useState } from "react";
import api from "../api"; // your axios instance

const InputText = ({ onQr }) => {
  const [text, setText] = useState("");

  const handleGenerate = async () => {
    if (!text) return;

    try {
      const res = await api.get("/get_qr", {
        params: { text },
        responseType: "blob", // important for images
      });

      const url = URL.createObjectURL(res.data);
      onQr(url);
    } catch (err) {
      console.error(err);
      alert("Failed to generate QR");
    }
  };

  return (
    <div>
      <input
        type="text"
        placeholder="Type something"
        value={text}
        onChange={(e) => setText(e.target.value)}
      />
      <button onClick={handleGenerate}>Generate</button>
    </div>
  );
};

export default InputText;
