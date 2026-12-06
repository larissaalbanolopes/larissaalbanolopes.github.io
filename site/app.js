// The page is complete without this file. It only adds the sunset and the photo fallback.
const photo = document.querySelector('[data-testid=photo]');
const silhouette = document.querySelector('[data-testid=silhouette]');

function showSilhouette() {
  photo.hidden = true;
  silhouette.removeAttribute('hidden');
}

if (photo.complete && !photo.naturalWidth) showSilhouette();
else photo.addEventListener('error', showSilhouette);

const sun = document.querySelector('[data-decor=sun]');
const stillness = matchMedia('(prefers-reduced-motion: reduce)');

function setSun() {
  sun.style.translate = stillness.matches ? '' : `0 ${Math.min(scrollY * 0.3, 190)}px`;
}

addEventListener('scroll', setSun, { passive: true });
stillness.addEventListener('change', setSun);
setSun();
