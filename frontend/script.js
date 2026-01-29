const API_BASE = "https://flipr-project-pkyd.onrender.com/api";

/* ---------- Landing Page ---------- */

async function loadProjects() {
  const res = await fetch(`${API_BASE}/projects`);
  const data = await res.json();
  const list = document.getElementById("projectsList");
  if (!list) return;

  list.innerHTML = "";
  data.forEach(p => {
    list.innerHTML += `
      <div class="card">
<img src="https://flipr-project-pkyd.onrender.com/uploads/${p.image}">
        <h3>${p.name}</h3>
        <p>${p.description}</p>
        <button>Read More</button>
      </div>
    `;
  });
}

async function loadClients() {
  const res = await fetch(`${API_BASE}/clients`);
  const data = await res.json();
  const list = document.getElementById("clientsList");
  if (!list) return;

  list.innerHTML = "";
  data.forEach(c => {
    list.innerHTML += `
      <div class="card">
        <img src="http://127.0.0.1:5000/uploads/${c.image}">
        <h3>${c.name}</h3>
        <p>${c.description}</p>
        <small>${c.designation}</small>
      </div>
    `;
  });
}

const contactForm = document.getElementById("contactForm");
if (contactForm) {
  contactForm.onsubmit = async (e) => {
    e.preventDefault();
    await fetch(`${API_BASE}/contact`, {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({
        full_name: name.value,
        email: email.value,
        mobile: mobile.value,
        city: city.value
      })
    });
    alert("Contact form submitted!");
    contactForm.reset();
  };
}

async function subscribe() {
  await fetch(`${API_BASE}/subscribe`, {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({ email: subEmail.value })
  });
  alert("Subscribed successfully!");
}

/* ---------- Admin Panel ---------- */

const projectForm = document.getElementById("projectForm");
if (projectForm) {
  projectForm.onsubmit = async (e) => {
    e.preventDefault();
    await fetch(`${API_BASE}/projects`, {
      method: "POST",
      body: new FormData(projectForm)
    });
    alert("Project added!");
    projectForm.reset();
  };
}

const clientForm = document.getElementById("clientForm");
if (clientForm) {
  clientForm.onsubmit = async (e) => {
    e.preventDefault();
    await fetch(`${API_BASE}/clients`, {
      method: "POST",
      body: new FormData(clientForm)
    });
    alert("Client added!");
    clientForm.reset();
  };
}

async function loadContacts() {
  const res = await fetch(`${API_BASE}/contact`);
  const data = await res.json();
  const list = document.getElementById("contactList");
  if (!list) return;

  list.innerHTML = "";
  data.forEach(c => {
    list.innerHTML += `<li>${c.full_name} | ${c.email} | ${c.mobile} | ${c.city}</li>`;
  });
}

async function loadSubscribers() {
  const res = await fetch(`${API_BASE}/subscribe`);
  const data = await res.json();
  const list = document.getElementById("subList");
  if (!list) return;

  list.innerHTML = "";
  data.forEach(s => {
    list.innerHTML += `<li>${s.email}</li>`;
  });
}

/* ---------- Init ---------- */
loadProjects();
loadClients();
loadContacts();
loadSubscribers();
