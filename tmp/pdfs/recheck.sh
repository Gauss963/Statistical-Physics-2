set -e
Q=tmp/pdfs
P=/opt/homebrew/Caskroom/miniconda/base/envs/General/bin/python
D=$($P $Q/bundle.py)
echo "$D" >$Q/archive-location
(cd "$D" && tectonic --keep-logs main.tex && $P tools/verify.py)
$P - "$D" <<'PY'
import sys,fitz
from pathlib import Path
d=fitz.open('main.pdf')
b=fitz.open(Path(sys.argv[1])/'main.pdf')
assert len(d)==len(b)
assert b.get_toc()==d.get_toc()
assert b.resolve_names()==d.resolve_names()
for n,p in enumerate(d):
 assert p.get_text()==b[n].get_text(),n
 assert p.get_pixmap().samples==b[n].get_pixmap().samples,n
print('Matched every page in rebuilt book and delivered PDF')
PY
