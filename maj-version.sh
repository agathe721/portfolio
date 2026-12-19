#!/bin/sh
# Avant chaque mise en ligne : donne un nouveau numéro de version au carnet (index.html et version.txt),
# pour que les onglets déjà ouverts chez les visiteurs se mettent à jour.
cd "$(dirname "$0")"
V=$(date +%Y%m%d-%H%M%S)
sed -i '' "s|<meta name=\"version\" content=\"[^\"]*\">|<meta name=\"version\" content=\"$V\">|" index.html mobile.html
printf '%s\n' "$V" > version.txt
echo "version $V"
python3 faire-tel.py    # la version téléphone suit toujours le carnet
