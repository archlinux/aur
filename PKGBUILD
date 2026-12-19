# Maintainer: AlexanderMattTurner <https://github.com/AlexanderMattTurner>
#
# Repackage the release's nFPM-built Arch archive. stamp.sh fills pkgver, the archive URL,
# SHA-256, dependencies and agent-glovebox.install scriptlets. scripts/regen.mjs updates
# pkgname and pkgdesc from config/packaging.json.
# makepkg supplies srcdir/pkgdir and consumes the metadata checked in below.
# shellcheck shell=bash disable=SC2034,SC2154
pkgname=agent-glovebox
pkgver=0.121.0
pkgrel=1
pkgdesc='Hardware-isolated, firewalled microVM sandbox for AI agent evals and coding'
arch=('x86_64')
url="https://github.com/AlexanderMattTurner/agent-glovebox"
license=('Apache-2.0')
# The release's package holds the bundled CPython as uv builds it, so makepkg neither strips it
# nor splits out a debug package of it.
options=('!strip' '!debug')
install=agent-glovebox.install

package() {
  bsdtar -xpf "$srcdir/$pkgname-$pkgver"-*-"$CARCH.pkg.tar.zst" -C "$pkgdir" \
    --exclude .PKGINFO --exclude .MTREE --exclude .BUILDINFO --exclude .INSTALL
  # nFPM stores each symlink with mode 0, and fakeroot keeps that mode for the extracted link.
  # pacman -Qkk then reports a permissions mismatch on it. A new link takes the usual mode.
  find "$pkgdir" -type l -exec sh -c 'for l; do ln -sfn -- "$(readlink -- "$l")" "$l"; done' sh {} +
}
source=("$url/releases/download/v$pkgver/agent-glovebox-0.121.0-1-x86_64.pkg.tar.zst")
sha256sums=('26d36632317d04aecff50b4194f1b0fca6021ddebbdd4fd2bffade4533fa84bc')
noextract=('agent-glovebox-0.121.0-1-x86_64.pkg.tar.zst')
depends=('bash>=5' 'systemd' 'git' 'openssl' 'tmux' 'nftables' 'publicsuffix-list' 'sudo' 'curl>=7.75' 'iproute2' 'containerd' 'device-mapper' 'e2fsprogs' 'iptables' 'jq' 'util-linux')
optdepends=('nodejs')
