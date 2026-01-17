let currentQuizId = null;
let history = [];

function toggleTheme() {
  document.body.classList.toggle("light");
  document.body.classList.toggle("dark");
}

/* TYPING EFFECT */
function typeText(el, text) {
  el.innerText = "";
  let i = 0;
  const interval = setInterval(() => {
    el.innerText += text[i];
    i++;
    if (i === text.length) clearInterval(interval);
  }, 20);
}

/* PDF */
async function uploadPDF() {
  const file = document.getElementById("pdfFile").files[0];
  if (!file) return alert("Select a PDF");

  const fd = new FormData();
  fd.append("file", file);

  document.getElementById("uploadStatus").innerText = "Uploading…";

  await fetch("http://127.0.0.1:8000/upload/pdf", {
    method: "POST",
    body: fd,
  });

  document.getElementById("uploadStatus").innerText = "PDF ready";
}

/* ASK */
async function askQuestion() {
  const q = document.getElementById("questionInput").value;
  if (!q) return;

  history.unshift(q);
  renderHistory();

  const box = document.getElementById("answerBox");
  box.classList.remove("hidden");
  box.innerText = "Thinking…";

  const res = await fetch(
    `http://127.0.0.1:8000/ask?question=${encodeURIComponent(q)}`,
    { method: "POST" }
  );
  const data = await res.json();

  typeText(box, data.answer || "No answer");
}

function renderHistory() {
  const ul = document.getElementById("historyList");
  ul.innerHTML = "";
  history.slice(0, 6).forEach(q => {
    const li = document.createElement("li");
    li.innerText = q;
    ul.appendChild(li);
  });
}

/* QUIZ */
async function startQuiz() {
  document.getElementById("quizLoader").classList.remove("hidden");
  document.getElementById("quizForm").innerHTML = "";
  document.getElementById("progressBar").style.width = "0%";
  document.querySelector(".progress").classList.add("hidden");

  const res = await fetch("http://127.0.0.1:8000/quiz/start?n=3", {
    method: "POST",
  });
  const data = await res.json();

  document.getElementById("quizLoader").classList.add("hidden");

  currentQuizId = data.quiz_id;
  const form = document.getElementById("quizForm");

  data.questions.forEach((q, i) => {
    const div = document.createElement("div");
    div.innerHTML = `<p>${q.id}. ${q.question}</p>`;
    for (const k in q.options) {
      div.innerHTML += `
        <label>
          <input type="radio" name="${q.id}" value="${k}" onclick="updateProgress()"/>
          ${k}: ${q.options[k]}
        </label>
      `;
    }
    form.appendChild(div);
  });

  document.getElementById("submitQuizBtn").classList.remove("hidden");
  document.querySelector(".progress").classList.remove("hidden");
}

function updateProgress() {
  const total = document.querySelectorAll("input[type=radio]").length / 4;
  const answered = new Set(
    [...document.querySelectorAll("input[type=radio]:checked")].map(i => i.name)
  ).size;

  document.getElementById("progressBar").style.width =
    `${(answered / total) * 100}%`;
}

async function submitQuiz(e) {
  e.preventDefault();

  const answers = {};
  document.querySelectorAll("input[type=radio]:checked").forEach(i => {
    answers[i.name] = i.value;
  });

  const res = await fetch(
    `http://127.0.0.1:8000/quiz/submit?quiz_id=${currentQuizId}`,
    {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(answers),
    }
  );

  const data = await res.json();
  document.getElementById("scoreBox").innerText =
    `Score: ${data.score}/${data.total}`;
}
