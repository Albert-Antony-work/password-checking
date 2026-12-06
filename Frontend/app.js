function attachRipple(selector = '.ripple-btn') {
  document.querySelectorAll(selector).forEach(btn => {
    btn.addEventListener('pointerdown', function (e) {
      const rect = this.getBoundingClientRect();
      const size = Math.max(rect.width, rect.height);
      const x = e.clientX - rect.left - size / 2;
      const y = e.clientY - rect.top - size / 2;

      const wave = document.createElement('span');
      wave.className = 'ripple-wave';
      wave.style.width = wave.style.height = `${size}px`;
      wave.style.left = `${x}px`;
      wave.style.top = `${y}px`;
      this.appendChild(wave);
      wave.addEventListener('animationend', () => wave.remove());
    });
  });
}

function initTheme() {
  const saved = localStorage.getItem('tg_edu_theme');
  if (saved === 'dark') {
    document.body.classList.add('dark-theme');
  }
}

function toggleTheme() {
  const isDark = document.body.classList.toggle('dark-theme');
  localStorage.setItem('tg_edu_theme', isDark ? 'dark' : 'light');
  updateThemeIcon();
}

function updateThemeIcon() {
  const moon = document.getElementById('icon-moon');
  const sun = document.getElementById('icon-sun');
  if (!moon || !sun) return;
  const isDark = document.body.classList.contains('dark-theme');
  moon.style.display = isDark ? 'none' : 'block';
  sun.style.display = isDark ? 'block' : 'none';
}

document.addEventListener('DOMContentLoaded', () => {
  initTheme();
  updateThemeIcon();
  attachRipple();
});
