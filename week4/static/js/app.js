// Display a confirmation message before submitting forms
document.addEventListener("DOMContentLoaded", function () {

    const forms = document.querySelectorAll("form[data-confirm]");

    forms.forEach(function (form) {
        form.addEventListener("submit", function (event) {

            const confirmed = confirm(
                "Are you sure you want to continue?"
            );

            if (!confirmed) {
                event.preventDefault();
            }

        });
    });

});