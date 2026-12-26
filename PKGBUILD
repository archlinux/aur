# Maintainer: Shanoa Ice <fuyutsuki98_r@outlook.com>

pkgname=skills-manager-bin
pkgver=1.51.0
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
b2sums_x86_64=('4fe396e223828880daa14f980c058b70ac394c0cf8977f4804a50942aa3365c9f109a478461acf852e282e2fc675e18f125babe0e4772d620aaa06b009c8b19e')
noextract=('skills-manager-${pkgver}-1.x86_64.rpm')

package() {
	bsdtar -xf "$srcdir/skills-manager-${pkgver}-1.x86_64.rpm" -C "$pkgdir"
}
