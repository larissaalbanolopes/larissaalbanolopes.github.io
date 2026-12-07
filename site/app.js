// The page is complete without this file. It only adds the sunset and the photo fallback.
const photo = document.querySelector('.portrait img');
const silhouette = document.querySelector('.portrait svg');

function showSilhouette() {
  photo.hidden = true;
  silhouette.removeAttribute('hidden');
}

if (photo.complete && !photo.naturalWidth) showSilhouette();
else photo.addEventListener('error', showSilhouette);

const sun = document.querySelector('[data-decor=sun]');
const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)');

function setSun() {
  sun.style.translate = reducedMotion.matches ? '' : `0 ${Math.min(scrollY * 0.3, 190)}px`;
}

addEventListener('scroll', setSun, { passive: true });
reducedMotion.addEventListener('change', setSun);
setSun();

// Mark the section being read. Sections without a link leave the navigation unmarked.
const sections = [...document.querySelectorAll('main section[id]')];
const sectionLinks = [...document.querySelectorAll('nav a')];

function markCurrentSection() {
  // Links stop sections 76px below the top (scroll-padding-top in styles.css), give or take a pixel or two.
  let current = sections.findLast((s) => s.getBoundingClientRect().top <= 78);
  // The last sections may never get that high. At the end of the page, trust the link
  // that was followed, and otherwise take the last section.
  if (innerHeight + scrollY >= document.documentElement.scrollHeight - 2) {
    const followed = sections.find((s) => `#${s.id}` === location.hash);
    const onScreen = followed && followed.getBoundingClientRect().bottom > 76;
    current = onScreen ? followed : sections.at(-1);
  }
  for (const link of sectionLinks) {
    if (current && link.hash === `#${current.id}`) link.setAttribute('aria-current', 'true');
    else link.removeAttribute('aria-current');
  }
}

addEventListener('scroll', markCurrentSection, { passive: true });
addEventListener('resize', markCurrentSection);
addEventListener('hashchange', markCurrentSection);
markCurrentSection();

// Blocks fade in once. They are hidden only here, so the page is complete without JavaScript.
if (!reducedMotion.matches) {
  const entrance = new IntersectionObserver((entries) => {
    for (const { isIntersecting, target } of entries) {
      if (!isIntersecting) continue;
      target.classList.add('entering');
      target.classList.remove('waiting');
      entrance.unobserve(target);
    }
  }, { threshold: 0.08 });

  for (const block of document.querySelectorAll('.reveal')) {
    block.classList.add('waiting');
    entrance.observe(block);
  }
}
