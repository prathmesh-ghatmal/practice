async function demo() {
    num1= Number(document.getElementById("num1").value);
    num1= Number(document.getElementById("num2").value);
    const response = await fetch("http://127.0.0.1:8000/add",{
        methid : "POST",

    })

}