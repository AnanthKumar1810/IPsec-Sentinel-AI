import re

with open('src/index.css', 'r') as f:
    css = f.read()

# 1. Clean up duplicate `.card` definitions and replace with a SINGLE ultra-premium definition
css = re.sub(r'\.card\s*\{.*?\}\n', '', css)
css = re.sub(r'\.card:hover\s*\{.*?\}\n', '', css)
css = re.sub(r'\.card\.kpi\s*\{.*?\}\n', '', css)
css = re.sub(r'\.card-head\s*\{.*?\}\n', '', css)
css = re.sub(r'\.card-body\s*\{.*?\}\n', '', css)
css = re.sub(r'\.card-title\s*\{.*?\}\n', '', css)

premium_card = """
.card {
  position: relative;
  overflow: hidden;
  background: var(--app-surface);
  border: 1px solid var(--app-line);
  border-radius: 16px;
  box-shadow: 0 4px 12px var(--app-shadow-soft);
  transition: box-shadow 0.3s ease, border-color 0.3s ease;
}
.card:hover {
  box-shadow: 0 12px 32px var(--app-shadow-hover);
  border-color: var(--app-line-hover);
}
.card.kpi {
  background: var(--app-elevated);
}
.card-head {
  padding: 24px 24px 0;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
}
.card-body {
  padding: 20px 24px 24px;
}
.card-title {
  color: var(--c-e4e9f1);
  font-size: 15px;
  font-weight: 600;
  letter-spacing: -0.015em;
  margin: 0;
  display: flex;
  align-items: center;
  gap: 10px;
}
.card-title svg {
  color: var(--app-blue);
  opacity: 0.8;
}
"""

# inject premium card at the end of root
css = css + premium_card

# 2. Modernize page-head to "breathe" more (less heavy)
css = re.sub(r'\.page-head \{[^}]*\}', '.page-head { display:flex; justify-content:space-between; align-items:flex-end; padding: 24px 14px 32px; gap: 24px; flex-wrap:wrap; }', css)
css = re.sub(r'\.page-title \{[^}]*\}', '.page-title { font-size: 26px; font-weight: 600; letter-spacing: -0.02em; margin: 0 0 6px 0; color: var(--c-f7f9fc); }', css)

# 3. Increase grid gap to space things out
css = re.sub(r'grid-gap:\s*14px;', 'grid-gap: 20px;', css)
css = re.sub(r'gap:\s*14px;', 'gap: 20px;', css)
# Specific grid-2 and kpi-grid
css = re.sub(r'\.grid-2\s*\{[^\}]*\}', '.grid-2 { display:grid; grid-template-columns:1fr 1fr; gap:24px; margin-bottom:24px; }', css)
css = re.sub(r'\.kpi-grid\s*\{[^\}]*\}', '.kpi-grid { display:grid; grid-template-columns:repeat(5, minmax(0, 1fr)); gap:20px; margin-bottom:24px; }', css)

# 4. Sidebar spacing (less heavy)
css = re.sub(r'\.sidebar\s*\{[^}]*\}', '.sidebar { position: fixed; inset: 0 auto 0 0; width: 260px; z-index: 30; background: var(--c-06080d); border-right: 1px solid var(--app-line); display: flex; flex-direction: column; transition: width .18s ease, transform .18s ease; }', css)
css = re.sub(r'\.brand\s*\{[^}]*\}', '.brand { display: flex; align-items: center; gap: 14px; height: 80px; padding: 0 20px; border-bottom: 1px solid var(--app-line); flex-shrink: 0; }', css)
css = re.sub(r'\.nav-link\s*\{[^}]*\}', '.nav-link { width: 100%; min-height: 38px; padding: 0 12px; display: flex; align-items: center; gap: 12px; color: var(--c-8293a9); background: transparent; border: 0; border-radius: 8px; text-align: left; font-size: 13px; font-weight: 500; transition: all .2s; white-space: nowrap; }', css)
css = re.sub(r'\.nav-scroll\s*\{[^}]*\}', '.nav-scroll { overflow-y: auto; flex: 1; padding: 24px 14px; scrollbar-width: none; }', css)

# 5. Make tables less heavy
css = re.sub(r'th\s*\{[^}]*\}', 'th { color: var(--c-8293a9); background: transparent; border-bottom: 1px solid var(--app-line); padding: 12px 14px; text-align: left; font-weight: 500; font-size: 11px; text-transform: uppercase; letter-spacing: .05em; }', css)
css = re.sub(r'td\s*\{[^}]*\}', 'td { padding: 14px; border-bottom: 1px solid var(--app-line); }', css)
css = re.sub(r'tbody tr:hover\s*\{[^}]*\}', 'tbody tr:hover { background: var(--app-elevated); }', css)

# 6. Buttons
css = re.sub(r'\.btn\s*\{[^}]*\}', '.btn { display:inline-flex; align-items:center; justify-content:center; gap:8px; height:36px; padding:0 16px; border-radius:8px; font-size:13px; font-weight:500; transition:all .2s; background:var(--app-elevated); border:1px solid var(--app-line); color:var(--c-e4e9f1); }', css)
css = re.sub(r'\.btn:hover\s*\{[^}]*\}', '.btn:hover { background:var(--app-line); }', css)

with open('src/index.css', 'w') as f:
    f.write(css)

print("Hyper-premium minimalist styling applied!")
