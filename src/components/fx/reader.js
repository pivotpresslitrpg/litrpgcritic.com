const one = selector => document.querySelector(selector);
const theme = one('[data-theme-toggle]');
const scheme = matchMedia('(prefers-color-scheme: dark)');
function syncTheme() {
  const dark = (document.documentElement.style.colorScheme || (scheme.matches ? 'dark' : 'light')) === 'dark';
  theme.title = theme.ariaLabel = dark ? 'Use light theme' : 'Use dark theme';
  return dark;
}
syncTheme();
scheme.addEventListener('change', syncTheme);
theme.onclick = () => {
  const value = syncTheme() ? 'light' : 'dark';
  document.documentElement.style.colorScheme = value;
  try { localStorage.setItem('lc:theme', value); } catch {}
  syncTheme();
};

const key = 'lc:reads:v1';
const reads = new Map();
function restore() {
  try {
    const saved = new Map(JSON.parse(localStorage.getItem(key) || '[]'));
    reads.clear();
    saved.forEach((kind, slug) => reads.set(slug, kind));
  } catch {}
  render();
}
function render() {
  const level = 1 + Math.floor(reads.size / 3);
  one('[popovertarget="trophies"]').setAttribute('aria-label', 'LV ' + level + ' · Reading achievements');
  one('[data-level]').textContent = 'LV ' + level;
  one('[data-score]').textContent = 'Level ' + level + ' · ' + reads.size * 10 + ' XP';
  document.querySelectorAll('[data-kind]').forEach(row => {
    const { kind, goal } = row.dataset;
    const count = [...reads.values()].filter(v => kind === 'all' || kind === v).length;
    row.classList.toggle('earned', count >= +goal);
    row.querySelector('span').textContent = count >= +goal ? 'Earned' : count + '/' + goal;
  });
}
restore();
addEventListener('storage', restore);
addEventListener('pageshow', restore);
one('[data-clear]').onclick = () => {
  reads.clear();
  try { localStorage.removeItem(key); } catch {}
  render();
};
const story = one('[data-story]');
if (story) {
  const meter = one('.xp');
  meter.hidden = false;
  let done = false;
  function progress() {
    const { height, bottom } = story.getBoundingClientRect();
    const fraction = Math.max(0, Math.min(1, 1 - Math.max(0, bottom - innerHeight - 1) / Math.max(1, height)));
    meter.style.transform = 'scaleX(' + fraction + ')';
    meter.setAttribute('aria-valuenow', Math.floor(fraction * 100));
    if (done || fraction < 1 || !scrollY) return;
    done = true;
    restore();
    if (reads.has(location.pathname)) return;
    reads.set(location.pathname, story.closest('[data-read]').dataset.read);
    try { localStorage.setItem(key, JSON.stringify([...reads])); } catch {}
    render();
    const toast = one('.reward');
    toast.querySelector('span').textContent = 'Quest complete · +10 XP';
    toast.classList.add('show');
    setTimeout(() => toast.classList.remove('show'), 3500);
  }
  addEventListener('scroll', progress, { passive: true });
  addEventListener('resize', progress);
  progress();
}
const pick = one('[data-pick]');
if (pick) pick.onclick = event => {
  if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
  const cards = document.querySelectorAll('[data-post] a');
  if (!cards.length) return;
  event.preventDefault();
  location.assign(cards[Math.floor(Math.random() * cards.length)].href);
};
document.querySelectorAll('.action, .book, [data-post]').forEach(el => {
  el.append(one('#glint').content.cloneNode(true));
  el.addEventListener('click', () => {
    if (!matchMedia('(prefers-reduced-motion: reduce)').matches)
      el.lastElementChild.animate([{transform:'scale(1.6) rotate(45deg)',opacity:1},{opacity:0}],350);
  });
});
