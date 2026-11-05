
document.addEventListener("DOMContentLoaded", () => {

    const form = document.getElementById("analyzeForm");
    const fileInput = document.getElementById("Resume");
    const dropZone = document.getElementById("dropZone");
    const fileName = document.getElementById("fileName");
    const jdInput = document.getElementById("jobDescription");
    const wordCount = document.getElementById("wordCount");
    const analyzeBtn = document.getElementById("analyzeBtn");
    const themeToggle = document.getElementById("themeToggle");

    const MAX_SIZE = 5 * 1024 * 1024;

    // DARK / LIGHT MODE
    if (localStorage.getItem("theme") === "dark") {
        document.body.classList.add("dark");
        themeToggle.textContent = "☾";
    }

    themeToggle.addEventListener("click", () => {
        document.body.classList.toggle("dark");

        const dark = document.body.classList.contains("dark");

        localStorage.setItem("theme", dark ? "dark" : "light");
        themeToggle.textContent = dark ? "☾" : "☀";
    });

    // FILE UPLOAD
    function validateFile(file) {

        if (!file) return false;

        const extension = file.name.split(".").pop().toLowerCase();

        if (!["pdf", "docx"].includes(extension)) {
            alert("Please upload a PDF or DOCX file.");
            return false;
        }

        if (file.size > MAX_SIZE) {
            alert("File size must be less than 5 MB.");
            return false;
        }

        return true;
    }

    function showFile(file) {
        if (!validateFile(file)) {
            fileInput.value = "";
            fileName.textContent = "No file selected";
            return;
        }

        const size = (file.size / 1024).toFixed(1);

        fileName.textContent =
            "✓ " + file.name + " (" + size + " KB)";
    }

    fileInput.addEventListener("change", () => {
        showFile(fileInput.files[0]);
    });

    // DRAG AND DROP
    ["dragenter", "dragover"].forEach(event => {
        dropZone.addEventListener(event, e => {
            e.preventDefault();
            dropZone.classList.add("dragover");
        });
    });

    ["dragleave", "drop"].forEach(event => {
        dropZone.addEventListener(event, e => {
            e.preventDefault();
            dropZone.classList.remove("dragover");
        });
    });

    dropZone.addEventListener("drop", e => {
        const files = e.dataTransfer.files;

        if (!files.length) return;

        fileInput.files = files;
        showFile(files[0]);
    });

    // LIVE WORD COUNTER
    jdInput.addEventListener("input", () => {

        const words = jdInput.value.trim()
            ? jdInput.value.trim().split(/\s+/).length
            : 0;

        wordCount.textContent = words + " words";
    });

    // FORM SUBMISSION
    form.addEventListener("submit", e => {

        const file = fileInput.files[0];

        if (!validateFile(file)) {
            e.preventDefault();
            return;
        }

        if (!jdInput.value.trim()) {
            e.preventDefault();
            alert("Please enter a job description.");
            return;
        }

        analyzeBtn.disabled = true;
        analyzeBtn.innerHTML = "✦ Analyzing Resume...";

    });

    // SCROLL TO RESULTS
    const results = document.getElementById("results");

    if (results) {
        setTimeout(() => {
            results.scrollIntoView({
                behavior: "smooth",
                block: "start"
            });
        }, 300);
    }

});
