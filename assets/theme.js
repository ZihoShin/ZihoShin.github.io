(() => {
  const key = 'ziho-theme';
  const root = document.documentElement;
  let theme = 'system';
  try {
    const saved = localStorage.getItem(key);
    if (saved === 'light' || saved === 'dark') theme = saved;
  } catch {}
  root.dataset.theme = theme;
  document.addEventListener('DOMContentLoaded', () => {
    const select = document.getElementById('theme-choice');
    select.value = theme;
    select.parentElement.hidden = false;
    select.addEventListener('change', () => {
      root.dataset.theme = select.value;
      try {
        if (select.value === 'system') localStorage.removeItem(key);
        else localStorage.setItem(key, select.value);
      } catch {}
    });
  });
})();
