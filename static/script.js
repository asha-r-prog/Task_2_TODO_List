"use strict";

document.addEventListener("DOMContentLoaded", () => {
    const form = document.getElementById("task-form");
    const titleInput = document.getElementById("title");
    const descriptionInput = document.getElementById("description");
    const titleError = document.getElementById("title-error");
    const descriptionError = document.getElementById("description-error");
    const titleCount = document.getElementById("title-count");
    const descriptionCount = document.getElementById("description-count");
    const filterButtons = document.querySelectorAll(".filter-btn");
    const taskItems = document.querySelectorAll(".task-item");
    const noResults = document.getElementById("no-filter-results");

    function updateCount(input, counter) {
        counter.textContent = `${input.value.length} / ${input.maxLength}`;
    }

    titleInput.addEventListener("input", () => {
        updateCount(titleInput, titleCount);
        if (titleInput.value.trim()) titleError.textContent = "";
    });

    descriptionInput.addEventListener("input", () => {
        updateCount(descriptionInput, descriptionCount);
        if (descriptionInput.value.length <= 300) descriptionError.textContent = "";
    });

    updateCount(titleInput, titleCount);
    updateCount(descriptionInput, descriptionCount);

    form.addEventListener("submit", (event) => {
        titleError.textContent = "";
        descriptionError.textContent = "";

        if (!titleInput.value.trim()) {
            event.preventDefault();
            titleError.textContent = "Please enter a task name.";
            titleInput.focus();
            return;
        }
        if (titleInput.value.trim().length > 120) {
            event.preventDefault();
            titleError.textContent = "Task name is too long (maximum 120 characters).";
            titleInput.focus();
            return;
        }
        if (descriptionInput.value.length > 300) {
            event.preventDefault();
            descriptionError.textContent = "Description must be 300 characters or fewer.";
            descriptionInput.focus();
        }
    });

    filterButtons.forEach((button) => {
        button.addEventListener("click", () => {
            const filter = button.dataset.filter;
            let visibleCount = 0;

            filterButtons.forEach((item) => item.classList.remove("active"));
            button.classList.add("active");

            taskItems.forEach((task) => {
                const shouldShow = filter === "all" || task.dataset.status === filter;
                task.hidden = !shouldShow;
                if (shouldShow) visibleCount += 1;
            });

            if (noResults) noResults.hidden = visibleCount !== 0;
        });
    });

    document.querySelectorAll(".delete-form").forEach((deleteForm) => {
        deleteForm.addEventListener("submit", (event) => {
            if (!window.confirm("Are you sure you want to delete this task?")) {
                event.preventDefault();
            }
        });
    });
});
