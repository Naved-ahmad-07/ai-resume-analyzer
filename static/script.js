/* ==========================================================
   AI Resume Analyzer - script.js
   Place in: static/script.js
   Works with the existing markup (no extra HTML changes needed).
   ========================================================== */

document.addEventListener("DOMContentLoaded", () => {
    const form = document.querySelector("form");
    if (!form) return;

    const fileInput = document.getElementById("Resume");
    const jdInput = form.querySelector("textarea[name='job_description']");
    const submitBtn = form.querySelector("button[type='submit']");

    const ALLOWED_EXTENSIONS = [".pdf", ".docx"];
    const MAX_FILE_MB = 5;
    const MIN_JD_WORDS = 30;
    const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    const defaultBtnText = submitBtn ? submitBtn.textContent.trim() : "";

    /* ---------- Helpers ---------- */

    function createHint(afterEl) {
        const hint = document.createElement("p");
        hint.className = "field-hint";
        afterEl.insertAdjacentElement("afterend", hint);
        return hint;
    }

    function setHint(hint, text, isError = false) {
        hint.textContent = text;
        hint.classList.toggle("is-error", isError);
        hint.setAttribute("role", isError ? "alert" : "status");
    }

    function formatSize(bytes) {
        if (bytes < 1024 * 1024) return (bytes / 1024).toFixed(0) + " KB";
        return (bytes / (1024 * 1024)).toFixed(1) + " MB";
    }

    /* ---------- Resume file: validation + feedback ---------- */

    const fileHint = fileInput ? createHint(fileInput) : null;

    function validateFile() {
        if (!fileInput || !fileInput.files.length) return true;

        const file = fileInput.files[0];
        const name = file.name.toLowerCase();
        const okType = ALLOWED_EXTENSIONS.some((ext) => name.endsWith(ext));

        if (!okType) {
            setHint(fileHint, "Unsupported file type. Upload a PDF or DOCX resume.", true);
            fileInput.value = "";
            return false;
        }

        if (file.size > MAX_FILE_MB * 1024 * 1024) {
            setHint(fileHint, `File is too large. Maximum size is ${MAX_FILE_MB} MB.`, true);
            fileInput.value = "";
            return false;
        }

        setHint(fileHint, `Selected: ${file.name} (${formatSize(file.size)})`);
        return true;
    }

    if (fileInput) {
        fileInput.addEventListener("change", validateFile);

        // Drag and drop onto the file field
        ["dragenter", "dragover"].forEach((evt) =>
            fileInput.addEventListener(evt, () => fileInput.classList.add("is-dragover"))
        );
        ["dragleave", "drop"].forEach((evt) =>
            fileInput.addEventListener(evt, () => fileInput.classList.remove("is-dragover"))
        );
        fileInput.addEventListener("drop", (e) => {
            if (!e.dataTransfer || !e.dataTransfer.files.length) return;
            e.preventDefault();
            fileInput.files = e.dataTransfer.files;
            validateFile();
        });
    }

    /* ---------- Job description: live word counter ---------- */

    if (jdInput) {
        const jdHint = createHint(jdInput);

        const updateCount = () => {
            const text = jdInput.value.trim();
            const words = text ? text.split(/\s+/).length : 0;

            if (words === 0) {
                setHint(jdHint, "");
            } else if (words < MIN_JD_WORDS) {
                setHint(
                    jdHint,
                    `${words} words. Add more detail from the job post for a more accurate match.`
                );
            } else {
                setHint(jdHint, `${words} words`);
            }
        };

        jdInput.addEventListener("input", updateCount);
        updateCount();
    }

    /* ---------- Submit: validate, show loading, block double submit ---------- */

    function resetButton() {
        if (!submitBtn) return;
        submitBtn.disabled = false;
        submitBtn.textContent = defaultBtnText;
    }

    form.addEventListener("submit", (e) => {
        if (!validateFile()) {
            e.preventDefault();
            return;
        }
        if (submitBtn) {
            submitBtn.disabled = true;
            submitBtn.textContent = "Analyzing...";
        }
    });

    // Restore the button if the user comes back with the browser's Back button
    window.addEventListener("pageshow", resetButton);

    /* ---------- Results: scroll into view ---------- */

    // "hr + p" is the message banner; "form ~ h2" is the first result section.
    // Neither exists before the first analysis, so nothing scrolls on a fresh load.
    const firstResult = document.querySelector("hr + p, form ~ h2");
    if (firstResult) {
        firstResult.scrollIntoView({
            behavior: reduceMotion ? "auto" : "smooth",
            block: "start",
        });
    }

    /* ---------- ATS score: count-up animation + color by range ---------- */

    const scoreEl = document.querySelector("h2 + h1");
    if (scoreEl) {
        const match = scoreEl.textContent.match(/-?\d+(\.\d+)?/);

        if (match) {
            const target = parseFloat(match[0]);
            const decimals = match[1] ? match[1].length - 1 : 0;

            scoreEl.classList.add(
                target >= 75 ? "score-high" : target >= 50 ? "score-mid" : "score-low"
            );
            scoreEl.setAttribute("aria-label", `ATS score ${target} percent`);

            if (!reduceMotion) {
                const duration = 900;
                const start = performance.now();

                const tick = (now) => {
                    const progress = Math.min((now - start) / duration, 1);
                    const eased = 1 - Math.pow(1 - progress, 3); // ease-out
                    scoreEl.textContent = (target * eased).toFixed(decimals) + "%";
                    if (progress < 1) requestAnimationFrame(tick);
                };

                scoreEl.textContent = (0).toFixed(decimals) + "%";
                requestAnimationFrame(tick);
            }
        }
    }
});