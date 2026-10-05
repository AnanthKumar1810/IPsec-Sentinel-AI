import re

def update_css():
    with open('src/index.css', 'r') as f:
        css = f.read()

    # Define the new premium shadow variables in :root
    def add_root_vars(m):
        return ':root {\n  --app-shadow-soft: rgba(0, 0, 0, 0.3);\n  --app-shadow-hover: rgba(0, 0, 0, 0.45);\n' + m.group(1) + '\n}'
    
    # Define light mode shadow variables in html.light
    def add_light_vars(m):
        return 'html.light {\n  --app-shadow-soft: rgba(0, 0, 0, 0.04);\n  --app-shadow-hover: rgba(0, 0, 0, 0.08);\n' + m.group(1) + '\n}'

    if '--app-shadow-soft' not in css:
        css = re.sub(r':root\s*\{([^}]*)\}', add_root_vars, css, count=1)
        css = re.sub(r'html\.light\s*\{([^}]*)\}', add_light_vars, css, count=1)

    # Redesign the .card class to look incredibly premium
    card_pattern = r'\.card\s*\{[^}]*\}'
    new_card_css = (
        ".card { position: relative; overflow: hidden; "
        "background: var(--app-surface); "
        "border: 1px solid var(--app-line); border-radius: 12px; "
        "box-shadow: 0 6px 24px var(--app-shadow-soft); "
        "transition: all 0.25s cubic-bezier(0.16, 1, 0.3, 1); }\n"
        ".card:hover { box-shadow: 0 12px 32px var(--app-shadow-hover); transform: translateY(-2px); }\n"
        ".card.kpi { background: var(--app-elevated); }\n"
        ".card-head { padding: 18px 20px 0; border-bottom: 1px solid transparent; }\n"
        ".card-title { font-size: 14px; font-weight: 600; letter-spacing: -0.01em; }\n"
    )
    
    css = re.sub(card_pattern, new_card_css, css)
    
    # Make buttons and inputs slightly rounder for premium feel
    css = re.sub(r'border-radius:\s*6px;', 'border-radius: 8px;', css)

    with open('src/index.css', 'w') as f:
        f.write(css)

def update_tsx():
    with open('src/App.tsx', 'r') as f:
        app = f.read()

    # Align exactly with the PS requirements
    app = app.replace("'AES-256-CBC'", "'AES-CBC + HMAC'")
    app = app.replace("'AES-128-CBC'", "'AES-128'")
    
    app = app.replace("'Messaging'", "'WhatsApp'")
    app = app.replace("Messaging", "WhatsApp")
    
    app = app.replace("Predict Type of traffic inside ESP-IPsec", "AI Traffic Inference (ESP-IPsec)")

    with open('src/App.tsx', 'w') as f:
        f.write(app)

update_css()
update_tsx()
print("Premium Makeover Applied!")
