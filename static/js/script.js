@'
document.addEventListener("DOMContentLoaded", function () {
    const fileInput = document.querySelector('input[type="file"]');
    const uploadForm = document.querySelector('form');

    if (!fileInput) return;

    const status = document.createElement("p");
    status.id = "file-status";
    fileInput.insertAdjacentElement("afterend", status);

    const allowedExtensions = ["mp4", "avi", "mov", "mkv"];

    fileInput.addEventListener("change", function () {
        const file = fileInput.files[0];

        if (!file) {
            status.textContent = "";
            return;
        }

        const extension = file.name.split(".").pop().toLowerCase();

        if (!allowedExtensions.includes(extension)) {
            status.textContent = "Unsupported video format. Select MP4, AVI, MOV or MKV.";
            fileInput.value = "";
            return;
        }

        status.textContent = "Selected video: " + file.name;
    });

    if (uploadForm) {
        uploadForm.addEventListener("submit", function (event) {
            const file = fileInput.files[0];

            if (!file) {
                event.preventDefault();
                status.textContent = "Please select a video first.";
                return;
            }

            const extension = file.name.split(".").pop().toLowerCase();

            if (!allowedExtensions.includes(extension)) {
                event.preventDefault();
                status.textContent = "Unsupported video format.";
                return;
            }

            const button = uploadForm.querySelector('button[type="submit"]');

            if (button) {
                button.disabled = true;
                button.textContent = "Processing...";
            }
        });
    }
});
'@ | Set-Content .\static\js\script.js -Encoding UTF8