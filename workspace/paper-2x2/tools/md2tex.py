"""Convert paper.md (the Doc's markdown) to a standalone LaTeX article. Inline plain-text notation
(P11, pi_A, Z_A, ...) is mapped to math. Usage: python3 -I md2tex.py paper.md paper.tex"""
import re, sys

src = open(sys.argv[1], encoding='utf-8').read()

INLINE = [  # order matters
    (r'±s\^a u\^b \(1 - s\)\(1 - u\)', r'$\\pm s^a u^b (1-s)(1-u)$'),
    (r'rises by e\.', r'rises by $\\varepsilon$.'),
    (r'Cov\(Z_A, Z_B\) = P11 - pi_A pi_B', r'$\\operatorname{Cov}(Z_A,Z_B)=P_{11}-\\pi_A\\pi_B$'),
    (r'Cov\(Z_A, Z_B\) = 0', r'$\\operatorname{Cov}(Z_A,Z_B)=0$'),
    (r'Cov\(Z_A, Z_B\)', r'$\\operatorname{Cov}(Z_A,Z_B)$'),
    (r'P11 − s pi_B = 0', r'$P_{11}-s\\,\\pi_B=0$'),
    (r'pi_A = s', r'$\\pi_A=s$'),
    (r'P11-hat minus pi_A-hat times pi_B-hat', r'$\\hat P_{11}-\\hat\\pi_A\\hat\\pi_B$'),
    (r'H_\{z_A z_B\}\(s, u\) = E\[s\^\{Y_A\} u\^\{Y_B\}; Z_A = z_A, Z_B = z_B\]',
     r'$H_{z_Az_B}(s,u)=E[s^{Y_A}u^{Y_B};\\,Z_A=z_A,Z_B=z_B]$'),
    (r'\(1 - s\)\(1 - u\) H_11 = G_CC - G_TC - G_CT \+ G_TT', r'$(1-s)(1-u)H_{11}=G_{CC}-G_{TC}-G_{CT}+G_{TT}$'),
    (r'G_CC - G_TC = \(1 - s\)\(H_10 \+ H_11\)', r'$G_{CC}-G_{TC}=(1-s)(H_{10}+H_{11})$'),
    (r'G_CC - G_CT = \(1 - u\)\(H_01 \+ H_11\)', r'$G_{CC}-G_{CT}=(1-u)(H_{01}+H_{11})$'),
    (r'H_00 \+ H_10 \+ H_01 \+ H_11, H_10 \+ H_11 and H_01 \+ H_11',
     r'$H_{00}+H_{10}+H_{01}+H_{11}$, $H_{10}+H_{11}$ and $H_{01}+H_{11}$'),
    (r'P11 = \(E\[R\^2 \| AB\] - E\[R\^2 \| A\] - E\[R\^2 \| B\] \+ E\[R\^2 \| C\]\) / 2',
     r'$P_{11}=\\tfrac12\\big(E[R^2\\mid AB]-E[R^2\\mid A]-E[R^2\\mid B]+E[R^2\\mid C]\\big)$'),
    (r'\[\[1, 1\], \[1, s\]\]', r'$\\begin{psmallmatrix}1&1\\\\1&s\\end{psmallmatrix}$'),
    (r'\[\[1, 1\], \[1, u\]\]', r'$\\begin{psmallmatrix}1&1\\\\1&u\\end{psmallmatrix}$'),
    (r'F_c\(a, b\) = P\(R_A ≤ a, R_B ≤ b \| cell c\)', r'$F_c(a,b)=P(R_A\\le a,R_B\\le b\\mid c)$'),
    (r'P\(Y ≤ a\) - P\(Y \+ Z ≤ a\) = P\(Y ≤ a < Y \+ Z\) = P\(Y = a, Z = 1\)',
     r'$P(Y\\le a)-P(Y+Z\\le a)=P(Y\\le a<Y+Z)=P(Y=a,Z=1)$'),
    (r'P\(Y_A = a, Z_A = 1, Y_B ≤ b < Y_B \+ Z_B\) = P\(Y_A = a, Z_A = 1, Y_B = b, Z_B = 1\)',
     r'$P(Y_A=a,Z_A=1,Y_B\\le b<Y_B+Z_B)=P(Y_A=a,Z_A=1,Y_B=b,Z_B=1)$'),
    (r'P\(Y_A = a, Z_A = 1, Y_B = b\)', r'$P(Y_A=a,Z_A=1,Y_B=b)$'),
    (r'P\(Y_A = a, Z_A = 1, Z_B = 1\)', r'$P(Y_A=a,Z_A=1,Z_B=1)$'),
    (r'n\(a, b\) = P\(Y_A = a, Y_B = b\), r\(a, b\) = P\(Y_A = a, Z_A = 1, Y_B = b\) and c\(a, b\) = P\(Y_A = a, Y_B = b, Z_B = 1\)',
     r'$n(a,b)=P(Y_A=a,Y_B=b)$, $r(a,b)=P(Y_A=a,Z_A=1,Y_B=b)$ and $c(a,b)=P(Y_A=a,Y_B=b,Z_B=1)$'),
    (r'P11 = P\(Z_A = 1, Z_B = 1\)', r'$P_{11}=P(Z_A=1,Z_B=1)$'),
    (r'P11 \+ E\[Y_A\(1\) Y_B\(1\) - Y_A\(0\) Y_B\(1\) - Y_A\(1\) Y_B\(0\) \+ Y_A\(0\) Y_B\(0\)\]',
     r'$P_{11}+E[Y_A(1)Y_B(1)-Y_A(0)Y_B(1)-Y_A(1)Y_B(0)+Y_A(0)Y_B(0)]$'),
    (r'E\[dY_A dY_B\]', r'$E[\\Delta Y_A\\Delta Y_B]$'),
    (r'dY_A dY_B', r'$\\Delta Y_A\\Delta Y_B$'),
    (r'dY_A = Y_A\(1\) - Y_A\(0\) and dY_B = Y_B\(1\) - Y_B\(0\)', r'$\\Delta Y_A=Y_A(1)-Y_A(0)$ and $\\Delta Y_B=Y_B(1)-Y_B(0)$'),
    (r'dY_A = 0', r'$\\Delta Y_A=0$'),
    (r'R_A = Y_A\(t_B\) \+ t_A Z_A and R_B = Y_B\(t_A\) \+ t_B Z_B', r'$R_A=Y_A(t_B)+t_AZ_A$ and $R_B=Y_B(t_A)+t_BZ_B$'),
    (r'Y_A\(t_B\) and Y_B\(t_A\)', r'$Y_A(t_B)$ and $Y_B(t_A)$'),
    (r'Z_A Y_B\(1\) and Y_A\(1\) Z_B', r'$Z_AY_B(1)$ and $Y_A(1)Z_B$'),
    (r'\(Y_A \+ t_A Z_A, Y_B \+ t_B Z_B\)', r'$(Y_A+t_AZ_A,\\,Y_B+t_BZ_B)$'),
    (r'E\[Z_A Z_B\] = P11', r'$E[Z_AZ_B]=P_{11}$'),
    (r'\(R_A - k\)\(R_B - m\) in place of R_A R_B', r'$(R_A-k)(R_B-m)$ in place of $R_AR_B$'),
    (r'4 \(J_A \+ 1\)\(J_B \+ 1\)', r'$4(J_A+1)(J_B+1)$'),
    (r'J_A J_B', r'$J_AJ_B$'),
    (r'1/\(J_A J_B\)', r'$1/(J_AJ_B)$'),
    (r'R_A R_B', r'$R_AR_B$'),
    (r'\(R_A R_B, R_A, R_B\)', r'$(R_AR_B,R_A,R_B)$'),
    (r'\(Y_A, Z_A, Y_B, Z_B\)', r'$(Y_A,Z_A,Y_B,Z_B)$'),
    (r'\(Y_A, Z_A\)', r'$(Y_A,Z_A)$'), (r'\(Y_B, Z_B\)', r'$(Y_B,Z_B)$'), (r'\(Z_A, Z_B\)', r'$(Z_A,Z_B)$'),
    (r'\(t_A, t_B\)', r'$(t_A,t_B)$'), (r'\(z_A, z_B\)', r'$(z_A,z_B)$'),
    (r'Z_A, Z_B in \{0, 1\}', r'$Z_A,Z_B\\in\\{0,1\\}$'), (r't_A, t_B in \{0, 1\}', r'$t_A,t_B\\in\\{0,1\\}$'),
    (r'a = 0, \.\.\., J_A and b = 0, \.\.\., J_B', r'$a=0,\\dots,J_A$ and $b=0,\\dots,J_B$'),
    (r'a < J_A, b < J_B', r'$a<J_A$, $b<J_B$'),
    (r'J_A = J_B = 3', r'$J_A=J_B=3$'), (r'J_A = 4 and J_B = 3', r'$J_A=4$ and $J_B=3$'),
    (r'p ≥ 0', r'$p\\ge0$'), (r's = u', r'$s=u$'), (r'\(1 - s\)\(1 - u\)', r'$(1-s)(1-u)$'),
    (r'\(a, b\)', r'$(a,b)$'), (r'P11', r'$P_{11}$'),
    (r'\bpi_A\b', r'$\\pi_A$'), (r'\bpi_B\b', r'$\\pi_B$'),
    (r'\brho = ', r'$\\rho=$ '), (r'\brho\b', r'$\\rho$'), (r'\bbeta\b', r'$\\beta$'),
    (r'\b([YZRtJzF])_(A|B|c)\b', r'$\1_\2$'),
    (r'\bG_(CC|TC|CT|TT)\b', r'$G_{\1}$'), (r'\bH_(11|10|01|00)\b', r'$H_{\1}$'),
    (r'\bs_c\b', r'$s_c$'), (r'\bn_c\b', r'$n_c$'),
    (r'(?<![\w$])e(?= (?:to|from|raises))', r'$\\varepsilon$'), (r'raises \$P_\{11\}\$ by e', r'raises $P_{11}$ by $\\varepsilon$'),
    (r'≤', r'$\\le$'), (r'≥', r'$\\ge$'), (r' − ', r' $-$ '), (r'−(?=\d)', r'$-$'), (r'(?<=\()−', r'$-$'),
    (r'(?<=\s)−(?=\s|\)|,)', r'$-$'),
    (r'\b2x2\b', r'$2\\times2$'), (r'(\d)e-(\d+)', r'$\1\\times10^{-\2}$'),
]


def esc(t):
    t = t.replace('\\', '\\textbackslash{}')
    for a, b in (('&', '\\&'), ('%', '\\%'), ('#', '\\#'), ('_', '\\_')):
        t = t.replace(a, b)
    return t


def inline(t):
    # protect code spans and links first
    keep = []
    def stash(s):
        keep.append(s); return f'\x00{len(keep) - 1}\x00'
    t = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', lambda m: stash('\\href{%s}{%s}' % (m.group(2), esc(m.group(1)))), t)
    t = re.sub(r'doi:(10\.\S+?)(?=[;,.\s]|$)', lambda m: stash('\\url{https://doi.org/%s}' % m.group(1)), t)
    for pat, rep in INLINE:
        t = re.sub(pat, lambda m, rep=rep: stash(m.expand(rep)), t)
    t = esc(t)
    t = re.sub(r'\*\*(.+?)\*\*', r'\\textbf{\1}', t)
    t = re.sub(r'(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])', r'\\emph{\1}', t)
    t = t.replace('∎', '$\\square$').replace('...', '\\dots{}')
    t = re.sub(r'(?<=\w)\.py\b', '.py', t)
    while '\x00' in t:
        t = re.sub(r'\x00(\d+)\x00', lambda m: keep[int(m.group(1))], t)
    return t


def table(rows):
    cells = [[c.strip() for c in r.strip().strip('|').split('|')] for r in rows]
    head, body = cells[0], cells[2:]
    k = len(head)
    spec = '@{}' + 'p{%.2f\\linewidth}' % (0.98 / k - 0.02) * k + '@{}'
    out = ['\\begin{center}\\footnotesize', '\\begin{tabular}{%s}' % spec, '\\toprule',
           ' & '.join('\\textbf{%s}' % inline(c) for c in head) + ' \\\\', '\\midrule']
    out += [' & '.join(inline(c) for c in r) + ' \\\\' for r in body]
    out += ['\\bottomrule', '\\end{tabular}', '\\end{center}']
    return out


lines = src.split('\n'); out = []; i = 0; title = ''; in_refs = False
while i < len(lines):
    L = lines[i]
    if L.startswith('# '):
        title = L[2:].strip(); i += 1; continue
    if L.startswith('```latex'):
        j = i + 1; body = []
        while not lines[j].startswith('```'):
            body.append(lines[j]); j += 1
        out += ['\\[', '\n'.join(body), '\\]']; i = j + 1; continue
    if L.startswith('## '):
        h = L[3:].strip()
        if h == 'Abstract':
            out.append('\\begin{abstract}'); j = i + 1; para = []
            while not lines[j].startswith('## '):
                para.append(lines[j]); j += 1
            out += [inline(' '.join(p for p in para if p.strip())), '\\end{abstract}']; i = j; continue
        h = re.sub(r'^\d+\.\s*', '', h)
        in_refs = h == 'References'
        if in_refs:
            out.append('\\section*{References}\\begin{list}{}{\\leftmargin=1.5em\\itemindent=-1.5em\\itemsep=2pt}\\small')
        elif h.startswith('Replication'):
            out.append('\\section*{%s}' % inline(h))
        else:
            out.append('\\section{%s}' % inline(h))
        i += 1; continue
    if L.startswith('### '):
        out.append('\\subsection{%s}' % inline(re.sub(r'^\d+\.\d+\s*', '', L[4:].strip()))); i += 1; continue
    if L.startswith('|'):
        j = i; rows = []
        while j < len(lines) and lines[j].startswith('|'):
            rows.append(lines[j]); j += 1
        out += table(rows); i = j; continue
    if re.match(r'^(- |\d+\. )', L):
        if in_refs:
            j = i
            while j < len(lines) and lines[j].startswith('- '):
                out.append('\\item ' + inline(lines[j][2:])); j += 1
            out.append('\\end{list}'); i = j; continue
        kind = 'enumerate' if re.match(r'^\d+\. ', L) else 'itemize'
        out.append('\\begin{%s}' % kind); j = i
        while j < len(lines) and re.match(r'^(- |\d+\. )', lines[j]):
            out.append('\\item ' + inline(re.sub(r'^(- |\d+\. )', '', lines[j]))); j += 1
        out.append('\\end{%s}' % kind); i = j; continue
    out.append(inline(L) if L.strip() else ''); i += 1

pre = r"""\documentclass[11pt]{article}
\usepackage[utf8]{inputenc}
\usepackage[T1]{fontenc}
\usepackage{lmodern}
\usepackage[margin=1in]{geometry}
\usepackage{amsmath,amssymb,amsthm,mathtools}
\usepackage{booktabs}
\usepackage{microtype}
\usepackage[hidelinks]{hyperref}
\usepackage{url}
\usepackage{newunicodechar}
\newunicodechar{−}{\ensuremath{-}}
\newunicodechar{±}{\ensuremath{\pm}}
\newunicodechar{≤}{\ensuremath{\le}}
\newunicodechar{≥}{\ensuremath{\ge}}
\newunicodechar{×}{\ensuremath{\times}}
\title{%s}
\author{Marcus [surname and affiliation to be added]}
\date{December 2026}
\begin{document}
\maketitle
""" % title
open(sys.argv[2], 'w', encoding='utf-8').write(pre + '\n'.join(out) + '\n\\end{document}\n')
