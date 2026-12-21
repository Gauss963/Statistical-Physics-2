from pathlib import Path
q=Path('tmp/pdfs')
p=q/'compare.tpl'
s=p.read_text()
for a,b in [('Part 1','Part 2'),('Physics-1.pdf','Physics-2.pdf'),('563','397'),('419','316'),('149.12','90.4'),('原稿此頁留白，重排時已合併。','原稿此頁留白，重排時已合併。'),('原稿留白','原稿留白，對應正文結尾')]:s=s.replace(a,b)
s=s[:s.index('const chapters=')]+"""const chapters=[[1,'出版資料與封面'],[2,'系列書目'],[3,'書名與版權'],[5,'目錄'],[8,'符號表'],[9,'序言'],...data.sections,[394,'索引前留白'],[395,'索引']];
"""+s[s.index('for(const [v,label]'):]
s=s.replace("el('error').textContent=a.length?'習題式號重複，請先選章節，再點該頁式號。':'查無此式，請輸入完整編號。'","""{
 const err=el('error');err.textContent=a.length?'請選習題所在的掃描頁　':'查無此式，請輸入完整編號。';
 for(const [,v,j] of a){const btn=document.createElement('button');btn.textContent=v;btn.onclick=()=>jump(v,j);err.append(btn)}
}""")
s=s.replace('if(n===1){',"""if(n===394)hit('索引',314);
 if(n===1){""")
s=s.replace('jump(+e.target.value)','jump(+e.target.value)').replace("el('next').onclick", "el('next').onclick")
p.write_text(s)
p=q/'preview.swift'
p.write_text(p.read_text().replace('149.12','90.4').replace('552/409','355/283').replace('563','397').replace('jump(14)','jump(394)'))
