"""Optional reader's PDF. The linked Markdown files are the source."""
from pathlib import Path
import subprocess

parts='result cycle expansion estimate cubic rays channel five fold cancel constant exclusions reduction decay forward relative decisions'.split()
doc=[]
for key in parts:
    if key not in ('result','expansion'):doc.append(r'\clearpage')
    if key=='cubic':doc.append(r'\enlargethispage{14pt}')
    if key in ('five','fold','reduction'):doc.append(r'\small')
    if key=='cancel':doc.append(r'\normalsize')
    if key=='decay':doc.append(r'\normalsize')
    p=Path(key+'.md').read_text()
    for name in parts:p=p.replace(']('+name+'.md)','](#'+name+')')
    title,rest=p.split('\n',1)
    doc.append(title+' {#'+key+'}\n'+rest)
subprocess.run(['pandoc','-f','markdown','-o','proof.pdf','-H','layout.tex',
 '-V','geometry:margin=23mm','-V','papersize:a4','-V','fontsize=11pt',
 '-V','colorlinks=true','-V','fontfamily:newtxtext'],input='\n\n'.join(doc),text=True,check=True)
