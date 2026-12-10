async function addNumbers() {

    let a = document.getElementById("num1").value;
    let b = document.getElementById("num2").value;

    let response = await fetch("http://127.0.0.1:8000/add?a=" + a + "&b=" + b);

    let data = await response.json();

    document.getElementById("result").innerHTML = data.result;
}