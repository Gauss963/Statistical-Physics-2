from pathlib import Path
import csv
q=Path('tmp/pdfs')
rows=list(csv.DictReader(open('proof/chapters.tsv'),delimiter='\t'))
notes=[s.split('\t') for s in (q/'notes').read_text().splitlines() if s.strip()]
with open('PROOFREADING.md','w') as f:
 def line(s=''):print(s,file=f)
 line((q/'preface-notes').read_text().rstrip())
 roman='I II III IV V VI VII VIII IX'.split()
 for n,r in zip(roman,rows):
  line(('| ['+n+'](compare.html#{first_scan}) | {first_section}–{last_section} | {first_scan}–{last_scan} | {first_pdf}–{last_pdf} | {tags} | {figures} |').format(**r))
 line('\n## 各章核對重點與原印疑點')
 for n in ['卷首','插圖']+roman+['索引']:
  line('\n### '+n+'\n')
  for k,p,t in notes:
   if k==n:
    import re
    t=re.sub('獨立版.*$','',t).replace('**','')
    v=1 if n=='卷首' else 52 if n=='插圖' else int(p.split('–')[0])+10
    line('- [**'+p+'**](compare.html#'+str(v)+')　'+t.replace('個式號','個含節號的式號').replace('含題解局部編號','，另有 12 個題解局部編號').strip())
