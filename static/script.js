function runModel() {

    const file = document.getElementById("fileInput").files[0];

    if(!file){
        alert("Please upload dataset first!");
        return;
    }

    // Fake prediction for demo
    const random = Math.random();

    let resultText = "";

    if(random > 0.5)
        resultText = "Result: PURE ✅";
    else
        resultText = "Result: ADULTERATED ⚠️";

    document.getElementById("result").innerText = resultText;
}
