async function analyzeURL() {
    const url = document.getElementById("urlInput").value;

    const response = await fetch("http://127.0.0.1:5000/analyze_url", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({url: url})
    });

    const data = await response.json();
    document.getElementById("urlResult").innerText = JSON.stringify(data, null, 2);
}

async function analyzeEmail() {
    const email = document.getElementById("emailInput").value;

    const response = await fetch("http://127.0.0.1:5000/analyze_email", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({email: email})
    });

    const data = await response.json();
    document.getElementById("emailResult").innerText = JSON.stringify(data, null, 2);
}

document.getElementById("simForm")?.addEventListener("submit", async function(e) {
    e.preventDefault();

    const data = {
        username: document.getElementById("username").value,
        password: document.getElementById("password").value,
        user_agent: navigator.userAgent,
        timestamp: new Date().toISOString()
    };

    await fetch("http://127.0.0.1:5000/capture", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify(data)
    });

    document.getElementById("result").innerText =
        "Credentials captured for training analysis (not real).";
});
