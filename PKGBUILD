# Maintainer: Ryan Petris <ryan@petris.net>

pkgname=bartizan-bin
pkgver=0.11.15
pkgrel=1
pkgdesc='SSH terminals and remote browsing'
url='https://github.com/ryanpetris/bartizan'
arch=('x86_64')
license=('MIT')
depends=(
    'alsa-lib'
    'at-spi2-core'
    'cairo'
    'dbus'
    'expat'
    'glib2'
    'glibc'
    'gtk3'
    'hicolor-icon-theme'
    'libcups'
    'libgcc'
    'libstdc++'
    'libx11'
    'libxcb'
    'libxcomposite'
    'libxdamage'
    'libxext'
    'libxfixes'
    'libxkbcommon'
    'libxrandr'
    'mesa'
    'nspr'
    'nss'
    'openssh'
    'pango'
    'systemd-libs'
)
optdepends=('xdg-utils: open links in an external browser')
provides=("bartizan=$pkgver")
conflicts=('bartizan')
options=('!strip' '!debug')
_archive="bartizan-$pkgver-1-x86_64.pkg.tar.zst"
source=("$url/releases/download/v$pkgver/$_archive")
noextract=("$_archive")
b2sums=('c8e82baa851590062728d434466d7f2fa0dfa5f04569fc221484bc564442cc9a178077567c8a2657a690ff5eed170dc8f5884df078b7732c257cb40fe50a377a')

package() {
    bsdtar -xpf "$_archive" -C "$pkgdir" opt usr
    mv "$pkgdir/usr/share/licenses/bartizan" "$pkgdir/usr/share/licenses/$pkgname"
}
