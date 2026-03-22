async function generateReply() {
    const btn = document.getElementById("generateBtn");
    const output = document.getElementById("output");

    btn.innerText = "Generating...";
    btn.disabled = true;

    const email = document.getElementById("emailInput").value;
    const tone = document.getElementById("toneSelect").value;

    try {
        const response = await fetch("/generate", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ email, tone })
        });

        const data = await response.json();
        output.value = data.reply;

    } catch (error) {
        output.value = "Error connecting to server.";
    }

    btn.innerText = "Generate Reply";
    btn.disabled = false;
}

function copyText() {
    const output = document.getElementById("output");
    output.select();
    document.execCommand("copy");
    alert("Copied!");
}

function newEmail() {
    document.getElementById("emailInput").value = "";
    document.getElementById("output").value = "";
    document.getElementById("toneSelect").value = "professional";
}
