const BASE_URL = "http://127.0.0.1:8000";

// Upload PDF
async function uploadFile() {
  const fileInput = document.getElementById("fileInput");
  const file = fileInput.files[0];

  if (!file) {
    alert("Please select a file");
    return;
  }

  const formData = new FormData();
  formData.append("file", file);

  const response = await fetch(`${BASE_URL}/upload`, {
    method: "POST",
    body: formData
  });

  const result = await response.json();
  document.getElementById("uploadStatus").innerText =
    result.status || "Upload successful";
}

// Generate Questions
async function generateQuestions() {
  const topic = document.getElementById("topic").value;

  const response = await fetch(`${BASE_URL}/generate`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      topic: topic,
      number_of_questions: 3,
      difficulty: "easy"
    })
  });

  const data = await response.json();
  const list = document.getElementById("questionsList");
  list.innerHTML = "";

  data.questions.forEach((q) => {
    const li = document.createElement("li");
    li.textContent = q;
    list.appendChild(li);
  });
}

