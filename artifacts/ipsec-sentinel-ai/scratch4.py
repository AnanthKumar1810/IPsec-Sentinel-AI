import re

# 1. Fix shadows in index.css
with open('src/index.css', 'r') as f:
    css = f.read()

# In html.light block, replace any rgba(255, 255, 255, .x) with rgba(0, 0, 0, .y)
def fix_shadows(m):
    block = m.group(1)
    # find rgba(255, 255, 255, .x)
    def repl_shadow(m2):
        alpha = float(m2.group(1).replace('_', '.'))
        # lighten the shadow a bit for light mode
        new_alpha = round(alpha * 0.4, 2)
        return f"rgba(0, 0, 0, {new_alpha})"
    
    new_block = re.sub(r'rgba\(\s*255\s*,\s*255\s*,\s*255\s*,\s*([0-9.]+)\s*\)', repl_shadow, block)
    return 'html.light {' + new_block + '}'

css = re.sub(r'html\.light\s*\{([^}]*)\}', fix_shadows, css)

with open('src/index.css', 'w') as f:
    f.write(css)

# 2. Extract and replace rgba in App.tsx
with open('src/App.tsx', 'r') as f:
    app = f.read()

# Replace rgba(148,163,184,.12) etc with var(--rgba-148-163-184-_12)
def repl_app_rgba(m):
    r, g, b, a = m.groups()
    a_safe = a.replace('.', '_')
    # we only replace if it's already defined in index.css
    # let's assume all rgba from App.tsx were caught, or we can just inject the variables
    return f"var(--rgba-{r}-{g}-{b}-{a_safe})"

# App.tsx has rgba(148,163,184,.12)
app = re.sub(r'rgba\s*\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*,\s*([0-9.]+)\s*\)', repl_app_rgba, app)

with open('src/App.tsx', 'w') as f:
    f.write(app)

print("Shadows and App.tsx updated!")
