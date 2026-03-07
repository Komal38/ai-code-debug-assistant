async function analyzeCode(){

const code=document.getElementById("code").value

const response=await fetch("https://ai-code-debug-assistant.onrender.com/analyze",{
method:"POST",
headers:{
"Content-Type":"application/json"
},
body:JSON.stringify({
code:code
})
})

const data=await response.json()

const result=data.result

// simple parsing
const explanation=result.split("Corrected Code:")[0]
const corrected=result.split("Corrected Code:")[1]?.split("Best Practice:")[0]
const practice=result.split("Best Practice:")[1]

document.getElementById("explanation").innerText=explanation
document.getElementById("corrected").innerText=corrected
document.getElementById("practice").innerText=practice

}