import re

with open('src/App.tsx', 'r') as f:
    content = f.read()

# Replace any color string like "#111824" with "var(--c-111824)"
# Only if it's inside quotes or backticks, and it's a 3 or 6 digit hex
def repl(m):
    quote = m.group(1)
    hex_val = m.group(2).lower()
    return f"{quote}var(--c-{hex_val}){quote}"

new_content = re.sub(r'''(["'`])#([0-9a-fA-F]{3,6})\1''', repl, content)

with open('src/App.tsx', 'w') as f:
    f.write(new_content)
