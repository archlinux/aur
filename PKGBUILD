# Maintainer: Mark Karlinsky <mark.devnull@gmail.com>
# Contributor: GreyXor <greyxor@protonmail.com>
# Contributor: Justine Smithies <justine AT smithies DOT me DOT uk>
# Contributor: Sibren Vasse <arch@sibrenvasse.nl>
# Contributor: gilbus <aur(AT)tinkershell.eu>
pkgname=swayidle-nologind
pkgver=1.9.1
pkgrel=1
pkgdesc="Idle management daemon for Wayland (without [e]logind integration)"
arch=('x86_64')
url="https://github.com/swaywm/swayidle"
license=("MIT")
depends=(
"wayland"
"glibc"
)
makedepends=(
"git"
"meson"
"scdoc"
"wayland-protocols"
)
provides=("swayidle=$pkgver")
conflicts=("swayidle")
_tag=c85c4503654cda07fedd6f21c88f4cad0982c6b2 # git rev-parse v${pkgver}
source=("$pkgname::git+${url}.git#tag=${_tag}")
sha256sums=('e4408e63747883c62695f53d76f801eddecfaa0aa7e3a17ec2eb6ea76ac27015')

build() {
  arch-meson "$pkgname" build -Dlogind=disabled
  meson compile -C build
}

package() {
  meson install -C build --destdir "$pkgdir"

  install -Dm644 "${pkgname}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "${pkgname}/README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
