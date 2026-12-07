/**
 * PhishGuard frontend – basic tab switching and form handling.
 * Full analysis integration will be added in later steps.
 */

document.addEventListener("DOMContentLoaded", () => {
    // Tab switching
    const tabs = document.querySelectorAll(".tab");
    const panels = {
        upload: document.getElementById("upload-panel"),
        paste: document.getElementById("paste-panel"),
    };

    tabs.forEach((tab) => {
        tab.addEventListener("click", () => {
            tabs.forEach((t) => t.classList.remove("active"));
            tab.classList.add("active");

            const target = tab.dataset.tab;
            Object.keys(panels).forEach((key) => {
                panels[key].classList.toggle("active", key === target);
            });
        });
    });

    // Placeholder form handlers (will be connected to API later)
    const uploadForm = document.getElementById("upload-form");
    const pasteForm = document.getElementById("paste-form");

    if (uploadForm) {
        uploadForm.addEventListener("submit", (e) => {
            e.preventDefault();
            alert("Analysis endpoint will be connected in a later step.\n\nFor now the UI scaffolding is ready.");
        });
    }

    if (pasteForm) {
        pasteForm.addEventListener("submit", (e) => {
            e.preventDefault();
            alert("Analysis endpoint will be connected in a later step.\n\nFor now the UI scaffolding is ready.");
        });
    }
});
