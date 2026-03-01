async function calculateTax() {
    const salary = document.getElementById("salary").value;
    const deduction80c = document.getElementById("deduction80c").value;
    const deduction80d = document.getElementById("deduction80d").value;

    try {
        const response = await fetch("/calculate-tax", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                salary: Number(salary),
                deduction_80c: Number(deduction80c),
                deduction_80d: Number(deduction80d)
            })
        });

        const data = await response.json();
        console.log(data);

        document.getElementById("result").innerHTML = `
            <p>Old Tax: ₹${data.old_tax}</p>
            <p>New Tax: ₹${data.new_tax}</p>
            <p><strong>Recommended: ${data.recommended}</strong></p>
        `;
    } catch (error) {
        console.error("Error:", error);
    }
}
async function askAI() {
    const question = document.getElementById("userQuestion").value;
    const chatBox = document.getElementById("chatBox");

    chatBox.innerHTML += `<div class="message user-message">${question}</div>`;

    document.getElementById("userQuestion").value = "";

    const response = await fetch(`/ask-ai?question=${question}`);
    const data = await response.json();

    chatBox.innerHTML += `<div class="message ai-message">${data.response}</div>`;

    chatBox.scrollTop = chatBox.scrollHeight;
}