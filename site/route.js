// Loaded before the page is drawn, so a link to a Case Study never shows the home first.
// Unknown addresses are the home.
function viewFor(hash) {
  return hash === '#case-1' ? 'case-1' : 'home';
}

document.documentElement.dataset.view = viewFor(location.hash);
