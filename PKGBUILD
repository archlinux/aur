# Maintainer: AlexanderMattTurner <https://github.com/AlexanderMattTurner>
#
# Repackage the release's nFPM-built Arch archive. stamp.sh fills pkgver, the archive URL,
# SHA-256, dependencies and agent-glovebox.install scriptlets. scripts/regen.mjs updates
# pkgname and pkgdesc from config/packaging.json.
# makepkg supplies srcdir/pkgdir and consumes the metadata checked in below.
# shellcheck shell=bash disable=SC2034,SC2154
pkgname=agent-glovebox
pkgver=0.127.0
pkgrel=1
pkgdesc='Hardware-isolated, firewalled microVM sandbox for AI agent evals and coding'
arch=('x86_64')
url="https://github.com/AlexanderMattTurner/agent-glovebox"
license=('Apache-2.0')
# The release's package holds the bundled CPython as uv builds it, so makepkg neither strips it
# nor splits out a debug package of it.
options=('!strip' '!debug')
install=agent-glovebox.install

# makepkg unpacks the archive into srcdir as the user, so its links get the usual mode there. nFPM
# stores them with mode 0, which fakeroot would keep.
package() {
  cp --archive "$srcdir"/{etc,usr} "$pkgdir"
}
source=("$url/releases/download/v$pkgver/agent-glovebox-0.127.0-1-x86_64.pkg.tar.zst")
sha256sums=('624bc800c3d366899affa330d4ea4cdba8c93a8d67fa99f18a22853797b94bbb')
depends=('bash>=5'
'systemd'
'git'
'openssl'
'tmux'
'nftables'
'sudo'
'curl>=7.75'
'iproute'
'containerd'
'device-mapper'
'e2fsprogs'
'iptables'
'jq'
'util-linux')
