// Welcome Message
window.onload = function () {
    console.log("🌙 Sleep Quality Predictor Loaded Successfully");
};

// Smooth Scroll
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener("click", function (e) {
        e.preventDefault();
        document.querySelector(this.getAttribute("href")).scrollIntoView({
            behavior: "smooth"
        });
    });
});

// Button Animation
const buttons = document.querySelectorAll(".btn");

buttons.forEach(button => {

    button.addEventListener("mouseover", () => {

        button.style.transform = "scale(1.05)";

        button.style.transition = ".3s";

    });

    button.addEventListener("mouseleave", () => {

        button.style.transform = "scale(1)";

    });

});

// Loading Effect
function showLoading(){

    document.body.style.cursor="wait";

    setTimeout(()=>{

        document.body.style.cursor="default";

    },1500);

}

// Call Loading on Form Submit
const form=document.querySelector("form");

if(form){

form.addEventListener("submit",showLoading);

}

// Greeting
const hour=new Date().getHours();

if(hour<12){

console.log("Good Morning 🌞");

}

else if(hour<18){

console.log("Good Afternoon 🌤");

}

else{

console.log("Good Evening 🌙");

}