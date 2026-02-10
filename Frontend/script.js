let currentMode = "mcq";

function setMode(mode) {
  currentMode = mode;

  const titles = {
    mcq: "📝 MCQs",
    summary: "📌 Quick Revision Summary",
    important: "⭐ Important Questions"
  };

  document.getElementById("sectionTitle").innerText = titles[mode];
  document.getElementById("output").innerText = "Click generate to load content.";
}

const API_BASE = "http://127.0.0.1:8000";

function showLoading(show) {
  document.getElementById("loading").style.display = show ? "block" : "none";
}

/* ---------------- MCQ GENERATION ---------------- */
async function generateContent() {
  const difficulty = document.getElementById("difficulty").value;
  const studentId = document.getElementById("studentId").value;

  if (!studentId) {
    alert("Enter Student ID");
    return;
  }

  showLoading(true);

  const res = await fetch(`${API_BASE}/study`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      student_id: studentId,
      difficulty: difficulty,
      mode: currentMode
    })
  });

  const data = await res.json();
  showLoading(false);

  document.getElementById("output").innerText = data.answer;
}

/* ---------------- FORMAT MCQs ---------------- */
function formatMCQs(text) {
  const quizDiv = document.getElementById("quiz");
  quizDiv.innerHTML = "";

  const questions = text.split("\n\n");

  questions.forEach((q, i) => {
    const div = document.createElement("div");
    div.className = "mcq";
    div.innerHTML = `<strong>Q${i + 1}.</strong><br>${q}`;
    quizDiv.appendChild(div);
  });
}

/* ---------------- VIEW PROGRESS ---------------- */
async function viewProgress() {
  const studentId = document.getElementById("studentId").value;
  if (!studentId) {
    alert("Enter Student ID");
    return;
  }

  const res = await fetch(`${API_BASE}/analytics/${studentId}`);
  const data = await res.json();

  drawChart(data.average_by_difficulty);
}

/* ---------------- SIMPLE BAR CHART ---------------- */
function drawChart(stats) {
  const canvas = document.getElementById("chart");
  const ctx = canvas.getContext("2d");

  ctx.clearRect(0, 0, canvas.width, canvas.height);

  const labels = ["easy", "medium", "hard"];
  const values = labels.map(l => stats[l] || 0);

  const barWidth = 80;
  const gap = 30;
  const maxHeight = 150;

  labels.forEach((label, i) => {
    const x = 50 + i * (barWidth + gap);
    const barHeight = (values[i] / 100) * maxHeight;

    ctx.fillStyle = "#4f46e5";
    ctx.fillRect(x, 180 - barHeight, barWidth, barHeight);

    ctx.fillStyle = "#000";
    ctx.fillText(label, x + 20, 195);
    ctx.fillText(`${values[i]}%`, x + 20, 170 - barHeight);
  });
}

async function uploadPDF() {
  const fileInput = document.getElementById("pdfFile");
  const statusDiv = document.getElementById("uploadStatus");

  if (!fileInput.files.length) {
    alert("Please select a PDF file");
    return;
  }

  const formData = new FormData();
  formData.append("file", fileInput.files[0]);

  statusDiv.innerText = "⏳ Uploading and processing PDF...";

  try {
    const res = await fetch(`${API_BASE}/upload-pdf`, {
      method: "POST",
      body: formData
    });

    const data = await res.json();

    if (res.ok) {
      statusDiv.innerText = "✅ PDF uploaded and indexed successfully!";
    } else {
      statusDiv.innerText = "❌ Failed to process PDF";
    }
  } catch (err) {
    statusDiv.innerText = "❌ Error uploading PDF";
  }
}

function setApiKey() {
  const key = document.getElementById("apiKey").value;

  if (!key) {
    alert("Please enter an API key");
    return;
  }

  fetch("http://127.0.0.1:8000/set-api-key", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ api_key: key })
  })
    .then(res => res.json())
    .then(data => {
      document.getElementById("apiStatus").innerText = "✅ API key set";
    })
    .catch(() => {
      document.getElementById("apiStatus").innerText = "❌ Failed to set key";
    });
}