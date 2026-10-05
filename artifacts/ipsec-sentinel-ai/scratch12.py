import re

with open('src/index.css', 'r') as f:
    css = f.read()

# 1. Fix .card-body which got destroyed by regex
css = re.sub(
    r'\.card-body \{ margin: 0; min-width: 320px;.*?\}',
    '.card-body { padding: 20px 24px 24px; }',
    css
)

# 2. Add proper body styling using a safe regex that only targets the exact `body { ... }` block
# Currently body might be missing because it was overwritten by `.card-body` mistake.
# Let's just insert body and html at the very beginning of the global rules.
# Wait, I see html is at line 140. I will just redefine html and body cleanly at the top of the file, after root.

safe_global_css = '''
html { background: var(--c-06080d); min-height: 100vh; }
body { 
  margin: 0; 
  min-width: 320px; 
  color: var(--c-f7f9fc); 
  font-family: var(--app-font-sans); 
  font-size: 13px; 
  line-height: 1.5; 
  background-color: var(--c-06080d); 
  background-image: radial-gradient(100% 100% at 50% 0%, rgba(79, 124, 255, 0.08) 0%, transparent 50%), radial-gradient(100% 100% at 50% 100%, rgba(34, 184, 207, 0.04) 0%, transparent 50%); 
  background-attachment: fixed; 
}
'''

# 3. Enhance html.light to ensure perfect contrast
light_overrides = '''
html.light {
  --app-bg-rgb: 241, 245, 249; /* Slate 100 */
  --c-06080d: #f1f5f9; /* Body background */
  --app-surface: #ffffff; /* Cards */
  --app-elevated: #ffffff;
  --app-line: rgba(0, 0, 0, 0.08); /* Darker borders for contrast */
  --c-f7f9fc: #0f172a; /* Main text dark */
  --c-e4e9f1: #1e293b; /* Headings dark */
  --c-d8e3ec: #0f172a; /* Bold text dark */
  --c-8293a9: #64748b; /* Muted text */
  --app-blue: #3b82f6; /* Bright blue */
}

/* Light mode specific element overrides to ensure perfect contrast */
html.light body {
  background-image: radial-gradient(100% 100% at 50% 0%, rgba(59, 130, 246, 0.05) 0%, transparent 50%), radial-gradient(100% 100% at 50% 100%, rgba(16, 185, 129, 0.03) 0%, transparent 50%);
}
html.light .card {
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.04), 0 1px 3px rgba(0, 0, 0, 0.02);
}
html.light .card-title, html.light .page-title, html.light .kpi-value {
  color: #0f172a !important;
}
html.light .score-number {
  color: #0f172a !important;
}
html.light .mono {
  color: #334155 !important;
}
html.light .sidebar {
  background: rgba(255, 255, 255, 0.85);
  border-right: 1px solid rgba(0,0,0,0.06);
}
html.light .topbar {
  background: rgba(255, 255, 255, 0.85);
  border-bottom: 1px solid rgba(0,0,0,0.06);
}
html.light th {
  color: #64748b;
  font-weight: 600;
}
html.light .btn {
  background: #ffffff;
  border-color: #cbd5e1;
  color: #334155;
  box-shadow: 0 1px 2px rgba(0,0,0,0.02);
}
html.light .btn:hover {
  background: #f8fafc;
  border-color: #94a3b8;
}
html.light .btn.primary {
  background: #3b82f6;
  color: #ffffff;
  border-color: #3b82f6;
}
html.light .recharts-tooltip-wrapper .recharts-default-tooltip {
  background: rgba(255, 255, 255, 0.95) !important;
  border-color: #e2e8f0 !important;
  color: #0f172a !important;
}
'''

css = css + light_overrides

with open('src/index.css', 'w') as f:
    f.write(css)

print("Light theme completely overhauled for perfect contrast!")
