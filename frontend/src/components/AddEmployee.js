import React, { useRef, useState } from "react";
import axios from "axios";

const API_URL = "http://localhost:8000";


export default function AddEmployee() {
  const videoRef = useRef(null);
  const canvasRef = useRef(null);
  const [empId, setEmpId] = useState("");
  const [name, setName] = useState("");
  const [cameraActive, setCameraActive] = useState(false);

  const [blobImage, setBlobImage] = useState(null);        // IMPORTANT
  const [previewUrl, setPreviewUrl] = useState(null);

  const [message, setMessage] = useState({ text: "", type: "" });
  const streamRef = useRef(null);

  const startCamera = async () => {
    setMessage({ text: "", type: "" });

    try {
      const stream = await navigator.mediaDevices.getUserMedia({
        video: { facingMode: "user" },
        audio: false,
      });

      streamRef.current = stream;
      videoRef.current.srcObject = stream;
      await videoRef.current.play();
      setCameraActive(true);

      setBlobImage(null);
      setPreviewUrl(null);
    } catch (err) {
      setMessage({ text: err.message, type: "error" });
      setCameraActive(false);
    }
  };

  const stopCamera = () => {
    try {
      const s = streamRef.current;
      if (s && s.getTracks) s.getTracks().forEach((t) => t.stop());
    } catch {}
    streamRef.current = null;
    if (videoRef.current) videoRef.current.srcObject = null;
    setCameraActive(false);
  };

  const capture = () => {
    setMessage({ text: "", type: "" });

    const video = videoRef.current;
    const canvas = canvasRef.current;

    canvas.width = video.videoWidth;
    canvas.height = video.videoHeight;

    const ctx = canvas.getContext("2d");
    ctx.drawImage(video, 0, 0);

    canvas.toBlob(
      (blob) => {
        if (!blob) {
          setMessage({ text: "Capture failed.", type: "error" });
          return;
        }

        setBlobImage(blob);                                 // IMPORTANT
        setPreviewUrl(URL.createObjectURL(blob));
        setMessage({ text: "Image captured. Click Save.", type: "info" });
      },
      "image/jpeg",
      0.9
    );
  };

  const handleSave = async () => {
    setMessage({ text: "", type: "" });

    if (!empId.trim() || !name.trim()) {
      setMessage({ text: "Enter Employee ID & Name.", type: "error" });
      return;
    }

    if (!blobImage) {
      setMessage({ text: "Capture image first.", type: "error" });
      return;
    }

    try {
      const form = new FormData();
      form.append("emp_id", empId);
      form.append("name", name);
      form.append("image", blobImage, `${empId}.jpg`);

      const r = await axios.post(`${API_URL}/api/employees/add`, form, {
        timeout: 120000      // IMPORTANT
      });

      if (r.data.success) {
        setMessage({ text: "Employee saved.", type: "success" });

        setEmpId("");
        setName("");
        setBlobImage(null);
        setPreviewUrl(null);
        stopCamera();
      } else {
        setMessage({ text: r.data.message || "Upload failed.", type: "error" });
      }

    } catch (err) {
      let msg = err.message;
      if (err.response && err.response.data) msg = err.response.data.message;
      setMessage({ text: "Upload failed: " + msg, type: "error" });
    }
  };

  React.useEffect(() => () => stopCamera(), []);

  const inputStyle = {
    width: "100%",
    padding: "8px",
    borderRadius: "6px",
    border: "1px solid #ccc",
    fontSize: "14px",
  };
  const buttonStyle = {
    padding: "8px 14px",
    borderRadius: "6px",
    border: "none",
    cursor: "pointer",
    fontSize: "14px",
    backgroundColor: "#007bff",
    color: "#fff",
    transition: "background-color 0.2s",
  };
  const buttonDisabledStyle = {
    ...buttonStyle,
    backgroundColor: "#aaa",
    cursor: "not-allowed",
  };

  return (
    <div
      style={{
        maxWidth: 760,
        margin: "20px auto",
        padding: 20,
        background: "#f9f9f9",
        borderRadius: 8,
        boxShadow: "0 2px 6px rgba(0,0,0,0.1)",
      }}
    >
      <h2 style={{ marginBottom: 16, color: "#333", textAlign: "center" }}>
        Add Employee
      </h2>

      <div style={{ marginBottom: 12 }}>
        <label style={{ display: "block", marginBottom: 6, fontWeight: "bold" }}>
          Employee ID
        </label>
        <input style={inputStyle} value={empId} onChange={(e) => setEmpId(e.target.value)} />
      </div>

      <div style={{ marginBottom: 12 }}>
        <label style={{ display: "block", marginBottom: 6, fontWeight: "bold" }}>
          Employee Name
        </label>
        <input style={inputStyle} value={name} onChange={(e) => setName(e.target.value)} />
      </div>

      <div style={{ display: "flex", gap: 10, flexWrap: "wrap", marginBottom: 16 }}>
        <button type="button" style={buttonStyle} onClick={startCamera}>
          Start Camera
        </button>

        <button
          type="button"
          style={cameraActive ? buttonStyle : buttonDisabledStyle}
          onClick={capture}
          disabled={!cameraActive}
        >
          Capture
        </button>

        <button
          type="button"
          style={cameraActive ? buttonStyle : buttonDisabledStyle}
          onClick={stopCamera}
          disabled={!cameraActive}
        >
          Stop Camera
        </button>

        <button
          type="button"
          style={{ ...buttonStyle, backgroundColor: "#28a745" }}
          onClick={handleSave}
        >
          Save
        </button>
      </div>

      <div style={{ display: "flex", gap: 16, flexWrap: "wrap" }}>
        <div style={{ flex: 1 }}>
          <div style={{ border: "1px solid #ddd", padding: 8, borderRadius: 6, background: "#fff" }}>
            <video
              ref={videoRef}
              style={{ width: "100%", maxHeight: 360, borderRadius: 6 }}
              autoPlay
              playsInline
              muted
            />
          </div>
        </div>

        <div style={{ width: 320 }}>
          <div
            style={{
              border: "1px solid #ddd",
              padding: 8,
              borderRadius: 6,
              minHeight: 240,
              display: "flex",
              alignItems: "center",
              justifyContent: "center",
              background: "#fff",
            }}
          >
            {previewUrl ? (
              <img src={previewUrl} alt="preview" style={{ width: "100%", borderRadius: 6 }} />
            ) : (
              <div style={{ color: "#777", fontStyle: "italic" }}>
                Captured preview will appear here
              </div>
            )}
          </div>
        </div>
      </div>

      <canvas ref={canvasRef} style={{ display: "none" }} />

      {message.text && (
        <div
          style={{
            marginTop: 16,
            fontWeight: "bold",
            color:
              message.type === "error"
                ? "red"
                : message.type === "success"
                ? "green"
                : "#333",
          }}
        >
          {message.text}
        </div>
      )}
    </div>
  );
}
