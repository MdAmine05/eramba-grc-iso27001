#!/usr/bin/env bash
# Démarre Eramba dans la VM, corrige l'adresse IP si elle a changé et attend que la page réponde.
set -euo pipefail
cd ~/eramba
F=docker-compose.simple-install.yml

ANCIENNE=$(sed -n 's|^PUBLIC_ADDRESS=https://\([0-9.]*\):8443.*|\1|p' .env)
IP=$ANCIENNE
if ! hostname -I | tr ' ' '\n' | grep -qxF "$ANCIENNE"; then
  IP=$(ip -4 route get 192.0.2.1 | grep -oP 'src \K[0-9.]+')
  echo "Adresse IP changée : $ANCIENNE -> $IP"
  sed -i "s|^PUBLIC_ADDRESS=.*|PUBLIC_ADDRESS=https://$IP:8443|" .env
fi

echo "Démarrage des conteneurs..."
docker compose -f "$F" up -d --pull never >/dev/null 2>&1 || { echo "Échec. Détail : docker compose -f $F up -d"; exit 1; }

echo "Attente de la page de connexion..."
for i in $(seq 60); do
  if [ "$(curl -skL -m 5 -o /dev/null -w '%{http_code}' "https://$IP:8443/login")" = 200 ]; then
    echo "Conteneurs actifs : $(docker compose -f "$F" ps -q --status running | wc -l) sur 7"
    echo "Eramba est prêt : https://$IP:8443"
    exit 0
  fi
  sleep 2
done
echo "La page ne répond pas. Voir : docker logs --tail 50 eramba"
exit 1
