#!/usr/bin/env sh
set -eu

# Update system
pacman -Syu --noconfirm

# Install Docker
pacman -S --noconfirm docker
systemctl enable docker

# Create user for AUR builds
pacman -S --noconfirm --needed base-devel git
useradd -m builduser
echo "builduser ALL=(ALL:ALL) NOPASSWD: ALL" > /etc/sudoers.d/builduser
# shellcheck disable=SC2016
echo 'MAKEFLAGS="-j$(nproc)"' >> /etc/makepkg.conf

# Install Sysbox
sudo -u builduser -i sh -euc 'git clone https://aur.archlinux.org/protoc-gen-go.git && makepkg -D protoc-gen-go -si --noconfirm'
sudo -u builduser -i sh -euc 'git clone https://aur.archlinux.org/protoc-gen-go-grpc.git && makepkg -D protoc-gen-go-grpc -si --noconfirm'
sudo -u builduser -i sh -euc 'git clone https://aur.archlinux.org/sysbox-ce.git && makepkg -D sysbox-ce -si --noconfirm'

mkdir -p /etc/docker
cat >/etc/docker/daemon.json <<EOF
{
  "runtimes": {
    "sysbox-runc": {
      "path": "/usr/bin/sysbox-runc",
      "runtimeArgs": ["--no-kernel-check"]
    }
  }
}
EOF

systemctl enable sysbox
