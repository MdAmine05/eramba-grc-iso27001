#!/usr/bin/env bash
# Teste la dernière sauvegarde dans une base temporaire, sans toucher à la base réelle.
set -euo pipefail
SRC=$(ls -d ~/sauvegardes/*/ | tail -1)
T=eramba_test_restauration
(cd "$SRC" && sha256sum -c --quiet SHA256SUMS)
sql() { docker exec -i mysql sh -c 'MYSQL_PWD="$MYSQL_ROOT_PASSWORD" exec mysql -uroot -N "$@"' _ "$@"; }
sql -e "CREATE DATABASE $T"
trap 'sql -e "DROP DATABASE $T"' EXIT
zcat "$SRC/base.sql.gz" | sql "$T"
DB=$(docker exec mysql printenv MYSQL_DATABASE)
for t in users security_policies security_services security_service_audits assets risks compliance_package_items; do
  echo "$t : base réelle $(sql -e "SELECT COUNT(*) FROM $DB.$t"), copie restaurée $(sql -e "SELECT COUNT(*) FROM $T.$t")"
done
