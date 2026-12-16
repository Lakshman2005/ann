with open('crop_yield_paper.tex', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i in range(950, 1000):
    print(f'{i+1}: {lines[i].rstrip()}')
