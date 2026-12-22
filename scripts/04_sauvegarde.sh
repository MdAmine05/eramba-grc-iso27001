#!/usr/bin/env bash
# Sauvegarde d'Eramba, à lancer dans la VM. La base est copiée sans arrêter la plateforme.
set -euo pipefail
umask 077
DEST=~/sauvegardes/$(date +%Y%m%d-%H%M%S)
mkdir -p "$DEST"

# 1. Base de données : utilisateurs, politiques, risques, contrôles, audits
docker exec mysql sh -c 'MYSQL_PWD="$MYSQL_ROOT_PASSWORD" mysqldump -uroot --single-transaction --routines --no-tablespaces "$MYSQL_DATABASE"' | gzip > "$DEST/base.sql.gz"
# 2. Fichiers déposés dans Eramba (pièces jointes)
docker exec eramba tar -C /var/www/eramba/app/upgrade -czf - data > "$DEST/fichiers.tar.gz"
# 3. Configuration (contient les mots de passe : ne pas partager)
cp ~/eramba/.env "$DEST/env.sauvegarde"

gzip -t "$DEST/base.sql.gz"
gzip -t "$DEST/fichiers.tar.gz"
zcat "$DEST/base.sql.gz" | tail -1 | grep -q 'Dump completed'
(cd "$DEST" && sha256sum * > SHA256SUMS)
echo "Sauvegarde terminée : $DEST"
ls -lh "$DEST"
