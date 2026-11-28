document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("scannerForm");
  if (!form) return;
  const input = document.getElementById("emailText");
  const count = document.getElementById("charCount");
  const result = document.getElementById("scannerResult");
  const button = document.getElementById("scanButton");
  input.addEventListener("input", () => count.textContent = `${input.value.length} characters`);
  form.addEventListener("reset", () => {
    setTimeout(() => {
      count.textContent = "0 characters";
      result.className = "scanner-result empty-result";
      result.innerHTML = '<div class="empty-shield">?</div><strong>Waiting for email</strong><p>Your detection report will be displayed here.</p>';
    }, 0);
  });
  form.addEventListener("submit", async event => {
    event.preventDefault();
    const text = input.value.trim();
    if (text.length < 5) return alert("Please enter at least 5 characters.");
    result.className = "scanner-result";
    await submitEmailScan(text, result, button);
  });
});
