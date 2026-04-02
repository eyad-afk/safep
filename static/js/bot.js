let botr = document.getElementById("botr");
let botinput = document.getElementById("botinput");
let botbutton = document.getElementById("botbutton");

botbutton.addEventListener("click", function() {
    let massage = botinput.value;
    if (massage.length == 0) {
        botr.innerHTML = "Please send something.";
        return; 
    }

    fetch("/bot_m", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ message: massage })
    })
    .then(response => response.json())
    .then(data => {
        botr.innerHTML = data.response;
    })
    .catch(error => {
        console.log(error);
        botr.innerHTML = "An error occurred.";
    });
});