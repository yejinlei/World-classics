import re

# 1. Update index.html
with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Add head anti-flash script if not present
head_theme_script = """  <script>
    (function() {
      const saved = localStorage.getItem('world_classics_theme');
      if (saved === 'light') {
        document.documentElement.classList.add('theme-light');
      }
    })();
  </script>
"""
if 'world_classics_theme' not in html:
    html = html.replace('<!-- Tailwind CSS CDN -->', head_theme_script + '  <!-- Tailwind CSS CDN -->')

# Add Theme Toggle Button before GitHub link
old_github = """      <div class="flex items-center space-x-3">
        <a href="https://github.com/yejinlei/World-classics" target="_blank" class="p-2 text-slate-400 hover:text-white transition rounded-full hover:bg-slate-800 text-lg" title="GitHub Repository">
          <i class="fa-brands fa-github"></i>
        </a>
      </div>"""

new_github = """      <div class="flex items-center space-x-2">
        <button id="theme-toggle-btn" onclick="toggleTheme()" class="p-2 text-slate-400 hover:text-amber-400 transition rounded-full hover:bg-slate-800 text-lg flex items-center justify-center w-9 h-9" title="切换白天/黑夜主题">
          <i id="theme-icon" class="fa-solid fa-sun text-amber-400"></i>
        </button>
        <a href="https://github.com/yejinlei/World-classics" target="_blank" class="p-2 text-slate-400 hover:text-white transition rounded-full hover:bg-slate-800 text-lg" title="GitHub Repository">
          <i class="fa-brands fa-github"></i>
        </a>
      </div>"""

if old_github in html:
    html = html.replace(old_github, new_github)
    print("Added theme toggle button to index.html")
else:
    print("Warning: old_github not matched in index.html")

# Update cache buster in index.html
html = re.sub(r'style\.css\?v=[^"\'\s>]+', 'style.css?v=20261129_V14_THEME_SWITCH', html)
html = re.sub(r'app\.js\?v=[^"\'\s>]+', 'app.js?v=20261129_V14_THEME_SWITCH', html)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("Updated index.html successfully.")

# 2. Update app.js
with open('app.js', 'r', encoding='utf-8') as f:
    app_js = f.read()

theme_js_code = """
// =========================================================================
// Day/Night Theme Management (白天/黑夜主题切换)
// =========================================================================

function initTheme() {
  const saved = localStorage.getItem('world_classics_theme');
  const isLight = saved === 'light';
  applyTheme(isLight);
}

function toggleTheme() {
  const isCurrentLight = document.body.classList.contains('theme-light') || document.documentElement.classList.contains('theme-light');
  const nextIsLight = !isCurrentLight;
  applyTheme(nextIsLight);
  localStorage.setItem('world_classics_theme', nextIsLight ? 'light' : 'dark');
}

function applyTheme(isLight) {
  const icon = document.getElementById('theme-icon');
  const btn = document.getElementById('theme-toggle-btn');
  
  if (isLight) {
    document.body.classList.add('theme-light');
    document.documentElement.classList.add('theme-light');
    if (icon) {
      icon.className = 'fa-solid fa-moon text-indigo-500';
    }
    if (btn) {
      btn.title = '当前为白天模式，点击切换至黑夜深邃主题';
    }
  } else {
    document.body.classList.remove('theme-light');
    document.documentElement.classList.remove('theme-light');
    if (icon) {
      icon.className = 'fa-solid fa-sun text-amber-400';
    }
    if (btn) {
      btn.title = '当前为黑夜模式，点击切换至白天典雅主题';
    }
  }

  // Trigger charts resize & redraw to fit new background
  setTimeout(() => {
    window.dispatchEvent(new Event('resize'));
  }, 100);
}
"""

if 'function toggleTheme()' not in app_js:
    # Inject before DOMContentLoaded
    target = 'document.addEventListener("DOMContentLoaded", () => {'
    app_js = app_js.replace(target, theme_js_code + '\n' + target + '\n  initTheme();')
    print("Injected theme management functions into app.js")

with open('app.js', 'w', encoding='utf-8') as f:
    f.write(app_js)

print("Updated app.js successfully.")
