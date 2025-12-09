import React, { useRef, useEffect, useCallback } from "react";
import Webcam from "react-webcam";
import { Button } from "@mui/material";

/**
 * Lightweight wrapper around react-webcam.
 * Props:
 * - onCapture({ blob, dataUrl })
 * - captureLabel (string)
 */

const videoConstraints = {
  width: 640,
  height: 480,
  facingMode: "user",
};

export default function WebcamCapture({ onCapture, captureLabel = "Capture" }) {
  const webcamRef = useRef(null);

  const handleCapture = useCallback(async () => {
    if (!webcamRef.current) return;
    const dataUrl = webcamRef.current.getScreenshot();
    if (!dataUrl) {
      alert("Cannot capture from camera. Check permissions.");
      return;
    }
    const res = await fetch(dataUrl);
    const blob = await res.blob();
    onCapture({ blob, dataUrl });
  }, [onCapture]);

  return (
    <div style={{ textAlign: "center", marginTop: 12 }}>
      <Webcam
        audio={false}
        ref={webcamRef}
        screenshotFormat="image/jpeg"
        videoConstraints={videoConstraints}
        style={{ borderRadius: 8, width: "100%", maxWidth: 640 }}
      />
      <div style={{ marginTop: 8 }}>
        <Button variant="contained" onClick={handleCapture}>
          {captureLabel}
        </Button>
      </div>
    </div>
  );
}
