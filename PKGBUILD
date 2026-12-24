# Maintainer: Shanoa Ice <fuyutsuki98_r@outlook.com>

pkgname=skills-manager-bin
pkgver=1.49.0
pkgrel=1
epoch=
pkgdesc="A lightweight desktop app to manage, sync, and organize AI agent skills across 15+ coding tools — Cursor, Claude Code, Codex, Copilot, and more."
arch=('x86_64')
url="https://github.com/xingkongliang/skills-manager"
license=('MIT')
groups=()
depends=('webkit2gtk-4.1' 'gtk3' 'xz')
makedepends=()
checkdepends=()
optdepends=()
provides=('skills-manager')
conflicts=('skills-manager')
replaces=()
source_x86_64=("https://github.com/xingkongliang/skills-manager/releases/download/v$pkgver/skills-manager-${pkgver}-1.x86_64.rpm")
b2sums_x86_64=('0a7551e30db3b14ae4e796e36c1d53448f681bfc56ab2abfe79505f914c093673325f65ccb9dde7fb68b3c8baded59f25bc74bb8c348fa1e9d06f1d0ade29bb9')
noextract=('skills-manager-${pkgver}-1.x86_64.rpm')

package() {
	bsdtar -xf "$srcdir/skills-manager-${pkgver}-1.x86_64.rpm" -C "$pkgdir"
}
