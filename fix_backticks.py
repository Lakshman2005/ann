import re

with open('crop_yield_paper.tex', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace backtick-wrapped code `...` with \texttt{...}
content_new = re.sub(r'`([^`\n]+)`', r'\\texttt{\1}', content)

with open('crop_yield_paper.tex', 'w', encoding='utf-8') as f:
    f.write(content_new)

print('Done. Backticks replaced with texttt.')
