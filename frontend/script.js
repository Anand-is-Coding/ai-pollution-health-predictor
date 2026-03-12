async function predict(){

let data = {
pm25: parseFloat(document.getElementById("pm25").value),
pm10: parseFloat(document.getElementById("pm10").value),
no2: parseFloat(document.getElementById("no2").value),
co: parseFloat(document.getElementById("co").value),
so2: parseFloat(document.getElementById("so2").value)
}

let response = await fetch("http://127.0.0.1:5000/predict",{
method:"POST",
headers:{
"Content-Type":"application/json"
},
body:JSON.stringify(data)
})

let result = await response.json()

document.getElementById("result").innerHTML =
"Health Risk: " + result.health_risk

}