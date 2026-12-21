from pathlib import Path
import csv,json
def read(file):
 with open('proof/'+file+'.tsv') as f:
  return list(csv.reader(f,delimiter='\t'))[1:]
def maybe(s):return int(s) if s.isdigit() else s
data={'pages':[[maybe(s) for s in row[:9]] for row in read('pages')],'sections':[[int(r[3]),'§'+r[0]+'  '+r[1]] for r in read('sections')],'figures':[[r[0],int(r[1]),r[2],int(r[3])] for r in read('figures')],'eqs':[[r[0],int(r[2]),int(r[4])] for r in read('equations')]}
q=Path('tmp/pdfs');out=(q/'compare.tpl').read_text().replace('__DATA__',json.dumps(data,ensure_ascii=False,separators=(',',':')))
Path('compare.html').write_text(out)
(q/'viewer.js').write_text(out.split('<script>')[1].split('</script>')[0])
