// function calculate()
// {
//    const num1=Number(document.getElementById("num1").value);                #for see the number on calculator
//    console.log(num1);


// }


async function calculateAdd() {

    const num1 = Number(document.getElementById("num1").value);
    const num2 = Number(document.getElementById("num2").value);

    const response = await fetch("http://127.0.0.1:8000/add", {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
        },
        body: JSON.stringify({
            a: num1,
            b: num2,
        }),
    });

    const data = await response.json();

    document.getElementById("result").innerText =
        data.result ?? data.error;
}


async function calculateSub() {

    const num1 = Number(document.getElementById("num1").value);
    const num2 = Number(document.getElementById("num2").value);

    const response = await fetch("http://127.0.0.1:8000/sub", {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
        },
        body: JSON.stringify({
            a: num1,
            b: num2,
        }),
    });

    const data = await response.json();

    document.getElementById("result").innerText =
        data.result ?? data.error;
}


async function calculateMul() {

    const num1 = Number(document.getElementById("num1").value);
    const num2 = Number(document.getElementById("num2").value);

    const response = await fetch("http://127.0.0.1:8000/mul", {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
        },
        body: JSON.stringify({
            a: num1,
            b: num2,
        }),
    });

    const data = await response.json();

    document.getElementById("result").innerText =
        data.result ?? data.error;
}


async function calculateDiv() {

    const num1 = Number(document.getElementById("num1").value);
    const num2 = Number(document.getElementById("num2").value);

    const response = await fetch("http://127.0.0.1:8000/div", {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
        },
        body: JSON.stringify({
            a: num1,
            b: num2,
        }),
    });

    const data = await response.json();

    document.getElementById("result").innerText =
        data.result ?? data.error;
}


