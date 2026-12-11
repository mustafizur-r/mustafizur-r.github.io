const search = document.querySelector('#article-search');
const japanese = document.documentElement.lang === 'ja';
if (search) {
  const category = document.querySelector('#article-category');
  const cards = [...document.querySelectorAll('.article-grid > div')];
  const status = document.querySelector('#article-status');
  const pagination = document.querySelector('.blog-pagination');
  let page = 1;
  const pageSize = 6;
  function render() {
    const query = search.value.normalize('NFKC').trim().toLocaleLowerCase();
    const matches = cards.filter(card =>
      (!category.value || card.dataset.category === category.value) &&
      (card.textContent + ' ' + card.dataset.tags).normalize('NFKC').toLocaleLowerCase().includes(query));
    const pages = Math.max(1, Math.ceil(matches.length / pageSize));
    page = Math.max(1, Math.min(page, pages));
    const visible = new Set(matches.slice((page - 1) * pageSize, page * pageSize));
    cards.forEach(card => { card.hidden = !visible.has(card); });
    if (cards.length) status.textContent = matches.length
      ? (japanese ? matches.length + ' 件の記事' : matches.length + (matches.length === 1 ? ' article' : ' articles'))
      : (japanese ? '条件に一致する記事はありません。' : 'No articles match your search.');
    pagination.hidden = pages < 2;
    pagination.querySelector('span').textContent = page + ' / ' + pages;
    pagination.firstElementChild.disabled = page === 1;
    pagination.lastElementChild.disabled = page === pages;
  }
  function reset() { page = 1; render(); }
  search.addEventListener('input', reset);
  category.addEventListener('change', reset);
  pagination.querySelectorAll('button').forEach(button => button.addEventListener('click', () => {
    page += Number(button.dataset.page);
    render();
    const first = document.querySelector('.article-grid div:not([hidden]) h3 a');
    first?.focus();
  }));
  render();
}
document.querySelector('#copy-link')?.addEventListener('click', async event => {
  const status = event.currentTarget.parentElement.querySelector('[role=status]');
  try {
    await navigator.clipboard.writeText(location.href.split('#')[0]);
    status.textContent = japanese ? 'コピーしました。' : 'Link copied.';
  } catch { status.textContent = location.href.split('#')[0]; }
});
document.querySelectorAll('.blog-video').forEach(link => link.addEventListener('click', event => {
  if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
  event.preventDefault();
  const video = document.createElement('video');
  video.controls = true;
  video.playsInline = true;
  video.preload = 'none';
  video.src = link.href;
  video.setAttribute('aria-label', link.textContent);
  link.replaceWith(video);
  video.focus();
  video.play().catch(() => {});
}));
