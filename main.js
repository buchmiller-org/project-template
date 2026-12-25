(() => {
  // Replace with your repository slug so localStorage keys never collide
  // with other projects hosted under buchmiller.org.
  const STORAGE_PREFIX = 'project-template.';

  function loadState(key, fallback = null) {
    try {
      const raw = window.localStorage.getItem(STORAGE_PREFIX + key);
      return raw === null ? fallback : JSON.parse(raw);
    } catch {
      return fallback;
    }
  }

  function saveState(key, value) {
    try {
      window.localStorage.setItem(STORAGE_PREFIX + key, JSON.stringify(value));
    } catch {
      // Ignore storage quota / private browsing errors
    }
  }

  // Entry point
  void loadState;
  void saveState;
})();
