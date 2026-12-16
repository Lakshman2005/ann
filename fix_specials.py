import re

with open('crop_yield_paper.tex', 'r', encoding='utf-8') as f:
    content = f.read()

# Fix 1: Escape underscores inside \texttt{} blocks
def escape_underscores_in_texttt(match):
    inner = match.group(1)
    # Escape any unescaped underscores
    inner = re.sub(r'(?<!\\)_', r'\\_', inner)
    return r'\texttt{' + inner + '}'

content = re.sub(r'\\texttt\{([^}]+)\}', escape_underscores_in_texttt, content)

# Fix 2: Fix unescaped & in bibliography entries (inside \textit{} or plain text in bibitems)
# The specific case is: \textit{AI & Society} -> \textit{AI \& Society}
content = content.replace(r'\textit{AI & Society}', r'\textit{AI \& Society}')
# Also fix any other  & in textit that aren't already escaped
content = re.sub(r'\\textit\{([^}]*[^\\])&([^}]*)\}', lambda m: r'\textit{' + m.group(1) + r'\&' + m.group(2) + '}', content)

with open('crop_yield_paper.tex', 'w', encoding='utf-8') as f:
    f.write(content)

print('Fixed underscores in texttt and & in textit.')
