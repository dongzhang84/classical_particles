"""Legend drawn at the top of the dependency-graph figures (graphviz HTML label):
one coloured dot per evidence status, in two aligned rows of three."""
STATUS = [('#9673a6', 'starting definition'), ('#a61c00', 'assumption'), ('#666666', 'literature input'),
          ('#bf9000', 'argument in the paper'), ('#1155cc', 'independent recomputation'), ('#38761d', 'Lean theorem')]
def legend(fs, per_row=3):
    cells = [f'<TD><FONT COLOR="{c}" POINT-SIZE="{fs*1.6:.0f}">&#9679;</FONT></TD><TD ALIGN="LEFT">{t}</TD><TD WIDTH="{fs*1.5:.0f}"></TD>'
             for c, t in STATUS]
    rows = ['<TR>' + ''.join(cells[i:i + per_row]) + '</TR>' for i in range(0, len(cells), per_row)]
    tab = '<TABLE BORDER="0" CELLBORDER="0" CELLSPACING="1" CELLPADDING="1">' + ''.join(rows) + '</TABLE>'
    return f'"legend" [shape=plaintext, style="", fontname="Helvetica", fontsize={fs}, label=<{tab}>];\n{{rank=source; "legend";}}'
