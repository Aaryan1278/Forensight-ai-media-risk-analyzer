document.addEventListener('DOMContentLoaded', function() {
  const scanBtn = document.getElementById("scanBtn");
  const fileInput = document.getElementById("imageInput");
  const loader = document.getElementById("loader");
  const resultDiv = document.getElementById("result");

  if (!scanBtn) {
    console.error("Scan button not found!");
    return;
  }

  scanBtn.addEventListener("click", async () => {
    const file = fileInput.files[0];

    if (!file) {
      resultDiv.innerHTML = '<p style="color: orange;">⚠️ Please select an image first</p>';
      return;
    }

    loader.classList.remove("hidden");
    resultDiv.innerHTML = "";

    try {
      const formData = new FormData();
      formData.append("file", file);

      const response = await fetch("http://localhost:5000/scan", {
        method: "POST",
        body: formData
      });

      if (!response.ok) {
        throw new Error(`Server error: ${response.status}`);
      }

      const result = await response.json();

      if (result.error) {
        resultDiv.innerHTML = `<p style="color: red;">❌ Error: ${result.error}</p>`;
      } else {
        let warningHtml = "";
        if (result.warning) {
          warningHtml = `<p style="color: orange; font-size: 12px;">⚠️ ${result.warning}</p>`;
        }
        resultDiv.innerHTML = `
          <div class="result-card">
            <h2>✅ Analysis Done</h2>
            ${warningHtml}
            <p><strong>🤖 AI Probability:</strong> <span style="color: #60a5fa;">${result.ai_probability}%</span></p>
            <p><strong>📊 Metadata Score:</strong> <span style="color: #60a5fa;">${result.metadata_score}</span></p>
            <p><strong>⚠️ Risk Level:</strong> <span class="risk-${result.risk_level.toLowerCase()}">${result.risk_level}</span></p>
            <p><strong>📈 Confidence:</strong> <span style="color: #60a5fa;">${result.confidence}%</span></p>
          </div>
        `;
      }
    } catch (error) {
      console.error("Error:", error);
      resultDiv.innerHTML = `
        <p style="color: red;">
          ❌ Error: ${error.message}<br>
          <small>Make sure API is running on port 5000</small>
        </p>
      `;
    } finally {
      loader.classList.add("hidden");
    }
  });
});