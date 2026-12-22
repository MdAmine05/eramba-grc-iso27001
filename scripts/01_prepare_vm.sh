#!/usr/bin/env bash
# Prepare the Ubuntu VM: SSH key access, Docker Engine + Compose, Git.
set -euo pipefail

echo "== 1/3 SSH key access"
mkdir -p ~/.ssh && chmod 700 ~/.ssh
touch ~/.ssh/authorized_keys && chmod 600 ~/.ssh/authorized_keys
KEY="$(cat ~/eramba_vm.pub)"
grep -qxF "$KEY" ~/.ssh/authorized_keys || printf '\n%s\n' "$KEY" >> ~/.ssh/authorized_keys

echo "== 2/3 Docker (your Ubuntu password is needed for sudo)"
if docker compose version >/dev/null 2>&1; then
  echo "Docker with Compose is already installed"
  command -v git >/dev/null || { sudo apt-get update; sudo apt-get install -y git; }
else
  sudo apt-get update
  sudo apt-get install -y ca-certificates curl git
  sudo install -m 0755 -d /etc/apt/keyrings
  sudo curl -fsSL https://download.docker.com/linux/ubuntu/gpg -o /etc/apt/keyrings/docker.asc
  sudo chmod a+r /etc/apt/keyrings/docker.asc
  . /etc/os-release
  echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.asc] https://download.docker.com/linux/ubuntu ${VERSION_CODENAME} stable" \
    | sudo tee /etc/apt/sources.list.d/docker.list >/dev/null
  sudo apt-get update
  sudo apt-get install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
fi

echo "== 3/3 Allow $USER to use Docker"
sudo systemctl enable --now docker
sudo usermod -aG docker "$USER"
echo "DONE - VM is ready"
