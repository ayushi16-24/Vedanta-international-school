document.addEventListener("DOMContentLoaded", () => {
  const filterButtons = document.querySelectorAll("[data-filter]");
  const shots = document.querySelectorAll(".shot");
  filterButtons.forEach((btn) => {
    btn.addEventListener("click", () => {
      const f = btn.dataset.filter;
      filterButtons.forEach((b) => b.classList.toggle("active", b === btn));
      shots.forEach((s) => { s.hidden = f !== "all" && s.dataset.category !== f; });
    });
  });

  const box = document.getElementById("lightbox");
  if (box) {
    const img = box.querySelector("img");
    shots.forEach((a) => a.addEventListener("click", (e) => {
      e.preventDefault();
      img.src = a.href;
      img.alt = a.dataset.title || "";
      box.hidden = false;
    }));
    box.addEventListener("click", () => { box.hidden = true; img.src = ""; });
    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape" && !box.hidden) { box.hidden = true; img.src = ""; }
    });
  }

  const animateCount = (el) => {
    const target = parseInt(el.dataset.count, 10) || 0;
    const duration = 1500;
    const start = performance.now();
    const tick = (now) => {
      const p = Math.min((now - start) / duration, 1);
      el.textContent = Math.floor(target * p).toLocaleString("en-IN");
      if (p < 1) requestAnimationFrame(tick);
    };
    requestAnimationFrame(tick);
  };

  const countEls = document.querySelectorAll("[data-count]");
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
});

document.addEventListener("DOMContentLoaded", () => {
  const slides = document.querySelectorAll(".slide");
  if (slides.length > 1) {
    let i = 0;
    setInterval(() => {
      slides[i].classList.remove("active");
      i = (i + 1) % slides.length;
      slides[i].classList.add("active");
    }, 6000);
  }
});

document.addEventListener("DOMContentLoaded", () => {
  if (window.gsap && window.ScrollTrigger) {
    gsap.registerPlugin(ScrollTrigger);
    gsap.utils.toArray("[data-parallax]").forEach((el) => {
      gsap.to(el, {
        yPercent: -12,
        ease: "none",
        scrollTrigger: { trigger: el.parentElement, start: "top bottom", end: "bottom top", scrub: true },
      });
    });
  }
});
