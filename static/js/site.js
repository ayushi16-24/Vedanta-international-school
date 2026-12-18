document.addEventListener("DOMContentLoaded", () => {
  /* Sticky header elevation on scroll */
  const header = document.querySelector(".site-header");
  if (header) {
    const syncHeader = () => {
      header.classList.toggle("scrolled", window.scrollY > 12);
    };
    syncHeader();
    window.addEventListener("scroll", syncHeader, { passive: true });
  }

  /* Mobile navigation drawer */
  const navToggle = document.querySelector("[data-nav-toggle]");
  const drawer = document.querySelector("[data-mobile-drawer]");
  const backdrop = document.querySelector("[data-mobile-backdrop]");
  const closeBtn = document.querySelector("[data-drawer-close]");

  const setDrawer = (open) => {
    if (!drawer || !backdrop) return;
    drawer.classList.toggle("is-open", open);
    backdrop.classList.toggle("is-open", open);
    drawer.setAttribute("aria-hidden", String(!open));
    if (navToggle) navToggle.setAttribute("aria-expanded", String(open));
    document.body.style.overflow = open ? "hidden" : "";
  };

  if (navToggle && drawer && backdrop) {
    navToggle.addEventListener("click", () => setDrawer(true));
    if (closeBtn) closeBtn.addEventListener("click", () => setDrawer(false));
    backdrop.addEventListener("click", () => setDrawer(false));
    drawer.querySelectorAll("a").forEach((link) => {
      link.addEventListener("click", () => setDrawer(false));
    });
    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape" && drawer.classList.contains("is-open")) {
        setDrawer(false);
      }
    });
  }

  /* Gallery filtering */
  const filterButtons = document.querySelectorAll("[data-filter]");
  const shots = document.querySelectorAll(".shot[data-category]");
  filterButtons.forEach((btn) => {
    btn.addEventListener("click", () => {
      const f = btn.dataset.filter;
      filterButtons.forEach((b) => b.classList.toggle("active", b === btn));
      shots.forEach((s) => {
        s.hidden = f !== "all" && s.dataset.category !== f;
      });
    });
  });

  /* Gallery lightbox */
  const box = document.getElementById("lightbox");
  if (box) {
    const img = box.querySelector("img");
    const caption = box.querySelector(".lightbox-caption");
    const closeBox = () => {
      box.hidden = true;
      if (img) img.src = "";
      if (caption) caption.textContent = "";
    };

    document.querySelectorAll(".shot").forEach((a) => {
      a.addEventListener("click", (e) => {
        e.preventDefault();
        if (img) {
          img.src = a.href;
          img.alt = a.dataset.title || "";
        }
        if (caption) {
          caption.textContent = a.dataset.title || "";
        }
        box.hidden = false;
      });
    });

    box.addEventListener("click", closeBox);
    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape" && !box.hidden) {
        closeBox();
      }
    });
  }

  /* Animated achievement counters */
  const animateCount = (el) => {
    const target = parseInt(el.dataset.count, 10) || 0;
    const duration = 1400;
    const start = performance.now();
    const tick = (now) => {
      const p = Math.min((now - start) / duration, 1);
      const eased = 1 - Math.pow(1 - p, 3);
      el.textContent = Math.floor(target * eased).toLocaleString("en-IN");
      if (p < 1) {
        requestAnimationFrame(tick);
      } else {
        el.textContent = target.toLocaleString("en-IN");
      }
    };
    requestAnimationFrame(tick);
  };

  const countEls = document.querySelectorAll("[data-count]");
  if (countEls.length) {
    if ("IntersectionObserver" in window) {
      const observer = new IntersectionObserver((entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            animateCount(entry.target);
            observer.unobserve(entry.target);
          }
        });
      }, { threshold: 0.25 });
      countEls.forEach((el) => observer.observe(el));
    } else {
      countEls.forEach(animateCount);
    }
  }

  /* Testimonials slider with controls + auto-advance */
  const slides = document.querySelectorAll(".slide");
  const dotsWrap = document.querySelector("[data-slider-dots]");
  const prevBtn = document.querySelector("[data-slider-prev]");
  const nextBtn = document.querySelector("[data-slider-next]");

  if (slides.length > 1) {
    let idx = 0;
    const dots = [];

    const showSlide = (nextIdx) => {
      slides[idx].classList.remove("active");
      if (dots[idx]) dots[idx].classList.remove("active");
      idx = (nextIdx + slides.length) % slides.length;
      slides[idx].classList.add("active");
      if (dots[idx]) dots[idx].classList.add("active");
    };

    if (dotsWrap) {
      slides.forEach((_, i) => {
        const dot = document.createElement("button");
        dot.type = "button";
        dot.className = "slider-dot" + (i === 0 ? " active" : "");
        dot.setAttribute("aria-label", `Show testimonial ${i + 1}`);
        dot.addEventListener("click", () => showSlide(i));
        dotsWrap.appendChild(dot);
        dots.push(dot);
      });
    }

    if (prevBtn) prevBtn.addEventListener("click", () => showSlide(idx - 1));
    if (nextBtn) nextBtn.addEventListener("click", () => showSlide(idx + 1));

    let timer = setInterval(() => showSlide(idx + 1), 6500);
    const sliderCard = document.querySelector(".slider-card");
    if (sliderCard) {
      sliderCard.addEventListener("mouseenter", () => clearInterval(timer));
      sliderCard.addEventListener("mouseleave", () => {
        timer = setInterval(() => showSlide(idx + 1), 6500);
      });
    }
  }
});
