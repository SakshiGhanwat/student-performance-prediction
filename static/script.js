// const response = await fetch("http://127.0.0.1:8000/predict", {
//     method: "POST",
//     headers: {
//         "Content-Type": "application/json"
//     },
//     body: JSON.stringify(data)
// });

// const output = await response.json();

// if (!response.ok) {
//     throw new Error(output.detail || "Prediction failed");
// }

// result.innerText =
//     "Predicted Marks: " + output.predicted_marks + " / 100";


const form = document.getElementById("predictionForm");

form.addEventListener("submit", async function(event) {

    event.preventDefault();

    const result = document.getElementById("result");

    const data = {
        study_hours: Number(document.getElementById("study_hours").value),
        attendance: Number(document.getElementById("attendance").value),
        previous_marks: Number(document.getElementById("previous_marks").value),
        sleep_hours: Number(document.getElementById("sleep_hours").value)
    };

    try {

        const response = await fetch("/predict", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(data)
        });

        const output = await response.json();

        if (!response.ok) {
            throw new Error(JSON.stringify(output.detail || output));
        }

        result.innerHTML = `
            <h2>Prediction Result</h2>
            <h1>${output.predicted_marks} / 100</h1>
        `;

    } catch (error) {

        result.innerText = "Error: " + error.message;

    }

});