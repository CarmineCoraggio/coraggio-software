(() => {
  try {
    const theme = localStorage.getItem('coraggio-theme');
    if (theme === 'light' || theme === 'dark') document.documentElement.dataset.theme = theme;
  } catch {
    // Se il browser blocca lo storage, usa la preferenza di sistema.
  }
})();
