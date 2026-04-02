let button = document.getElementById("scanb");
let input = document.getElementById("input");
let result = document.getElementById("result");

button.addEventListener("click", function () {
    let url = input.value;
    result.innerText = "Scanning... ⏳"; 

    fetch("/scan", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ url: url })
    })
    .then(res => res.json())
    .then(data => {
        // 1. عرض النتيجة المختصرة في الصفحة
        result.innerText = "Result: " + data.final_result;

        
        let btn = document.createElement("button");
        btn.innerText = "Show Full JSON Report";
        btn.style.display = "block";
        btn.style.marginTop = "10px";
        
        
        result.appendChild(btn);

        
        btn.onclick = function() {
            let reportWindow = window.open(); 
            reportWindow.document.write(`
                <body style="background: #000; color: #0f0; font-family: monospace; padding: 20px;">
                    <h1>Full Scan Report</h1>
                    <hr>
                    <pre>${JSON.stringify(data.json_result, null, 2)}</pre>
                </body>
            `);
        };
    });
});
