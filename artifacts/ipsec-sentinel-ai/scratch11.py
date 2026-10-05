import re

with open('scratch6.py', 'r') as f:
    scratch6 = f.read()

# Extract Overview from scratch6.py
overview_match = re.search(r'  function Overview\(\) \{.*?  \}\'\'\'', scratch6, re.DOTALL)
if overview_match:
    overview_code = overview_match.group(0).replace("'''", "")
else:
    print("Could not find Overview in scratch6.py")
    exit(1)

with open('src/App.tsx', 'r') as f:
    app = f.read()

# Insert Overview right before `function Sessions()` or `function Traffic()` or right after `function donut(...) { ... }`
# The safest way is to find the closing brace of donut.
# Since donut is on a single line now:
# `function donut(data:any[],centerText?:string) { ... }`
donut_idx = app.find('function donut')
if donut_idx != -1:
    end_of_donut = app.find('\n', donut_idx)
    app = app[:end_of_donut] + '\n\n' + overview_code + app[end_of_donut:]
    
    with open('src/App.tsx', 'w') as f:
        f.write(app)
    print("Overview successfully restored.")
else:
    print("Could not find donut in App.tsx")
