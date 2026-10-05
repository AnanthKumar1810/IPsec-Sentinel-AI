import re

with open('src/index.css', 'r') as f:
    css = f.read()

# Add a sophisticated radial glow to the body for both dark and light modes
# Dark mode: dark deep blue glow at the top center
# Light mode: clean white with a very soft slate/blue hue at the top
css = re.sub(r'body\s*\{[^}]*\}', 'body { margin: 0; min-width: 320px; color: var(--c-f7f9fc); font-family: var(--app-font-sans); font-size: 13px; line-height: 1.5; background-color: var(--c-06080d); background-image: radial-gradient(100% 100% at 50% 0%, rgba(79, 124, 255, 0.08) 0%, transparent 50%), radial-gradient(100% 100% at 50% 100%, rgba(34, 184, 207, 0.04) 0%, transparent 50%); background-attachment: fixed; }', css)

# Make sure html is transparent so body shows through
css = re.sub(r'html\s*\{[^}]*\}', 'html { background: var(--c-06080d); min-height: 100vh; }', css)

# The sidebar shouldn't be completely opaque if we want the glow to be visible, or we keep it opaque but with the gradient.
css = re.sub(r'\.sidebar\s*\{[^}]*\}', '.sidebar { position: fixed; inset: 0 auto 0 0; width: 260px; z-index: 30; background: rgba(var(--c-06080d-rgb, 6, 8, 13), 0.6); backdrop-filter: blur(20px); border-right: 1px solid var(--app-line); display: flex; flex-direction: column; transition: width .18s ease, transform .18s ease; }', css)

# Same for topbar
css = re.sub(r'\.topbar\s*\{[^}]*\}', '.topbar { position: sticky; top: 0; z-index: 20; height: 64px; background: rgba(var(--c-06080d-rgb, 6, 8, 13), 0.6); backdrop-filter: blur(20px); border-bottom: 1px solid var(--app-line); display: flex; align-items: center; gap: 18px; padding: 0 26px; }', css)

with open('src/index.css', 'w') as f:
    f.write(css)

print("Added premium radial background glow & frosted navigation!")
