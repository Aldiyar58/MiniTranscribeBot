// static/app.js

let currentJobId = null;
let historyData = [];

// login
async function login() {
  const email = document.getElementById("email").value;
  const password = document.getElementById("password").value;

  const res = await fetch("/auth/login", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    credentials: "include",
    body: JSON.stringify({email, password})
  });

  if (res.ok) {
    window.location = "/dashboard";
  } else {
    alert("Login failed");
  }
}

// register
async function register() {
  const email = document.getElementById("email").value;
  const password = document.getElementById("password").value;

  const res = await fetch("/auth/register", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    credentials: "include",
    body: JSON.stringify({email, password})
  });

  if (res.ok) {
    window.location = "/login";
  } else {
    alert("Register failed");
  }
}

// upload and job start
async function upload() {
  const file = document.getElementById("file").files[0];

  const form = new FormData();
  form.append("audio", file);

  const res = await fetch("/jobs", {
    method: "POST",
    credentials: "include",
    body: form
  });

  const data = await res.json();
  currentJobId = data.job_id;

  document.getElementById("jobStatus").innerText = "Processing...";

  pollJob();
}

// polling
async function pollJob() {
  const interval = setInterval(async () => {

    const res = await fetch(`/jobs/${currentJobId}`, {
      credentials: "include"
    });

    const data = await res.json();

    if (data.status === "processing") {
      document.getElementById("jobStatus").innerText = "Processing...";
    }

    if (data.status === "done") {
      clearInterval(interval);

      document.getElementById("jobStatus").innerText = "Done";

      document.getElementById("output").innerText =
        JSON.stringify(data.report, null, 2);

      loadHistory();
      loadUsage();
    }

    if (data.status === "failed") {
      clearInterval(interval);
      document.getElementById("jobStatus").innerText = "Failed";
    }

  }, 2000);
}

// usage
async function loadUsage() {
  const res = await fetch("/me/usage", {
    credentials: "include"
  });

  const data = await res.json();

  document.getElementById("usage").innerText =
    `${data.used_minutes} / ${data.limit_minutes} min`;
}

// history
async function loadHistory() {
  const res = await fetch("/jobs/user/history", {
    credentials: "include"
  });

  historyData = await res.json();
  renderHistory(historyData);
}

// rendering history and search
function renderHistory(data) {
  const container = document.getElementById("history");
  container.innerHTML = "";

  data.forEach(item => {
    const div = document.createElement("div");
    div.className = "card";

    div.innerHTML = `
      <b>${item.title || "Untitled"}</b><br>
      <small>${item.created_at}</small>
      <button onclick="openJob('${item.id}')">Open</button>
    `;

    container.appendChild(div);
  });
}

function filterHistory() {
  const q = document.getElementById("search").value.toLowerCase();

  const filtered = historyData.filter(x =>
    (x.title || "").toLowerCase().includes(q)
  );

  renderHistory(filtered);
}

// open job
async function openJob(id) {
  const res = await fetch(`/jobs/${id}`, {
    credentials: "include"
  });

  const data = await res.json();

  document.getElementById("output").innerText =
    JSON.stringify(data.report, null, 2);
}

// logout
async function logout() {
  await fetch("/auth/logout", {
    credentials: "include"
  });

  window.location = "/login";
}
