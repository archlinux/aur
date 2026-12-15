# Maintainer: AlexanderMattTurner <https://github.com/AlexanderMattTurner>
#
# AUR PKGBUILD for agent-glovebox: the launcher and the sandbox units. packaging/build.sh sets
# pkgver and the source tarball's sha256 when it builds the package, so no release edits this file.
# gen-packaging writes the name, the description and both dependency lists from config/packaging.json.
#
# makepkg provides srcdir/pkgdir and consumes the metadata vars, so shellcheck's
# "unused"/"unassigned" heuristics don't apply to a PKGBUILD.
# shellcheck shell=bash disable=SC2034,SC2154
pkgname=agent-glovebox
pkgver=0.119.0
pkgrel=1
pkgdesc='Hardware-isolated, firewalled microVM sandbox for AI agent evals and coding'
arch=('x86_64' 'aarch64')
url="https://github.com/AlexanderMattTurner/agent-glovebox"
license=('Apache-2.0')
depends=('bash>=5' 'systemd' 'git' 'openssl' 'socat' 'tmux' 'nftables' 'publicsuffix-list' 'sudo' 'curl>=7.75' 'iproute2')
optdepends=('nodejs')
# packaging/runtime.sh downloads the pinned uv, which installs the product's CPython.
# packaging/stage.sh runs install.py on the build host's python before that runtime exists.
makedepends=('curl' 'python')
# The deb and rpm ship the bundled CPython as uv builds it, so makepkg neither strips it nor
# splits out a debug package of it.
options=('!strip' '!debug')
install="$pkgname.install"
source=("$pkgname-$pkgver.tar.gz::$url/releases/download/v$pkgver/$pkgname-$pkgver.tar.gz")
sha256sums=('eb7a25cbc004aec18f101b51cff40f9c651d7b47a1c9a04ba47706b5820281c3')

package() {
  cd "$srcdir/$pkgname-$pkgver" || exit 1
  bash packaging/stage.sh . "$pkgdir"
}
