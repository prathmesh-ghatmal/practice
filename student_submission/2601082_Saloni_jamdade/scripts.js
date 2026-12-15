async function add() {
    a = Number(document.getElementById("a").value);
    b = Number(document.getElementById("b").value);
    const response=await fetch("http://127.0.0.1:8000/add",{
        method:"POST",
        headers:{
            "content-type":"application/json",
        },
        body: JSON.stringify({
            a:a,
            b:b,
        }),
    })
        const data=await response.json();
        document.getElementById("result").innerHTML = data.message;
}
// function subtract() {
//     let a = Number(document.getElementById("a").value);
//     let b = Number(document.getElementById("b").value);

//     document.getElementById("result").innerHTML = a - b;
// }

// function multiply() {
//     let a = Number(document.getElementById("a").value);
//     let b = Number(document.getElementById("b").value);

//     document.getElementById("result").innerHTML = a * b;
// }

// function divide() {
//     let a = Number(document.getElementById("a").value);
//     let b = Number(document.getElementById("b").value);

//     document.getElementById("result").innerHTML = a / b;
// }