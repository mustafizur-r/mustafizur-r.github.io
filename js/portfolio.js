const root = document.documentElement;
const menu = document.querySelector('#menu');
const navigation = document.querySelector('#navigation');
const language = document.querySelector('#language');
const theme = document.querySelector('#theme');
const systemTheme = matchMedia('(prefers-color-scheme: dark)');
const compact = matchMedia('(max-width: 46rem)');
const filters = [...document.querySelectorAll('[data-filter]')];
const papers = [...document.querySelectorAll('.paper')];
const sections = [...navigation.querySelectorAll('a[href^="#"]')].map(link => document.getElementById(link.hash.slice(1))).filter(Boolean);

function readSetting(key) {
  try { return localStorage.getItem('academic-portfolio-' + key); } catch { return null; }
}
function saveSetting(key, value) {
  try { localStorage.setItem('academic-portfolio-' + key, value); } catch { /* Storage is optional. */ }
}
function updateTheme(value) {
  root.dataset.theme = value || (systemTheme.matches ? 'dark' : 'light');
  const dark = root.dataset.theme === 'dark';
  const label = root.lang === 'ja' ? (dark ? 'ライトモードに切替' : 'ダークモードに切替')
    : (dark ? 'Switch to light mode' : 'Switch to dark mode');
  theme.setAttribute('aria-label', label);
  theme.title = label;
}
theme.addEventListener('click', () => {
  const next = root.dataset.theme === 'dark' ? 'light' : 'dark';
  saveSetting('theme', next);
  updateTheme(next);
});
systemTheme.addEventListener('change', () => updateTheme(readSetting('theme')));

function setMenu(open) { menu.setAttribute('aria-expanded', String(open)); }
menu.addEventListener('click', () => setMenu(menu.getAttribute('aria-expanded') !== 'true'));
navigation.addEventListener('click', () => setMenu(false));
compact.addEventListener('change', event => {
  if (!event.matches) setMenu(false);
});
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && menu.getAttribute('aria-expanded') === 'true') {
    setMenu(false);
    menu.focus();
  }
});
document.addEventListener('click', event => {
  if (!event.target.closest('header')) setMenu(false);
});

function announceCount() {
  const count = papers.filter(paper => !paper.hidden).length;
  document.querySelector('#result').textContent = root.lang === 'ja' ? count + '件を表示' : count + ' records shown';
}
function filterPapers(type) {
  filters.forEach(button => button.setAttribute('aria-pressed', String(button.dataset.filter === type)));
  papers.forEach(paper => { paper.hidden = type !== 'all' && type !== paper.dataset.type; });
  announceCount();
}
filters.forEach(button => button.addEventListener('click', () => filterPapers(button.dataset.filter)));
function revealCitation() {
  const target = document.getElementById(location.hash.slice(1));
  const paper = target?.closest('.paper');
  if (paper?.hidden) {
    filterPapers('all');
    paper.scrollIntoView();
  }
}
window.addEventListener('hashchange', revealCitation);
const alternatePage = language.getAttribute('href');
function syncLanguageLink() {
  if (!document.body.classList.contains('blog-page')) language.setAttribute('href', alternatePage + location.hash);
}
syncLanguageLink();
window.addEventListener('hashchange', syncLanguageLink);
updateTheme(readSetting('theme'));
function highlightSection() {
  if (!sections.length) return;
  const boundary = document.querySelector('header').offsetHeight + 48;
  let current = '';
  sections.forEach(section => {
    if (section.getBoundingClientRect().top <= boundary) current = '#' + section.id;
  });
  if (window.innerHeight + window.scrollY >= root.scrollHeight - 2) current = '#contact';
  navigation.querySelectorAll('a[href^="#"]').forEach(link => {
    if (link.getAttribute('href') === current) link.setAttribute('aria-current', 'location');
    else link.removeAttribute('aria-current');
  });
}
highlightSection();
window.addEventListener('scroll', highlightSection, { passive: true });
window.addEventListener('resize', highlightSection);

const viewer = document.querySelector('#figure-viewer');
if (viewer) initializeViewer(viewer);

const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)');
const reducedData = matchMedia('(prefers-reduced-data: reduce)');

function manageVideo(video, panel) {
  let near = false;
  let visible = false;
  let manualPause = false;
  let automatic = false;
  let expectedPauses = 0;
  let blocked = false;

  function load() {
    if (!video.hasAttribute('src')) video.src = video.dataset.src;
  }
  function pause() {
    if (!video.paused) {
      expectedPauses++;
      video.pause();
    }
    automatic = false;
  }
  function play(auto) {
    load();
    automatic = auto;
    video.play().catch(error => {
      if (error.name === 'NotAllowedError') blocked = true;
      // Native controls remain available when automatic playback is declined.
    });
  }
  function update() {
    if (panel.hidden || document.hidden) { pause(); return; }
    if (near) load();
    const allowAuto = !reducedMotion.matches && !reducedData.matches && !navigator.connection?.saveData;
    if (!visible || (automatic && !allowAuto)) pause();
    else if (allowAuto && !manualPause && !blocked && video.paused) play(true);
  }
  video.addEventListener('pause', () => {
    if (expectedPauses) expectedPauses--;
    else manualPause = true;
  });
  video.addEventListener('play', () => {
    manualPause = false;
    if (panel.hidden || document.hidden) pause();
  });
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(([entry]) => {
      near = entry.isIntersecting;
      if (near && !panel.hidden && !document.hidden) load();
    }, {rootMargin: '180px 0px'}).observe(video);
    new IntersectionObserver(([entry]) => {
      // A landscape viewport may be shorter than the player.
      const height = Math.min(entry.boundingClientRect.height, entry.rootBounds?.height || innerHeight);
      visible = entry.isIntersecting && entry.intersectionRect.height >= height * .5;
      update();
    }, {threshold: Array.from({length: 21}, (_, i) => i / 20)}).observe(video);
  }
  document.addEventListener('visibilitychange', update);
  reducedMotion.addEventListener('change', update);
  reducedData.addEventListener('change', update);
  navigator.connection?.addEventListener('change', update);
  return {
    toggle(open) {
      if (!open) { near = visible = false; pause(); }
      else if (!('IntersectionObserver' in window)) load();
    },
    reveal() {
      video.scrollIntoView({block: 'center', behavior: 'instant'});
      video.focus({preventScroll: true});
      manualPause = blocked = false;
      play(false);
    }
  };
}

document.querySelectorAll('.study').forEach(card => {
  const toggle = card.querySelector('.study-toggle');
  const panel = document.getElementById(toggle.getAttribute('aria-controls'));
  const players = [...panel.querySelectorAll('video')].map(video => manageVideo(video, panel));
  function expand(open) {
    toggle.setAttribute('aria-expanded', String(open));
    panel.hidden = !open;
    players.forEach(player => player.toggle(open));
  }
  toggle.addEventListener('click', () => expand(panel.hidden));
  panel.querySelector('.study-close').addEventListener('click', () => {
    expand(false);
    toggle.focus({preventScroll: true});
    toggle.scrollIntoView({block: 'center', behavior: 'instant'});
  });
  card.querySelector('[data-play-demo]')?.addEventListener('click', event => {
    if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    expand(true);
    players[0].reveal();
  });
});

function initializeViewer(viewer) {
  const viewerImage = viewer.querySelector('img');
  const figureScroll = viewer.querySelector('.figure-scroll');
  const zoom = viewer.querySelector('.zoom');
  function setActualSize(actual) {
    figureScroll.classList.toggle('actual', actual);
    zoom.setAttribute('aria-pressed', String(actual));
    figureScroll.scrollTo(0, 0);
  }
  // On touch screens a tap toggles between the complete diagram and a detail.
  viewerImage.addEventListener('click', event => {
    const bounds = viewerImage.getBoundingClientRect();
    const x = (event.clientX - bounds.left) / bounds.width;
    const y = (event.clientY - bounds.top) / bounds.height;
    const actual = zoom.getAttribute('aria-pressed') !== 'true';
    setActualSize(actual);
    if (actual) figureScroll.scrollTo(x * viewerImage.clientWidth - figureScroll.clientWidth / 2,
      y * viewerImage.clientHeight - figureScroll.clientHeight / 2);
  });
  zoom.addEventListener('click', () => {
    setActualSize(zoom.getAttribute('aria-pressed') !== 'true');
    figureScroll.focus();
  });
  document.querySelectorAll('.plate').forEach(link => {
    if (!viewer.showModal) return;
    link.setAttribute('aria-haspopup', 'dialog');
    link.addEventListener('click', event => {
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      link.focus({ preventScroll: true });
      const figure = link.querySelector('img');
      viewer.querySelector('h2').textContent = link.closest('.study').querySelector('h3').textContent;
      viewerImage.alt = figure.alt;
      viewerImage.src = link.href;
      setActualSize(false);
      viewer.querySelector('.original').href = link.href;
      viewer.showModal();
    });
  });

}
