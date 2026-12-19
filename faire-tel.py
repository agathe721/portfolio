# Fabrique tel.html, la version téléphone du carnet : la même page que index.html,
# mais avec les images allégées du dossier t/ (60 % de la taille : environ 3 fois moins de mémoire)
# et les photos des hobbies en petite taille. À relancer après chaque changement de index.html
# (maj-version.sh le fait tout seul).
import os, re
ici = os.path.dirname(os.path.abspath(__file__))
s = open(os.path.join(ici, 'index.html'), encoding='utf-8').read()
legeres = [os.path.relpath(os.path.join(d, f), os.path.join(ici, 't'))
           for d, _, fs in os.walk(os.path.join(ici, 't')) for f in fs if not f.startswith(('.', 'flou-'))]
for p in sorted(legeres, key=len, reverse=True):
    s, n = re.subn(r'(?<![\w/.-])' + re.escape(p), 't/' + p, s)
    if not n: print('pas trouvé :', p)
a = "const TACTILE = matchMedia('(pointer: coarse)').matches;"
assert s.count(a) == 1
s = s.replace(a, "const TACTILE = true;   // version téléphone : toujours les petites photos")
s = re.sub(r'<script>/\* VERS-TEL.*?</script>\n', '', s, flags=re.S)   # la version téléphone ne renvoie nulle part
assert 'VERS-TEL' not in s
# ---- ce qui pèse le plus sur la mémoire d'un téléphone : les grands dessins et les flous ----
def remplace(a, b):
    global s
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b)
remplace("const Q = matchMedia('(pointer: coarse)').matches ? 1 : 1.5;", "const Q = 0.7;")      # les paillettes : un dessin 4 fois plus petit
remplace("const E = matchMedia('(pointer: coarse)').matches ? 1.4 : 2, cv", "const E = 1, cv")   # la page « Moi » qui se tourne
remplace("dpr = Math.min(2, window.devicePixelRatio || 1);", "dpr = 1;")                         # la traînée d'étoiles
# les fonds flous : des images déjà floutées (minuscules), au lieu d'un flou calculé en direct sur tout l'écran
remplace("</style>\n<link rel=\"preconnect\"", """  /* version téléphone : fonds déjà floutés, aucun filtre */
  .fond-flou { filter: none !important; background-image: url(t/flou-gauche.webp) !important; }
  .fond-flou.droite { background-image: url(t/flou-droite.webp) !important; }
</style>
<link rel="preconnect\"""")
# un filet : si le téléphone a dû fermer la page (manque de mémoire), on rouvre la version simple au lieu d'une page blanche
remplace('<meta name="viewport" content="width=device-width, initial-scale=1">\n', """<meta name="viewport" content="width=device-width, initial-scale=1">
<script>/* FILET : la page précédente s'est arrêtée d'un coup (le téléphone l'a fermée) → version simple */
  (function () {
    try {
      var k = 'carnet-vivant', v = +sessionStorage.getItem(k);
      if (v && Date.now() - v < 30000 && !/[?&]anime\\b/.test(location.search)) { sessionStorage.removeItem(k); location.replace('mobile.html?plante'); return; }
      var vivre = function () { sessionStorage.setItem(k, Date.now()); };
      vivre(); setInterval(vivre, 2000);
      addEventListener('pagehide', function () { sessionStorage.removeItem(k); });
    } catch (e) {}
  })();
</script>
""")
open(os.path.join(ici, 'tel.html'), 'w', encoding='utf-8').write(s)
print('tel.html :', len(legeres), 'images allégées')
