import re
import colorsys

def clamp(v): return max(0, min(255, int(v * 255)))

def rgb_to_hex(r, g, b, alpha=""):
    return f"#{clamp(r):02x}{clamp(g):02x}{clamp(b):02x}{alpha}"

def hex_to_rgb_tuple(c):
    c = c.lstrip('#')
    if len(c) == 3: c = ''.join([x*2 for x in c])
    return int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16)

def generate_pro_light(hex_str):
    c = hex_str.lower().lstrip('#')
    if len(c) == 3: c = ''.join([x*2 for x in c])
    if len(c) not in [6, 8]: return hex_str
    
    r, g, b = int(c[0:2],16)/255.0, int(c[2:4],16)/255.0, int(c[4:6],16)/255.0
    alpha = c[6:8] if len(c) == 8 else ""
    
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    
    if hex_str.lower() in ['#4f7cff', '#36c5f0', '#8566ff', '#fdb022', '#f79009', '#f04438', '#32d583', '#22b8cf', '#24b6c8']:
        return hex_str
        
    if s < 0.35:
        if l < 0.08: return "#ffffff" + alpha # Pure white for app bg/sidebar to look fresh
        elif l < 0.12: return "#f8fafc" + alpha # Card bg slate-50
        elif l < 0.16: return "#f1f5f9" + alpha # Subtle hover slate-100
        elif l < 0.22: return "#e2e8f0" + alpha # Borders slate-200
        elif l < 0.35: return "#cbd5e1" + alpha # Strong borders slate-300
        elif l < 0.55: return "#64748b" + alpha # Muted text slate-500
        elif l < 0.8: return "#334155" + alpha # Normal text slate-700
        else: return "#0f172a" + alpha # Bright text slate-900
    else:
        if l < 0.15: new_l, new_s = 0.96, 0.7
        elif l < 0.25: new_l, new_s = 0.90, 0.6
        elif l > 0.8: new_l, new_s = 0.2, 0.6
        else: new_l, new_s = min(l, 0.45), min(s, 0.8)
        nr, ng, nb = colorsys.hls_to_rgb(h, new_l, new_s)
        return rgb_to_hex(nr, ng, nb, alpha)

with open('src/index.css', 'r') as f:
    css = f.read()

# 1. Update the .light block with PRO mapping for existing --c-hex variables
def replace_block(m):
    block = m.group(1)
    lines = block.split('\n')
    new_lines = []
    for line in lines:
        match = re.search(r'(--c-([0-9a-fA-F]{3,8}))\s*:\s*(#[0-9a-fA-F]{3,8})', line)
        if match:
            var_name = match.group(1)
            original_hex = '#' + match.group(2)
            # Find the original hex from :root to compute correctly
            # We don't have it easily here, so let's just rely on the name
            orig_hex = '#' + match.group(2)
            light_hex = generate_pro_light(orig_hex)
            new_lines.append(f"  {var_name}: {light_hex};")
        else:
            new_lines.append(line)
    return 'html.light {\n' + '\n'.join(new_lines) + '\n}'

css = re.sub(r'html\.light\s*\{([^}]*)\}', replace_block, css)

# 2. Extract and replace rgba(...) instances
rgba_matches = set(re.findall(r'rgba\s*\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*,\s*([0-9.]+)\s*\)', css))
rgba_vars_root = []
rgba_vars_light = []

for r, g, b, a in rgba_matches:
    hex_equiv = rgb_to_hex(int(r)/255.0, int(g)/255.0, int(b)/255.0)
    light_hex = generate_pro_light(hex_equiv)
    lr, lg, lb = hex_to_rgb_tuple(light_hex)
    
    # We replace decimal point in a for variable name to make it safe
    a_safe = a.replace('.', '_')
    var_name = f"--rgba-{r}-{g}-{b}-{a_safe}"
    
    rgba_vars_root.append(f"  {var_name}: rgba({r}, {g}, {b}, {a});")
    rgba_vars_light.append(f"  {var_name}: rgba({lr}, {lg}, {lb}, {a});")
    
    # Replace in CSS body (avoid replacing inside root/html.light)
    # We will do a global replace for the EXACT rgba string
    # E.g. rgba(17,24,36,.55) -> var(--rgba-17-24-36-_55)
    
    # Simple replace
    # Need to match varying spaces
    pattern = rf'rgba\s*\(\s*{r}\s*,\s*{g}\s*,\s*{b}\s*,\s*{a}\s*\)'
    # We need to make sure we don't replace inside root blocks
    # Actually, appending at the end is fine if we replace all.
    css = re.sub(pattern, f"var({var_name})", css)

# Append the new rgba variables to :root and html.light
def add_to_root(m):
    return ':root {\n' + '\n'.join(rgba_vars_root) + '\n' + m.group(1) + '\n}'
css = re.sub(r':root\s*\{([^}]*)\}', add_to_root, css, count=1)

def add_to_light(m):
    return 'html.light {\n' + '\n'.join(rgba_vars_light) + '\n' + m.group(1) + '\n}'
css = re.sub(r'html\.light\s*\{([^}]*)\}', add_to_light, css, count=1)

with open('src/index.css', 'w') as f:
    f.write(css)

print("Finished applying Pro light theme adjustments!")
