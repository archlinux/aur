# Maintainer: monsoon235 <29970829+monsoon235@users.noreply.github.com>
pkgname=macsequoia-kde-theme-git
_gitname=MacSequoia-kde
pkgver=r15.9d68985
pkgrel=2
pkgdesc='macOS Sequoia theme for KDE Plasma (development version)'
arch=('any')
url="https://github.com/vinceliuice/${_gitname}"
license=('GPL-3.0-only')
makedepends=('git')
optdepends=(
    'kvantum: Kvantum theme support'
    'sddm: SDDM theme support'
    'whitesur-icon-theme: WhiteSur icon theme'
    'whitesur-cursor-theme: WhiteSur cursor theme'
    'whitesur-gtk-theme: WhiteSur GTK theme'
)
provides=("${pkgname%-git}")
conflicts=("${pkgname%-git}")
source=("${_gitname}::git+${url}.git")
sha256sums=('SKIP')

pkgver() {
    cd "$_gitname"
    printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

package() {
    cd "$_gitname"
    ./install.sh -d "$pkgdir/usr"
    install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE
}
