
document.addEventListener("DOMContentLoaded", function () {

    console.log("PennyWise application loaded successfully!");

    const yearElement = document.getElementById("current-year");

    if (yearElement) {
        yearElement.textContent = new Date().getFullYear();
    }

});
