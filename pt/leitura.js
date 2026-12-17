const navigation = document.querySelector('.reading-nav');
const toggle = navigation.querySelector('button');
const links = [...navigation.querySelectorAll('a[href^="#"]')];
const sections = links.map(link => document.getElementById(link.hash.slice(1)));
navigation.classList.add('ready');

function closeMenu() {
  toggle.setAttribute('aria-expanded', 'false');
}
toggle.addEventListener('click', () => {
  toggle.setAttribute('aria-expanded', String(toggle.getAttribute('aria-expanded') !== 'true'));
});
navigation.addEventListener('keydown', event => {
  if (event.key === 'Escape' && toggle.getAttribute('aria-expanded') === 'true') {
    closeMenu();
    toggle.focus();
  }
});
links.forEach((link, i) => link.addEventListener('click', () => {
  closeMenu();
  const target = sections[i];
  if (target.matches('details')) target.open = true;
  target.tabIndex = -1;
  target.focus({preventScroll: true});
}));

let scheduled = false;
let current = -1;
function markSection() {
  scheduled = false;
  let active = -1;
  sections.forEach((section, i) => {
    if (section.getBoundingClientRect().top <= 90) active = i;
  });
  if (active === current) return;
  links[current]?.removeAttribute('aria-current');
  links[active]?.setAttribute('aria-current', 'location');
  current = active;
}
function scheduleMark() {
  if (!scheduled) requestAnimationFrame(markSection);
  scheduled = true;
}
window.addEventListener('scroll', scheduleMark, {passive: true});
window.addEventListener('resize', scheduleMark);
markSection();
