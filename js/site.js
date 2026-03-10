/* Shared site scripts for Green Kitchen Home */

function setActiveNavLink() {
  const current = window.location.pathname.split('/').pop();
  const navLinks = document.querySelectorAll('nav a[href]');

  navLinks.forEach(link => {
    const href = link.getAttribute('href');
    if (href === current || (href === 'index.html' && (current === '' || current === 'index.html'))) {
      link.classList.add('active');
    }
  });
}

function initNavToggle() {
  const toggle = document.querySelector('.nav-toggle');
  const dimmer = document.querySelector('.nav-dimmer');
  const navLinks = document.querySelectorAll('.nav-menu a');
  if (!toggle) return;

  const setNavOpen = (isOpen) => {
    document.body.classList.toggle('nav-open', isOpen);
    toggle.setAttribute('aria-expanded', String(Boolean(isOpen)));
  };

  const closeMenu = () => setNavOpen(false);

  toggle.addEventListener('click', () => {
    setNavOpen(!document.body.classList.contains('nav-open'));
  });

  if (dimmer) {
    dimmer.addEventListener('click', closeMenu);
  }

  navLinks.forEach(link => {
    link.addEventListener('click', closeMenu);
  });

  window.addEventListener('resize', () => {
    if (window.innerWidth > 768) {
      closeMenu();
    }
  });

  window.addEventListener('keydown', (event) => {
    if (event.key === 'Escape') {
      closeMenu();
    }
  });
}

function initProductLightbox() {
  const productImage = document.querySelector('.product-image img');
  const lightbox = document.getElementById('lightbox');
  if (!productImage || !lightbox) return;

  const lightboxImg = lightbox.querySelector('img');

  productImage.addEventListener('click', () => {
    lightbox.style.display = 'flex';
    lightboxImg.src = productImage.src;
  });

  lightbox.addEventListener('click', () => {
    lightbox.style.display = 'none';
  });
}

async function initTemplates() {
  const load = async (selector, url) => {
    const container = document.querySelector(selector);
    if (!container) return;

    try {
      const res = await fetch(url);
      if (!res.ok) throw new Error();
      container.innerHTML = await res.text();
    } catch {
      // fall back to existing markup (if any)
    }
  };

  await Promise.all([
    load('#site-header', 'partials/header.html'),
    load('#site-footer', 'partials/footer.html'),
  ]);
}

document.addEventListener('DOMContentLoaded', async () => {
  await initTemplates();
  setActiveNavLink();
  initNavToggle();
  initProductLightbox();
});
