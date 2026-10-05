import re

with open('src/index.css', 'r') as f:
    css = f.read()

# Define pure rgb variables
def root_vars(m):
    return ':root {\n  --app-bg-rgb: 6, 8, 13;\n' + m.group(1) + '\n}'
def light_vars(m):
    return 'html.light {\n  --app-bg-rgb: 255, 255, 255;\n' + m.group(1) + '\n}'

if '--app-bg-rgb' not in css:
    css = re.sub(r':root\s*\{([^}]*)\}', root_vars, css, count=1)
    css = re.sub(r'html\.light\s*\{([^}]*)\}', light_vars, css, count=1)

# Apply to sidebar and topbar correctly
css = re.sub(r'\.sidebar\s*\{[^}]*\}', '.sidebar { position: fixed; inset: 0 auto 0 0; width: 260px; z-index: 30; background: rgba(var(--app-bg-rgb), 0.65); backdrop-filter: blur(20px); -webkit-backdrop-filter: blur(20px); border-right: 1px solid var(--app-line); display: flex; flex-direction: column; transition: width .18s ease, transform .18s ease; }', css)
css = re.sub(r'\.topbar\s*\{[^}]*\}', '.topbar { position: sticky; top: 0; z-index: 20; height: 64px; background: rgba(var(--app-bg-rgb), 0.65); backdrop-filter: blur(20px); -webkit-backdrop-filter: blur(20px); border-bottom: 1px solid var(--app-line); display: flex; align-items: center; gap: 18px; padding: 0 26px; }', css)

# Make sure buttons look extremely sleek
css = re.sub(r'\.btn\s*\{[^}]*\}', '.btn { display:inline-flex; align-items:center; justify-content:center; gap:8px; height:36px; padding:0 16px; border-radius:8px; font-size:13px; font-weight:500; transition:all .2s; background:var(--app-surface); border:1px solid var(--app-line); color:var(--c-e4e9f1); box-shadow: 0 1px 2px rgba(0,0,0,0.05); }', css)
css = re.sub(r'\.btn:hover\s*\{[^}]*\}', '.btn:hover { background:var(--app-elevated); border-color: var(--c-7f8a9d); }', css)
css = re.sub(r'\.btn\.primary\s*\{[^}]*\}', '.btn.primary { background:var(--app-blue); border:1px solid var(--app-blue); color:#fff; box-shadow: 0 2px 8px rgba(79,124,255,0.25); }', css)
css = re.sub(r'\.btn\.primary:hover\s*\{[^}]*\}', '.btn.primary:hover { background:var(--c-3b82f6); opacity:0.9; }', css)

with open('src/index.css', 'w') as f:
    f.write(css)

print("Glassmorphism and button polish complete!")
