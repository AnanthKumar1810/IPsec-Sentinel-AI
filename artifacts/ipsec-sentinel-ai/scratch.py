import re
import colorsys

def convert_to_light(hex_str):
    hex_color = hex_str.lower().lstrip('#')
    if len(hex_color) == 3:
        hex_color = ''.join([c*2 for c in hex_color])
    if len(hex_color) not in [6, 8]:
        return hex_str
        
    r = int(hex_color[0:2], 16) / 255.0
    g = int(hex_color[2:4], 16) / 255.0
    b = int(hex_color[4:6], 16) / 255.0
    alpha = hex_color[6:8] if len(hex_color) == 8 else ""
    
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    
    # Strategy:
    # Neutrals (low saturation or very dark/very bright)
    if s < 0.25 or l < 0.15 or l > 0.85:
        # Invert lightness, but keep it within nice bounds
        # For completely dark #000, new_l is 1.0 (#fff). Let's soften it slightly.
        new_l = 1.0 - l
        # Adjust curve so dark backgrounds become light but not pure white unless necessary
        # and light text becomes dark.
        if new_l > 0.95: new_l = 0.98
        if new_l < 0.05: new_l = 0.08
    else:
        # Accent colors (high saturation)
        # We usually want them slightly darker in light mode to have good contrast on white bg
        new_l = l
        if new_l > 0.6:
            new_l = 0.5 # Darken bright accents
        
    new_s = s
    if new_l > 0.8 and new_s > 0:
        new_s *= 0.5 # Desaturate very light backgrounds
        
    r, g, b = colorsys.hls_to_rgb(h, new_l, new_s)
    
    # special cases for specific hexes to ensure they look good
    if hex_str.lower() in ['#4f7cff', '#36c5f0', '#8566ff', '#fdb022', '#f79009', '#f04438', '#32d583']:
        return hex_str # keep brand colors exactly the same
        
    # clamp
    def clamp(v): return max(0, min(255, int(v * 255)))
    return f"#{clamp(r):02x}{clamp(g):02x}{clamp(b):02x}{alpha}"

def process_css():
    with open('src/index.css', 'r') as f:
        css = f.read()
        
    # We want to replace hex colors outside of the :root block where we define them
    # But wait, it's easier to just find all hex colors and replace them globally,
    # except those already in a var or :root.
    
    # Find all hex colors that are not part of variable names (like --c-06080d)
    # We will use a regex to find all hex colors.
    colors = set(re.findall(r'#[0-9a-fA-F]{3,8}\b', css))
    
    # Generate the root variables (dark mode, which is default)
    root_vars = []
    light_vars = []
    
    for c in sorted(list(colors)):
        var_name = f"--c-{c.lstrip('#').lower()}"
        root_vars.append(f"  {var_name}: {c.lower()};")
        light_vars.append(f"  {var_name}: {convert_to_light(c)};")
        
    # Replace in CSS
    # To avoid replacing within the :root block we are about to add, we first do a global replace
    # We need to sort colors by length descending so we replace #ffffff before #fff
    sorted_colors = sorted(list(colors), key=lambda x: len(x), reverse=True)
    new_css = css
    for c in sorted_colors:
        var_name = f"var(--c-{c.lstrip('#').lower()})"
        # replace case insensitive, using word boundary isn't enough because of #, so we use regex
        # We must make sure we don't double replace (e.g., replacing #fff inside #ffffff)
        new_css = re.sub(rf'{c}\b', var_name, new_css, flags=re.IGNORECASE)
        
    # Append the definitions
    new_css += "\n\n/* Generated Theme Variables */\n:root {\n"
    new_css += "\n".join(root_vars)
    new_css += "\n}\n\nhtml.light {\n"
    new_css += "\n".join(light_vars)
    new_css += "\n}\n"
    
    with open('src/index.css', 'w') as f:
        f.write(new_css)
        
    print("Done generating CSS variables for theme!")

if __name__ == '__main__':
    process_css()
