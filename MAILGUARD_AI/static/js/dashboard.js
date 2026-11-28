async function submitEmailScan(text, resultElement, button) {
  resultElement.classList.remove("hidden");
  resultElement.innerHTML = '<p class="muted">Analysing email…</p>';
  if (button) { button.disabled = true; button.textContent = "Scanning…"; }
  try {
    const response = await fetch("/api/scan", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({email_text: text})
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || "Could not scan email.");
    const danger = data.label === "Spam";
    resultElement.innerHTML = `
      <div class="${danger ? "result-danger" : "result-success"}">
        <div class="result-symbol">${danger ? "⚠" : "✓"}</div>
        <h3>${data.label}</h3>
        <p>Estimated threat score</p>
        <div class="score-number">${data.threat_score}%</div>
        <div class="score-track"><div class="score-fill ${danger ? "high" : ""}" style="width:${data.threat_score}%"></div></div>
        <ul class="result-details">${data.details.map(item => `<li>${escapeHtml(item)}</li>`).join("")}</ul>
        <p class="result-method">${escapeHtml(data.method)}</p>
      </div>`;
  } catch (error) {
    resultElement.innerHTML = `<p class="flash error">${escapeHtml(error.message)}</p>`;
  } finally {
    if (button) { button.disabled = false; button.textContent = "⌕ Scan email"; }
  }
}
function escapeHtml(value) {
  return String(value).replace(/[&<>"']/g, ch => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[ch]));
}
document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("quickScanForm");
  if (form) form.addEventListener("submit", event => {
    event.preventDefault();
    const text = document.getElementById("quickEmail").value.trim();
    if (text.length < 5) return alert("Please enter an email message first.");
    submitEmailScan(text, document.getElementById("quickResult"), form.querySelector("button[type=submit]"));
  });
});
