const API = "http://127.0.0.1:5000/api";

async function loadDashboard() {
  const res = await fetch(`${API}/dashboard`);
  const data = await res.json();
  document.getElementById("total").innerText = data.total_students;
  document.getElementById("success").innerText = data.success_rate + "%";
  document.getElementById("failure").innerText = data.failure_rate + "%";
  document.getElementById("alerts").innerText = data.dropout_alerts;
}

async function loadDepartments() {
  const res = await fetch(`${API}/departments`);
  const data = await res.json();

  new Chart(document.getElementById("deptChart"), {
    type: "bar",
    data: {
      labels: data.map(x => x.department),
      datasets: [{
        label: "Note moyenne",
        data: data.map(x => x.average_grade)
      }]
    }
  });
}

async function loadRisk() {
  const res = await fetch(`${API}/risk`);
  const data = await res.json();
  const tbody = document.getElementById("riskRows");
  tbody.innerHTML = data.map(x => `
    <tr>
      <td>${x.student_id}</td>
      <td>${x.name}</td>
      <td>${x.department}</td>
      <td>${x.attendance}</td>
      <td>${x.grade}</td>
      <td>${x.dropout_risk}</td>
    </tr>
  `).join("");
}

async function loadCorrelation() {
  const res = await fetch(`${API}/correlation`);
  const data = await res.json();
  document.getElementById("correlationBox").innerHTML = `
    Corrélation note / présence : <b>${data.grade_attendance}</b><br>
    Corrélation note / heures d'étude : <b>${data.grade_study_hours}</b><br>
    Corrélation note / participation : <b>${data.grade_participation}</b>
  `;
}

async function predict() {
  const student = {
    age: 21,
    gender: "M",
    department: "IIR",
    attendance: 82,
    grade: 14.5,
    assignments: 78,
    exam_score: 13.8,
    study_hours: 15,
    internet_usage: 4,
    participation: 75
  };

  const res = await fetch(`${API}/predict`, {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify(student)
  });
  const data = await res.json();
  document.getElementById("predictionResult").innerText = JSON.stringify(data, null, 2);
}

loadDashboard();
loadDepartments();
loadRisk();
loadCorrelation();
