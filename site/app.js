// The home is complete without this file. It adds the sunset, the photo fallback,
// the navigation marks, the entrance motion and the Case Studies.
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
const sections = [...document.querySelectorAll('#home section[id]')];
const sectionLinks = [...document.querySelectorAll('nav a')];

// On narrow screens the navigation is a menu. Following a link closes it.
const menu = document.querySelector('#sections');
menu.addEventListener('click', (event) => {
  if (event.target.closest('a') && menu.matches(':popover-open')) menu.hidePopover();
});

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
  if (document.documentElement.dataset.view !== 'home') current = undefined;
  for (const link of sectionLinks) {
    if (current && link.hash === `#${current.id}`) link.setAttribute('aria-current', 'true');
    else link.removeAttribute('aria-current');
  }
}

addEventListener('scroll', markCurrentSection, { passive: true });
addEventListener('resize', markCurrentSection);
addEventListener('hashchange', markCurrentSection);
markCurrentSection();

// If the public resume is missing, announce that state and restart one polite toast on repeat clicks.
const resumeLink = document.querySelector('[data-resume]');
const toast = document.querySelector('.toast');
const resumeStatus = document.querySelector('#resume-status');
let toastTimer;

fetch(resumeLink.href, { method: 'HEAD' }).then((response) => {
  if (response.ok) {
    resumeLink.removeAttribute('aria-disabled');
    resumeLink.removeAttribute('aria-describedby');
    resumeStatus.hidden = true;
    return;
  }
  resumeStatus.textContent = 'Resume coming soon';
  resumeStatus.hidden = false;
}).catch(() => {
  resumeStatus.textContent = 'Resume coming soon';
  resumeStatus.hidden = false;
});

resumeLink.addEventListener('click', (event) => {
  if (resumeLink.getAttribute('aria-disabled') !== 'true') return;
  event.preventDefault();
  toast.textContent = 'Resume coming soon';
  toast.hidden = false;
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => { toast.hidden = true; }, 2600);
});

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

// Home and Case Studies share one page. route.js decides which one an address shows.
const root = document.documentElement;
const homeTitle = document.title;
// Marks history entries this page already knows, to tell them from typed addresses.
const KNOWN = { known: true };
const titleOf = (view) => document.querySelector(`#${view} h1`);

function show(view) {
  root.dataset.view = view;
  document.title = view === 'home' ? homeTitle : `${titleOf(view).textContent} | Larissa Albano Lopes`;
  markCurrentSection();
}

// Where a visitor lands after following a link that changes the view.
function arrive(hash) {
  const view = viewFor(hash);
  const target = view === 'home' ? document.getElementById(hash.slice(1)) : titleOf(view);
  if (view === 'home' && target && target !== document.body) {
    target.setAttribute('tabindex', '-1');
    target.scrollIntoView({ behavior: 'instant' });
  } else {
    scrollTo({ top: 0, behavior: 'instant' });
  }
  target?.focus({ preventScroll: true });
}

document.addEventListener('click', (event) => {
  const link = event.target.closest('a[href^="#"]');
  if (!link || event.button || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
  // Moving around the home is left to the browser.
  if (root.dataset.view === 'home' && viewFor(link.hash) === 'home') return;
  event.preventDefault();
  if (location.hash !== link.hash) history.pushState(KNOWN, '', link.hash);
  show(viewFor(link.hash));
  arrive(link.hash);
});

// Back and forward: the browser restores the scroll position by itself.
addEventListener('popstate', (event) => {
  const view = viewFor(location.hash);
  const typed = !event.state;
  if (typed) history.replaceState(KNOWN, ''); // also covers links the browser followed itself
  if (view === root.dataset.view) return;
  show(view);
  if (typed) arrive(location.hash);
});

history.replaceState(KNOWN, '');
if (root.dataset.view !== 'home') {
  show(root.dataset.view);
  titleOf(root.dataset.view).focus({ preventScroll: true });
}
