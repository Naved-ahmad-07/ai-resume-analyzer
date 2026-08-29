/* =========================================================
   AI RESUME ANALYZER
   FRONTEND JAVASCRIPT
========================================================= */


document.addEventListener("DOMContentLoaded", function () {


    /* =====================================================
       ELEMENTS
    ====================================================== */

    const resumeInput =
        document.getElementById("resume");

    const filePreview =
        document.getElementById("file-preview");

    const fileName =
        document.getElementById("file-name");

    const fileSize =
        document.getElementById("file-size");

    const removeFile =
        document.getElementById("remove-file");

    const dropZone =
        document.getElementById("dropZone");

    const jobDescription =
        document.getElementById("job-description");

    const counter =
        document.getElementById("counter");

    const analyzeForm =
        document.getElementById("analyze-form");

    const analyzeButton =
        document.getElementById("analyze-button");


    /* =====================================================
       HERO ELEMENTS
    ====================================================== */

    const heroScore =
        document.getElementById("hero-score");

    const heroMatch =
        document.getElementById("hero-match");

    const heroSuggestion =
        document.getElementById("hero-suggestion");


    /* =====================================================
       CONSTANTS
    ====================================================== */

    const MAX_FILE_SIZE =
        10 * 1024 * 1024;

    const allowedExtensions = [
        "pdf",
        "doc",
        "docx"
    ];



    /* =====================================================
       SCROLL TO ANALYZER
    ====================================================== */

    window.scrollToAnalyzer = function () {

        const analyzer =
            document.getElementById("analyze");

        if (!analyzer) {
            return;
        }

        analyzer.scrollIntoView({
            behavior: "smooth",
            block: "start"
        });

    };



    /* =====================================================
       FILE VALIDATION
    ====================================================== */

    function validateFile(file) {

        if (!file) {
            return false;
        }


        const extension =
            file.name
                .split(".")
                .pop()
                .toLowerCase();


        if (!allowedExtensions.includes(extension)) {

            alert(
                "Invalid file type.\n\nPlease upload a PDF, DOC or DOCX resume."
            );

            return false;
        }


        if (file.size > MAX_FILE_SIZE) {

            alert(
                "File is too large.\n\nMaximum allowed size is 10 MB."
            );

            return false;
        }


        return true;
    }



    /* =====================================================
       SHOW SELECTED FILE
    ====================================================== */

    function showFile(file) {

        if (!validateFile(file)) {

            resumeInput.value = "";

            return;
        }


        fileName.textContent =
            file.name;


        const sizeKB =
            file.size / 1024;


        let formattedSize;


        if (sizeKB < 1024) {

            formattedSize =
                sizeKB.toFixed(1) + " KB";

        } else {

            formattedSize =
                (sizeKB / 1024).toFixed(2) + " MB";
        }


        fileSize.textContent =
            formattedSize + " • Ready to analyze";


        filePreview.style.display =
            "flex";


        /* Change drop zone */

        dropZone.classList.add("file-selected");


        /* Change hero */

        heroMatch.textContent =
            "Resume uploaded";

        heroSuggestion.textContent =
            "Ready for analysis";

    }



    /* =====================================================
       FILE INPUT CHANGE
    ====================================================== */

    resumeInput.addEventListener(
        "change",
        function () {

            if (!this.files ||
                this.files.length === 0) {

                return;
            }


            const file =
                this.files[0];


            showFile(file);

        }
    );



    /* =====================================================
       DRAG OVER
    ====================================================== */

    dropZone.addEventListener(
        "dragover",
        function (event) {

            event.preventDefault();

            dropZone.classList.add(
                "dragging"
            );

        }
    );



    /* =====================================================
       DRAG LEAVE
    ====================================================== */

    dropZone.addEventListener(
        "dragleave",
        function () {

            dropZone.classList.remove(
                "dragging"
            );

        }
    );



    /* =====================================================
       DROP
    ====================================================== */

    dropZone.addEventListener(
        "drop",
        function (event) {

            event.preventDefault();


            dropZone.classList.remove(
                "dragging"
            );


            const files =
                event.dataTransfer.files;


            if (!files ||
                files.length === 0) {

                return;
            }


            const file =
                files[0];


            if (!validateFile(file)) {
                return;
            }


            /*
             * Put dropped file into
             * the real form input.
             */

            const dataTransfer =
                new DataTransfer();


            dataTransfer.items.add(file);


            resumeInput.files =
                dataTransfer.files;


            showFile(file);

        }
    );



    /* =====================================================
       CLICK DROP ZONE
    ====================================================== */

    dropZone.addEventListener(
        "click",
        function (event) {

            /*
             * Do not trigger the input twice
             * when the label itself is clicked.
             */

            if (
                event.target.closest(
                    ".browse-btn"
                )
            ) {
                return;
            }


            resumeInput.click();

        }
    );



    /* =====================================================
       REMOVE FILE
    ====================================================== */

    removeFile.addEventListener(
        "click",
        function () {

            resumeInput.value = "";


            filePreview.style.display =
                "none";


            dropZone.classList.remove(
                "file-selected"
            );


            fileName.textContent =
                "No resume selected";


            fileSize.textContent =
                "Choose a resume to continue";


            heroMatch.textContent =
                "Waiting for analysis";


            heroSuggestion.textContent =
                "Available after analysis";

        }
    );



    /* =====================================================
       CHARACTER COUNTER
    ====================================================== */

    function updateCounter() {

        const length =
            jobDescription.value.length;


        counter.textContent =
            length + " / 5000";


        /*
         * Change counter slightly
         * when user gets close to limit.
         */

        if (length >= 4500) {

            counter.style.color =
                "#e19a32";

        } else {

            counter.style.color =
                "";
        }

    }


    jobDescription.addEventListener(
        "input",
        updateCounter
    );


    /*
     * Set initial value.
     */

    updateCounter();



    /* =====================================================
       FORM SUBMISSION
    ====================================================== */

    analyzeForm.addEventListener(
        "submit",
        function (event) {


            /* ---------------------------------------------
               CHECK RESUME
            --------------------------------------------- */

            if (
                !resumeInput.files ||
                resumeInput.files.length === 0
            ) {

                event.preventDefault();


                alert(
                    "Please upload your resume first."
                );


                scrollToAnalyzer();


                return;
            }



            /* ---------------------------------------------
               CHECK FILE
            --------------------------------------------- */

            const file =
                resumeInput.files[0];


            if (!validateFile(file)) {

                event.preventDefault();

                return;
            }



            /* ---------------------------------------------
               CHECK JOB DESCRIPTION
            --------------------------------------------- */

            const jobText =
                jobDescription.value.trim();


            if (jobText.length === 0) {

                event.preventDefault();


                alert(
                    "Please paste the job description."
                );


                jobDescription.focus();


                return;
            }



            /* ---------------------------------------------
               LOADING STATE
            --------------------------------------------- */

            analyzeButton.disabled =
                true;


            analyzeButton.innerHTML = `

                <i class="fa-solid fa-spinner fa-spin"></i>

                Analyzing Resume...

            `;


            /*
             * Do NOT preventDefault here.
             *
             * Flask needs to receive the
             * POST request.
             */

        }
    );



    /* =====================================================
       NAVIGATION ACTIVE STATE
    ====================================================== */

    const navLinks =
        document.querySelectorAll(
            ".nav-link"
        );


    navLinks.forEach(
        function (link) {

            link.addEventListener(
                "click",
                function () {

                    navLinks.forEach(
                        function (item) {

                            item.classList.remove(
                                "active"
                            );

                        }
                    );


                    this.classList.add(
                        "active"
                    );

                }
            );

        }
    );



    /* =====================================================
       ACTIVE NAV ON SCROLL
    ====================================================== */

    const sections = [
        document.getElementById("dashboard"),
        document.getElementById("analyze"),
        document.getElementById("features"),
        document.getElementById("footer")
    ];


    window.addEventListener(
        "scroll",
        function () {

            let currentSection = "";


            sections.forEach(
                function (section) {

                    if (!section) {
                        return;
                    }


                    const sectionTop =
                        section.offsetTop - 150;


                    if (
                        window.scrollY >=
                        sectionTop
                    ) {

                        currentSection =
                            section.id;

                    }

                }
            );


            /*
             * Keep Dashboard active
             * when at the top.
             */

            if (
                window.scrollY < 250
            ) {

                currentSection =
                    "dashboard";

            }


            navLinks.forEach(
                function (link) {

                    link.classList.remove(
                        "active"
                    );


                    const href =
                        link.getAttribute("href");


                    if (
                        href ===
                        "#" + currentSection
                    ) {

                        link.classList.add(
                            "active"
                        );

                    }

                }
            );

        }
    );



    /* =====================================================
       PREVENT ACCIDENTAL PAGE RESET
    ====================================================== */

    window.addEventListener(
        "beforeunload",
        function () {

            /*
             * Nothing required here.
             *
             * This listener intentionally exists
             * so the app can later support unsaved
             * analysis warnings.
             */

        }
    );

});