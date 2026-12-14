"""Legend row drawn at the top of the dependency-graph figures (graphviz HTML label)."""
STATUS = [('#9673a6', 'starting definition'), ('#a61c00', 'assumption'), ('#666666', 'literature input'),
          ('#bf9000', 'argument in the paper'), ('#1155cc', 'independent recomputation'), ('#38761d', 'Lean theorem')]
FILL = {'#9673a6': '#e1d5e7', '#a61c00': '#f4cccc', '#666666': '#e6e6e6', '#bf9000': '#fff2cc', '#1155cc': '#cfe2f3', '#38761d': '#d9ead3'}
def legend(fs, main=True, dashed=False, per_row=4):
    cells = []
    for c, t in STATUS:
        cells.append(f'<TD><FONT COLOR="{c}" POINT-SIZE="{fs*2.3:.0f}">&#9679;</FONT></TD><TD ALIGN="LEFT">{t}</TD><TD WIDTH="10"></TD>')
    if main:
        cells.append(f'<TD COLSPAN="2" BORDER="2" COLOR="#555555" STYLE="rounded">heavy border: main result</TD><TD WIDTH="10"></TD>')
    if dashed:
        cells.append(f'<TD COLSPAN="2" BORDER="1" COLOR="#999999" STYLE="dashed"><FONT COLOR="#666666">dashed: node of part 1</FONT></TD><TD WIDTH="10"></TD>')
    rows = ['<TR>' + ''.join(cells[i:i + per_row]) + '</TR>' for i in range(0, len(cells), per_row)]
    tab = '<TABLE BORDER="0" CELLBORDER="0" CELLSPACING="1" CELLPADDING="1">' + ''.join(rows) + '</TABLE>'
    return f'"legend" [shape=plaintext, style="", fontname="Helvetica", fontsize={fs}, label=<{tab}>];\n{{rank=source; "legend";}}'
