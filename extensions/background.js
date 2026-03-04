chrome.runtime.onMessage.addListener((request, sender, sendResponse) => {
  if (request.action === "scanImage") {
    const formData = new FormData();
    formData.append("file", request.file);

    fetch("http://localhost:5000/scan", {
      method: "POST",
      body: formData
    })
    .then(response => response.json())
    .then(data => sendResponse({success: true, data: data}))
    .catch(error => sendResponse({success: false, error: error.message}));

    return true; // Keep the message channel open for sendResponse
  }
});
