from pathlib import Path
import re
R=Path('../v5-Statistical-Physics-1')
Q=Path('tmp/pdfs')
T=R/Q
main=(R/'main.tex').read_text().replace('Vol. 5','Vol. 9').replace('PART 1 (Third edition)','PART 2 (Theory of the Condensed State)').replace('PART 1','PART 2').replace('Part 1, Volume 5','Part 2, Volume 9').replace('L. D. Landau and E. M. Lifshitz','E. M. Lifshitz and L. P. Pitaevskii').replace(r'L.\,D.~LANDAU \and E.\,M.~LIFSHITZ',r'E.\,M.~LIFSHITZ \and L.\,P.~PITAEVSKI\v{I}').replace('\\input{parttwo}\n','')
main=re.sub(r'^\\input\{chapter1\d\}\n','',main,flags=re.M)
main=re.sub(r'^\\runningtitle.*\n','',main,flags=re.M)
titles=['','The Normal Fermi Liquid',r"Green's Functions in a Fermi System at \texorpdfstring{$T=0$}{T = 0}",'Superfluidity',"Green's Functions at Non-zero Temperatures",'Superconductivity','Electrons in the Crystal Lattice','Magnetism','Electromagnetic Fluctuations','Hydrodynamic Fluctuations']
starts=[0,11,38,95,151,163,233,294,324,370,395]
nums=[1,8,12,13,19,21,28,33,38,41,42,43,46,53,56,60,63,68,71,76,78,85,88,94,98,102,106,109,111,117,118,124,127,131,135,141,146,149,153,159,164,169,171,173,178,184,190,193,201,204,208,214,216,219,223,232,236,240,243,247,251,255,259,266,270,274,277,279,284,289,294,300,305,310,314,319,321,326,327,331,338,342,347,350,353,360,364,369,373,378,380]
secs=re.findall(r'\\ptitem\{(\d+)\}\{(.*)\}',(R/'parttwo.tex').read_text())
assert len(nums)==len(secs)==91
s=''
for p,(n,t) in zip(nums,secs):
 t=t.replace(r'$\Psi$',r'\texorpdfstring{$\Psi$}{Psi}').replace(r'$\lambda$',r'\texorpdfstring{$\lambda$}{lambda}').replace('Ginzburg-Landau','Ginzburg--Landau').replace('Haas-van','Haas--van').replace('electron-phonon','electron--phonon').replace('Electron-phonon','Electron--phonon').replace('vertex function to the quasi-particle scattering','vertex function of the quasi-particle scattering')
 s+=f'{p+10} §{n}. {t}\n'
(Q/'sections').write_text(s)
h={6:'An almost ideal Fermi gas with repulsion',8:"Energy spectrum from the Green's function",11:"Thermodynamic quantities from the Green's function",16:'The vertex function and scattering amplitude',18:'The vertex function and quasi-particle interaction',20:'Limiting momentum and density',38:"Diagrams for temperature Green's functions",40:'Thermodynamics of a superfluid Fermi gas',42:"Temperature Green's functions in a Fermi gas",46:'Surface tension between superconducting and normal phases',49:'Diamagnetic susceptibility above the transition',51:'Current and magnetic field in a superconductor',52:'Depth of penetration of a magnetic field',54:'The Cooper effect for non-zero orbital angular momenta',56:'Electron motion in an external field',60:'Electron states in a magnetic field',65:'Electron--phonon interaction and the electron spectrum',69:'Magnetic moment in a ferromagnet',79:"Temperature Green's function of a photon",81:'Molecular interaction between solids. General formula',82:'Molecular interaction between solids. Limiting cases',83:'Asymptotic behaviour of the correlation function'}
main=main.replace(r'\renewcommand{\chaptermark}',''.join(r'\runningtitle{%d}{%s}'%(k,v)+'\n' for k,v in h.items())+r'\renewcommand{\chaptermark}')
Path('main.tex').write_text(main)
cov=(R/'cover.tex').read_text()
data=Path('cover/Statistical-Physics-2.tex').read_text()
Path('cover.tex').write_text(cov[:cov.index(r'\def\coColors')]+data[data.index(r'\def\coColors'):data.index(r'\input')]+cov[cov.index(r'\newfontfamily'):])
cfg=(T/'config.py').read_text().replace('Statistical-Physics-1.pdf','Statistical-Physics-2.pdf')
cfg=cfg[:cfg.index('starts=')]+f'starts={starts!r}\ntitles={titles!r}\n'+cfg[cfg.index('def texfile'):cfg.index('figpages=')]+'figpages=[]\n'+cfg[cfg.index('def final'):]
(Q/'config.py').write_text(cfg)
