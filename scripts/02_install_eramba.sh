#!/usr/bin/env bash
# Configure and start Eramba Community (run inside the VM).
set -euo pipefail
cd ~/eramba
VMIP="${1:-192.168.176.128}"

# Replace the public default secrets with random ones (first run only).
if grep -q 'Your_DB_user_P@ssw0rd' .env; then
  sed -i \
    -e "s|^DB_PASSWORD=.*|DB_PASSWORD=$(openssl rand -hex 24)|" \
    -e "s|^MYSQL_ROOT_PASSWORD=.*|MYSQL_ROOT_PASSWORD=$(openssl rand -hex 24)|" \
    -e "s|^OAUTH2_INTROSPECTION_CLIENT_SECRET=.*|OAUTH2_INTROSPECTION_CLIENT_SECRET=$(openssl rand -hex 32)|" \
    -e "s|^TRIGGER_RUNNER_SHARED_SECRET=.*|TRIGGER_RUNNER_SHARED_SECRET=$(openssl rand -hex 32)|" \
    .env
fi
sed -i "s|^PUBLIC_ADDRESS=.*|PUBLIC_ADDRESS=https://${VMIP}:8443|" .env

docker compose -f docker-compose.simple-install.yml up -d --quiet-pull
docker compose -f docker-compose.simple-install.yml ps
