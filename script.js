
document.getElementById("contactForm").addEventListener("submit", async function(event) {
    event.preventDefault();

    const name = document.getElementById("name").value;
    const email = document.getElementById("email").value;
    const message = document.getElementById("message").value;

    try {
        const response = await fetch("http://127.0.0.1:8000/api/contact/", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                name: name,
                email: email,
                message: message
            })
        });

        const result = await response.json();

        document.getElementById("formStatus").textContent = result.message || result.error;

        if (response.ok) {
            document.getElementById("contactForm").reset();
        }
    } catch (error) {
        document.getElementById("formStatus").textContent = "Unable to send message.";
    }
});
