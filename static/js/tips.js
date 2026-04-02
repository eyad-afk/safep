document.addEventListener('DOMContentLoaded', function () {
    alert("JavaScript شغال");

    const title = document.getElementById("title");
    const content = document.getElementById("content");
    const title2 = document.getElementById("t2");
    const content2 = document.getElementById("c2");
    const t3 = document.getElementById("t3");
    const c3 = document.getElementById("c3");

    if (!title || !content || !title2 || !content2) {
        console.error(" there is an error >_< ");
        return;
    }

    title.addEventListener("click", function() {
        if (content.style.display === "none") {
            content.style.display = "block";
        } else {
            content.style.display = "none";
        }
    });


        title2.addEventListener("click", function() {
    if (content2.style.display === "none") {
        content2.style.display = "block";
    } else {
        content2.style.display = "none";
    }
    });

    t3.addEventListener("click",function(){
        if (c3.style.display==="none"){
            c3.style.display="block";
        }else{
            c3.style.display="none";
        }
        });


    });
