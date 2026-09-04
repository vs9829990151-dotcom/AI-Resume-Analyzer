/* ===================================================================
   TOURISTIC — INTERACTIONS
   Sticky nav state, mobile menu, scroll-reveal animations,
   back-to-top button, and contact form validation.
   =================================================================== */

document.addEventListener("DOMContentLoaded", () => {

  /* ---------- Footer year ---------- */
  const yearEl = document.getElementById("year");
  if (yearEl) yearEl.textContent = new Date().getFullYear();

  /* ---------- Sticky navbar background ---------- */
  const navbar = document.getElementById("navbar");
  const toggleNavbarState = () => {
    if (window.scrollY > 40) {
      navbar.classList.add("is-scrolled");
    } else {
      navbar.classList.remove("is-scrolled");
    }
  };
  toggleNavbarState();
  window.addEventListener("scroll", toggleNavbarState, { passive: true });

  /* ---------- Mobile hamburger menu ---------- */
  const navToggle = document.getElementById("navToggle");
  const navMenu = document.getElementById("navMenu");

  const closeMenu = () => {
    navMenu.classList.remove("is-open");
    navToggle.classList.remove("is-open");
    navToggle.setAttribute("aria-expanded", "false");
  };

  navToggle.addEventListener("click", () => {
    const isOpen = navMenu.classList.toggle("is-open");
    navToggle.classList.toggle("is-open", isOpen);
    navToggle.setAttribute("aria-expanded", String(isOpen));
  });

  // Close the mobile menu whenever a nav link is used
  navMenu.querySelectorAll(".navbar__link").forEach((link) => {
    link.addEventListener("click", closeMenu);
  });

  /* ---------- Active nav link on scroll ---------- */
  const sections = document.querySelectorAll("main section[id]");
  const navLinks = document.querySelectorAll(".navbar__link");

  const setActiveLink = () => {
    let current = sections[0]?.id;
    const scrollPos = window.scrollY + 140;

    sections.forEach((section) => {
      if (scrollPos >= section.offsetTop) {
        current = section.id;
      }
    });

    navLinks.forEach((link) => {
      link.classList.toggle("is-active", link.getAttribute("href") === `#${current}`);
    });
  };
  setActiveLink();
  window.addEventListener("scroll", setActiveLink, { passive: true });

  /* ---------- Scroll-reveal animations ---------- */
  const revealEls = document.querySelectorAll(".reveal");

  if ("IntersectionObserver" in window) {
    const revealObserver = new IntersectionObserver(
      (entries, observer) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add("is-visible");
            observer.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.15, rootMargin: "0px 0px -60px 0px" }
    );
    revealEls.forEach((el) => revealObserver.observe(el));
  } else {
    // Fallback: reveal everything immediately if unsupported
    revealEls.forEach((el) => el.classList.add("is-visible"));
  }

  /* ---------- Back-to-top button ---------- */
  const backToTop = document.getElementById("backToTop");
  const toggleBackToTop = () => {
    backToTop.classList.toggle("is-visible", window.scrollY > 600);
  };
  toggleBackToTop();
  window.addEventListener("scroll", toggleBackToTop, { passive: true });

  backToTop.addEventListener("click", () => {
    window.scrollTo({ top: 0, behavior: "smooth" });
  });

  /* ---------- Contact form validation ---------- */
  const form = document.getElementById("contactForm");
  const formSuccess = document.getElementById("formSuccess");

  const validators = {
    name: (value) => value.trim().length >= 2 || "Please enter your full name.",
    email: (value) => /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(value.trim()) || "Please enter a valid email address.",
    message: (value) => value.trim().length >= 10 || "Tell us a little more (10+ characters).",
  };

  const showFieldError = (field, message) => {
    const wrapper = field.closest(".form-field");
    const errorEl = document.getElementById(`${field.id}Error`);
    wrapper.classList.toggle("has-error", Boolean(message));
    if (errorEl) errorEl.textContent = message === true ? "" : message || "";
  };

  const validateField = (field) => {
    const validator = validators[field.name];
    if (!validator) return true;
    const result = validator(field.value);
    showFieldError(field, result === true ? "" : result);
    return result === true;
  };

  if (form) {
    ["name", "email", "message"].forEach((fieldName) => {
      const field = form.elements[fieldName];
      field.addEventListener("blur", () => validateField(field));
      field.addEventListener("input", () => {
        if (field.closest(".form-field").classList.contains("has-error")) {
          validateField(field);
        }
      });
    });

    form.addEventListener("submit", (event) => {
      event.preventDefault();

      const fieldsValid = ["name", "email", "message"].map((fieldName) =>
        validateField(form.elements[fieldName])
      );

      if (fieldsValid.every(Boolean)) {
        formSuccess.hidden = false;
        form.reset();
        window.setTimeout(() => {
          formSuccess.hidden = true;
        }, 6000);
      } else {
        formSuccess.hidden = true;
        const firstInvalid = form.querySelector(".form-field.has-error input, .form-field.has-error textarea");
        if (firstInvalid) firstInvalid.focus();
      }
    });
  }

});
