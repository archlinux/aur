# Maintainer: levinion <levinnion@gmail.com>

pkgname=ura-bin
pkgver=0.4.0
pkgrel=1
pkgdesc="Minimalist Wayland compositor built on wlroots, Hierro Vulkan renderer, and QuickJS-NG"
arch=('x86_64')
url="https://github.com/levinion/ura"
license=('GPL-3.0-or-later')
provides=('ura')
conflicts=('ura')
depends=('wlroots0.20' 'wayland' 'libxkbcommon' 'libinput' 'mesa' 'libdrm' 'pixman' 'vulkan-icd-loader' 'spdlog')
optdepends=('foot: default terminal in init.js' 'git: install and upgrade plugins via ura plugin' 'typescript: compile TypeScript plugins via ura plugin install')
options=('!strip' '!debug')
source=("$pkgname-$pkgver.tar.gz::$url/releases/download/v$pkgver/ura-v$pkgver-linux-x86_64.tar.gz")
noextract=("$pkgname-$pkgver.tar.gz")
sha256sums=('b5aac8d53fd51c17dccb6957d4e66cc72fdab3a2b4fe1c711df317877a3610d2')

package() {
  tar -xzf "$srcdir/$pkgname-$pkgver.tar.gz" -C "$pkgdir"
}
