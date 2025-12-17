document.getElementById("assessmentForm").addEventListener("submit", function(e) {
  e.preventDefault();

  const answers = {};
  for (let i = 1; i <= 12; i++) {
    answers[`q${i}`] = document.getElementById(`q${i}`).value;
  }

  fetch("http://127.0.0.1:5000/analyze", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ answers })
  })
  .then(res => res.json())
  .then(data => {
    localStorage.setItem("analysis", data.analysis);
    window.location.href = "result.html";
  })
  .catch(err => alert("Error connecting to server"));
});
