
async function calculate(operation) {

    let num1 = Number(document.getElementById("a").value);
    let num2 = Number(document.getElementById("b").value);

    const response = await fetch("http://127.0.0.1:8000/" + operation, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            a: num1,
            b: num2
        })
    });

    const result = await response.json();

    console.log(result);
}
