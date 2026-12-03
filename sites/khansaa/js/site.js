document.addEventListener("DOMContentLoaded", () => {
  const pageName = location.pathname.split("/").pop() || "index.html";

  document.querySelectorAll("[data-page-link]").forEach((link) => {
    if (link.getAttribute("href") === pageName) {
      link.classList.add("active");
      link.setAttribute("aria-current", "page");
    }
  });

  document.querySelectorAll(".needs-check").forEach((form) => {
    const zone = form.querySelector(".alert-zone");

    form.addEventListener("submit", (event) => {
      event.preventDefault();
      event.stopPropagation();

      form.querySelectorAll(".form-control, .form-select, .form-check-input").forEach((field) => {
        field.classList.toggle("is-invalid", !field.checkValidity());
      });

      if (!form.checkValidity()) {
        showMessage(zone, "يرجى تعبئة الحقول المطلوبة بشكل صحيح.", "danger");
        return;
      }

      const success = form.dataset.success || "تم إرسال البيانات بنجاح.";
      showMessage(zone, success, "success");
      form.reset();
      form.querySelectorAll(".is-invalid").forEach((field) => field.classList.remove("is-invalid"));
    });
  });
});

function showMessage(zone, message, type) {
  if (!zone) return;
  zone.innerHTML = `<div class="alert alert-${type} mb-0" role="alert">${message}</div>`;
}
