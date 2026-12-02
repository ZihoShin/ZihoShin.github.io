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
    const picker = document.querySelector('.zr-theme');
    if (!picker) return;
    const trigger = picker.querySelector('.theme-trigger');
    const options = picker.querySelector('#theme-options');
    const buttons = Array.from(options.querySelectorAll('button'));
    function refresh() {
      const current = buttons.find(button => button.dataset.mode === theme);
      trigger.replaceChildren(current.firstElementChild.cloneNode(true));
      trigger.setAttribute('aria-label', 'Choose theme. Current: ' + current.title);
      trigger.title = trigger.getAttribute('aria-label');
      buttons.forEach(button => button.setAttribute('aria-pressed', String(button === current)));
    }
    function close() {
      options.hidden = true;
      trigger.setAttribute('aria-expanded', 'false');
    }
    trigger.onclick = event => {
      if (!options.hidden) return close();
      options.hidden = false;
      trigger.setAttribute('aria-expanded', 'true');
      if (event.detail === 0) options.querySelector('[aria-pressed="true"]').focus();
    };
    buttons.forEach(button => button.onclick = () => {
      theme = button.dataset.mode;
      root.dataset.theme = theme;
      try {
        if (theme === 'system') localStorage.removeItem(key);
        else localStorage.setItem(key, theme);
      } catch {}
      refresh();
      close();
      trigger.focus();
    });
    document.addEventListener('click', event => { if (!picker.contains(event.target)) close(); });
    picker.addEventListener('focusout', event => { if (event.relatedTarget && !picker.contains(event.relatedTarget)) close(); });
    picker.addEventListener('keydown', event => {
      if (event.key === 'Escape') { close(); trigger.focus(); }
    });
    refresh();
    picker.hidden = false;
  });
})();
