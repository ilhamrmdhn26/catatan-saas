const list = document.getElementById("list");
const input = document.getElementById("text");

async function load() {
  const res = await fetch("/api/notes");
  const notes = await res.json();
  list.innerHTML = "";
  notes.forEach(n => {
    const li = document.createElement("li");
    li.textContent = n.text;
    const del = document.createElement("button");
    del.textContent = "Hapus";
    del.onclick = async () => { await fetch("/api/notes/" + n.id, { method: "DELETE" }); load(); };
    li.appendChild(del);
    list.appendChild(li);
  });
}

document.getElementById("add").onclick = async () => {
  if (!input.value.trim()) return;
  await fetch("/api/notes", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ text: input.value })
  });
  input.value = "";
  load();
};
load();
