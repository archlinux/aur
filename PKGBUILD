# Maintainer: Shorin <shorin@example.com>
pkgname=linuxqq-wayland-fix
pkgver=0.2.31
pkgrel=1
pkgdesc="修复 Linux QQ 在 Wayland 下的屏幕共享、共享电脑声音、剪贴板和截图问题"
arch=('x86_64' 'aarch64')
url="https://github.com/SHORiN-KiWATA/linuxqq-wayland-fix"
license=('MIT')
depends=('glibc' 'glib2' 'libx11' 'wayland' 'linuxqq')
makedepends=('libpulse' 'libpipewire' 'pkgconf')
provides=('linuxqq-wayland-fix')
conflicts=('linuxqq-wayland-fix-git' 'linuxqq-clipsync')
options=('!debug')
optdepends=('xdg-desktop-portal: 屏幕录制（需要合成器对应的后端）')

source=("$pkgname-$pkgver.tar.gz::https://github.com/SHORiN-KiWATA/linuxqq-wayland-fix/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('761566d4b63f69eb02d4305d8ab59c2c6d5f98255e80b754c09c33a87a5d7d2d')

build() {
    cd "$pkgname-$pkgver"
    make VERSION="$pkgver"
}

package() {
    cd "$pkgname-$pkgver"
    make install DESTDIR="$pkgdir" PREFIX=/usr VERSION="$pkgver"
}
