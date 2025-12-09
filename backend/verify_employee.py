import React, { useEffect, useState } from "react";
import {
  TextField,
  Button,
  Grid,
  Card,
  CardContent,
  Typography,
  Snackbar,
  Alert,
  MenuItem,
} from "@mui/material";
import WebcamCapture from "./WebcamCapture";
import axios from "axios";

export default function VerifyEmployee() {
  const [employees, setEmployees] = useState([]);
  const [selectedEmp, setSelectedEmp] = useState("");

  const [showCam, setShowCam] = useState(false);

  const [capturedBlob, setCapturedBlob] = useState(null);
  const [capturedDataUrl, setCapturedDataUrl] = useState("");

  const [uploadedFile, setUploadedFile] = useState(null);
  const [uploadedPreview, setUploadedPreview] = useState("");

  const [result, setResult] = useState({
    open: false,
    text: "",
    severity: "info",
  });

  // Load list of employees
  useEffect(() => {
    async function loadEmployees() {
      try {
        const res = await axios.get("http://localhost:8000/api/employees/list");
        if (res.data && res.data.success) {
          setEmployees(res.data.employees || []);
        }
      } catch (err) {
        console.error(err);
      }
    }
    loadEmployees();
  }, []);

  // Handle webcam capture
  const onCapture = ({ blob, dataUrl }) => {
    setCapturedBlob(blob);
    setCapturedDataUrl(dataUrl);

    // Reset upload image if captured
    setUploadedFile(null);
    setUploadedPreview("");

    setShowCam(false);

    setResult({
      open: true,
      text: "Captured image. Click Verify.",
      severity: "info",
    });
  };

  const handleOpenCam = () => {
    if (!selectedEmp) {
      setResult({
        open: true,
        text: "Select an employee first.",
        severity: "warning",
      });
      return;
    }
    setShowCam(true);
  };

  // Handle upload image
  const handleUpload = (e) => {
    const file = e.target.files[0];
    if (!file) return;

    setUploadedFile(file);
    setUploadedPreview(URL.createObjectURL(file));

    // Reset webcam capture if uploaded
    setCapturedBlob(null);
    setCapturedDataUrl("");

    setResult({
      open: true,
      text: "Image uploaded. Click Verify.",
      severity: "info",
    });
  };

  // Verify employee
  const handleVerify = async () => {
    if (!selectedEmp) {
      setResult({
        open: true,
        text: "Please select an employee.",
        severity: "warning",
      });
      return;
    }

    if (!capturedBlob && !uploadedFile) {
      setResult({
        open: true,
        text: "Capture or Upload an image first.",
        severity: "warning",
      });
      return;
    }

    const form = new FormData();
    form.append("emp_id", selectedEmp);

    if (capturedBlob) {
      form.append("live_image", capturedBlob, `live_${selectedEmp}.jpg`);
    } else if (uploadedFile) {
      form.append("live_image", uploadedFile);
    }

    try {
      const res = await axios.post(
        "http://localhost:8000/api/employees/verify",
        form,
        {
          headers: { "Content-Type": "multipart/form-data" },
          timeout: 120000,
        }
      );

      if (!res.data || !res.data.success) {
        setResult({
          open: true,
          text: res.data?.message || "Verification failed",
          severity: "error",
        });
        return;
      }

      if (res.data.match) {
        setResult({
          open: true,
          text: `Match (distance: ${res.data.distance?.toFixed(4)})`,
          severity: "success",
        });
      } else {
        setResult({
          open: true,
          text: `Not Match (distance: ${res.data.distance?.toFixed(4)})`,
          severity: "error",
        });
      }
    } catch (err) {
      console.error(err);
      setResult({
        open: true,
        text: "Verification failed. Check backend.",
        severity: "error",
      });
    }
  };

  return (
    <Grid container spacing={3} style={{ marginTop: 16 }}>
      {/* LEFT SIDE */}
      <Grid item xs={12} md={6}>
        <Card>
          <CardContent>
            <Typography variant="h6">Verify Employee</Typography>

            {/* Select Employee */}
            <div style={{ marginTop: 16 }}>
              <TextField
                select
                fullWidth
                label="Select Employee"
                value={selectedEmp}
                onChange={(e) => setSelectedEmp(e.target.value)}
              >
                <MenuItem value="">-- select --</MenuItem>
                {employees.map((emp) => (
                  <MenuItem key={emp.emp_id} value={emp.emp_id}>
                    {emp.emp_id} - {emp.name}
                  </MenuItem>
                ))}
              </TextField>
            </div>

            {/* Webcam + Upload buttons */}
            <div style={{ marginTop: 16, display: "flex", gap: 12 }}>
              <Button variant="outlined" onClick={handleOpenCam}>
                Open Webcam
              </Button>

              <Button variant="contained" component="label">
                Upload Image
                <input
                  hidden
                  type="file"
                  accept="image/*"
                  onChange={handleUpload}
                />
              </Button>

              <Button variant="contained" onClick={handleVerify}>
                Verify
              </Button>
            </div>

            {/* Webcam */}
            {showCam && (
              <WebcamCapture
                onCapture={onCapture}
                captureLabel="Capture Live Image"
              />
            )}
          </CardContent>
        </Card>
      </Grid>

      {/* RIGHT SIDE: Preview */}
      <Grid item xs={12} md={6}>
        <Card>
          <CardContent>
            <Typography variant="h6">Image Preview</Typography>

            <div style={{ marginTop: 12 }}>
              {capturedDataUrl ? (
                <img
                  src={capturedDataUrl}
                  alt="Captured Preview"
                  style={{ width: "100%", borderRadius: 6 }}
                />
              ) : uploadedPreview ? (
                <img
                  src={uploadedPreview}
                  alt="Uploaded Preview"
                  style={{ width: "100%", borderRadius: 6 }}
                />
              ) : (
                <div
                  style={{
                    height: 280,
                    display: "flex",
                    alignItems: "center",
                    justifyContent: "center",
                    color: "#777",
                    border: "1px dashed #aaa",
                    borderRadius: 6,
                  }}
                >
                  No image selected
                </div>
              )}
            </div>
          </CardContent>
        </Card>
      </Grid>

      {/* Snackbar */}
      <Snackbar
        open={result.open}
        autoHideDuration={4000}
        onClose={() => setResult({ ...result, open: false })}
      >
        <Alert
          severity={result.severity}
          onClose={() => setResult({ ...result, open: false })}
        >
          {result.text}
        </Alert>
      </Snackbar>
    </Grid>
  );
}  

