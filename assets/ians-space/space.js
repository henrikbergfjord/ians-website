const universe = document.querySelector('.universe');
const toggle = document.querySelector('.orbit-toggle');
toggle?.addEventListener('click', () => {
  const paused = universe.classList.toggle('paused');
  toggle.setAttribute('aria-pressed', String(paused));
  const english = document.documentElement.lang === 'en';
  toggle.textContent = english ? (paused ? 'Resume motion' : 'Pause motion') : (paused ? 'Start bevegelse' : 'Pause bevegelse');
});

// When Escape closes the mobile menu, return focus to its trigger.
document.addEventListener('keydown', event => {
  const homeMenu = document.querySelector('.space-home .menu');
  const homeNav = document.querySelector('.space-home #main-nav');
  if (event.key === 'Escape' && homeMenu?.getAttribute('aria-expanded') === 'true' && homeNav?.contains(document.activeElement)) {
    homeMenu.focus();
  }
});

// The mobile contact link disappears when home.js closes the menu.
// Give showModal() a visible focus target to restore on close.
document.querySelector('.space-home #main-nav [data-dialog="kontakt"]')?.addEventListener('click', () => {
  const trigger = document.querySelector('.space-home .menu');
  if (trigger?.getAttribute('aria-expanded') === 'true' && trigger.getClientRects().length) {
    trigger.focus();
  }
}, { capture: true });
