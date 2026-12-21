from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
import tempfile
a='statistical-physics-2-latex.zip'
files=sorted(p for pat in ['compare.html','*.tex','figures/*.tex','tools/*.py','*.md','proof/*.tsv'] for p in Path('.').glob(pat) if p.name!='appendix.tex')
dest=Path(tempfile.mkdtemp(prefix='extracted-',dir='tmp/pdfs'))
with ZipFile(a,'w',ZIP_DEFLATED,compresslevel=9) as z:
 for p in files:z.write(p)
with ZipFile(a) as z:
 assert z.testzip()==None
 z.extractall(dest)
for p in files:assert p.read_bytes()==(dest/p).read_bytes()
print(dest)
