import React, { useState } from "react";
import InputText from "./components/input_text";
import "./App.css";

function App() {
  const [qrUrl, setQrUrl] = useState(null);

  return (
    <div style={{ padding: 40 }}>
      <h1>QR Generator</h1>
      <InputText onQr={setQrUrl} />

      {qrUrl && (
        <div>
          <img src={qrUrl} alt="QR Code" />
          <br />
          <a href={qrUrl} download="qr.png">Download QR</a>
        </div>
      )}
    </div>
  );
}

export default App;
