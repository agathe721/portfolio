# Fabrique tel.html, la version téléphone du carnet : la même page que index.html,
# mais avec les images allégées du dossier t/ (60 % de la taille : environ 3 fois moins de mémoire)
# et les photos des hobbies en petite taille. À relancer après chaque changement de index.html
# (maj-version.sh le fait tout seul).
import os, re
ici = os.path.dirname(os.path.abspath(__file__))
s = open(os.path.join(ici, 'index.html'), encoding='utf-8').read()
legeres = [os.path.relpath(os.path.join(d, f), os.path.join(ici, 't'))
           for d, _, fs in os.walk(os.path.join(ici, 't')) for f in fs if not f.startswith('.')]
for p in sorted(legeres, key=len, reverse=True):
    s, n = re.subn(r'(?<![\w/.-])' + re.escape(p), 't/' + p, s)
    if not n: print('pas trouvé :', p)
a = "const TACTILE = matchMedia('(pointer: coarse)').matches;"
assert s.count(a) == 1
s = s.replace(a, "const TACTILE = true;   // version téléphone : toujours les petites photos")
s = re.sub(r'<script>/\* VERS-TEL.*?</script>\n', '', s, flags=re.S)   # la version téléphone ne renvoie nulle part
assert 'VERS-TEL' not in s
open(os.path.join(ici, 'tel.html'), 'w', encoding='utf-8').write(s)
print('tel.html :', len(legeres), 'images allégées')
