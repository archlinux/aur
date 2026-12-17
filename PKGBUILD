# Maintainer: Shanoa Ice <fuyutsuki98_r@outlook.com>

pkgname=skills-manager-bin
pkgver=1.46.0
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
b2sums_x86_64=('ee9e8bd2efc372fc9a37da818145a00b43d5c5ec4e67a3e078f15a29db9c3f4be571635da88c79199dc714207affac66f0aa53fd98c1297163fa534047afbb34')
noextract=('skills-manager-${pkgver}-1.x86_64.rpm')

package() {
	bsdtar -xf "$srcdir/skills-manager-${pkgver}-1.x86_64.rpm" -C "$pkgdir"
}
