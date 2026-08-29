document.addEventListener("DOMContentLoaded", function () {

    const form = document.querySelector("form");
    const fileInput = document.getElementById("Resume");
    const textarea = document.querySelector("textarea");
    const button = document.querySelector("button");

    // Allowed file types
    const allowedExtensions = ["pdf", "docx"];


    // File validation
    fileInput.addEventListener("change", function () {

        const file = this.files[0];

        if (!file) {
            return;
        }

        const fileName = file.name;
        const extension = fileName
            .split(".")
            .pop()
            .toLowerCase();

        if (!allowedExtensions.includes(extension)) {

            alert(
                "Invalid file type.\nPlease upload PDF or DOCX only."
            );

            this.value = "";
            return;
        }

    });


    // Form validation
    form.addEventListener("submit", function (event) {

        const file = fileInput.files[0];
        const jobDescription = textarea.value.trim();

        if (!file) {

            event.preventDefault();

            alert("Please select a resume.");
            return;
        }

        if (!jobDescription) {

            event.preventDefault();

            alert("Please enter a Job Description.");
            return;
        }


        // Check file extension again
        const extension = file.name
            .split(".")
            .pop()
            .toLowerCase();

        if (!allowedExtensions.includes(extension)) {

            event.preventDefault();

            alert(
                "Invalid file type.\nPlease upload PDF or DOCX only."
            );

            fileInput.value = "";
            return;
        }


        // Loading state
        button.disabled = true;
        button.innerText = "Analyzing Resume...";

    });

});