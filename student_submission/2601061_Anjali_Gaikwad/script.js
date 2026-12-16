
async function add() {

    let num1 = Number(document.getElementById("num1").value);
    let num2 = Number(document.getElementById("num2").value);

    const response = await fetch("http://127.0.0.1:8000/addition", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            a: num1,
            b: num2
        })
    });

    const data = await response.json();

    console.log(data.result);
    document.getElementById("result").innerHTML = "Result: " + data.result;
}


async function sub() {

    let num1 = Number(document.getElementById("num1").value);
    let num2 = Number(document.getElementById("num2").value);

    const response = await fetch("http://127.0.0.1:8000/subtraction", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            a: num1,
            b: num2
        })
    });

    const data = await response.json();

    console.log(data.result);
    document.getElementById("result").innerHTML = "Result: " + data.result;
}


async function mul() {

    let num1 = Number(document.getElementById("num1").value);
    let num2 = Number(document.getElementById("num2").value);

    const response = await fetch("http://127.0.0.1:8000/multiplication", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            a: num1,
            b: num2
        })
    });

    const data = await response.json();

    console.log(data.result);
    document.getElementById("result").innerHTML = "Result: " + data.result;
}


async function div() {

    let num1 = Number(document.getElementById("num1").value);
    let num2 = Number(document.getElementById("num2").value);

    const response = await fetch("http://127.0.0.1:8000/division", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            a: num1,
            b: num2
        })
    });

    const data = await response.json();

    console.log(data);

    document.getElementById("result").innerHTML =
        data.result !== undefined ? data.result : data.error;
}
