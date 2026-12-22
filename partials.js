// Shared header/nav + footer, injected on every page so markup isn't duplicated
// across seven separate HTML files. Active nav link is driven by data-page on <body>.

const NAV_ITEMS = [
  { page: "home", label: "Home", href: "index.html" },
  { page: "about", label: "About", href: "about.html" },
  { page: "experience", label: "Experience", href: "experience.html" },
  { page: "projects", label: "Projects", href: "projects.html" },
  { page: "skills", label: "Skills", href: "skills.html" },
  { page: "certifications", label: "Certifications", href: "certifications.html" },
  { page: "contact", label: "Contact", href: "contact.html" },
];

function renderNav() {
  const current = document.body.dataset.page;
  const root = document.getElementById("nav-root");
  if (!root) return;

  const links = NAV_ITEMS.map(item => {
    const active = item.page === current ? " active" : "";
    return `<a href="${item.href}" class="nav-link${active}">${item.label}</a>`;
  }).join("");

  root.innerHTML = `
    <header class="navbar">
      <div class="nav-inner">
        <a href="index.html" class="logo"><span class="logo-mark">U</span><span>Uddish Patel</span></a>
        <nav class="nav-links" id="mainNav" aria-label="Main navigation">${links}</nav>
        <button class="nav-toggle" id="navToggle" aria-label="Toggle menu" aria-expanded="false" aria-controls="mainNav">
          <span></span><span></span><span></span>
        </button>
      </div>
    </header>
  `;

  const navToggle = document.getElementById("navToggle");
  const navLinks = document.querySelector(".nav-links");
  if (navToggle) {
    navToggle.addEventListener("click", () => {
      const open = navLinks.classList.toggle("open");
      navToggle.setAttribute("aria-expanded", String(open));
    });
    navLinks.querySelectorAll("a").forEach(link => link.addEventListener("click", () => {
      navLinks.classList.remove("open");
      navToggle.setAttribute("aria-expanded", "false");
    }));
  }
}

function renderFooter() {
  const root = document.getElementById("footer-root");
  if (!root) return;
  const year = new Date().getFullYear();
  root.innerHTML = `
    <footer class="footer">
      <div class="logo"><span class="logo-mark">U</span><span>Uddish Patel</span></div>
      <div>© ${year} Uddish Patel — All rights reserved.</div>
      <div class="footer-links">
        <a href="https://linkedin.com/in/uddish-patel-1b9895393" target="_blank" rel="noopener">LinkedIn</a>
        <a href="https://github.com/pateluddish47-ai" target="_blank" rel="noopener">GitHub</a>
        <a href="mailto:pateluddish26@gmail.com">Email</a>
      </div>
    </footer>
  `;
}

renderNav();
renderFooter();
