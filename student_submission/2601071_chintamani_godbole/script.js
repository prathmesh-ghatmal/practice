
async function calculate(operation) {

    // Get input values
    let num1 = document.getElementById("num1").value;
    let num2 = document.getElementById("num2").value;

    // Check empty inputs
    if (num1 === "" || num2 === "") {
        document.getElementById("result").innerHTML =
            "Please enter both numbers";
        return;
    }

    // Send request to FastAPI
    let response = await fetch("http://127.0.0.1:8000/" + operation, {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({
            num1: Number(num1),
            num2: Number(num2)
        })

    });

    // Get response from FastAPI
    let data = await response.json();

    // Display result
    if (data.error) {
        document.getElementById("result").innerHTML = data.error;
    }
    else {
        document.getElementById("result").innerHTML =
            "Result: " + data.result;
    }

    console.log(data);
}
