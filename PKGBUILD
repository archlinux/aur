# Maintainer: monsoon235 <29970829+monsoon235@users.noreply.github.com>
pkgname=whitesur-kde-theme-git
_gitname=WhiteSur-kde
pkgver=r157.cf4df59
pkgrel=2
pkgdesc='macOS Big Sur theme for KDE Plasma (development version)'
arch=('any')
url="https://github.com/vinceliuice/${_gitname}"
license=('GPL-3.0-only')
makedepends=('git')
optdepends=(
    'plasma-desktop: for the included Plasma theme'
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

prepare() {
    rm -rf "$srcdir/${_gitname}-build"
    cp -a "$srcdir/$_gitname" "$srcdir/${_gitname}-build"
    cd "$srcdir/${_gitname}-build"
    sed -i         -e 's|AURORAE_DIR="/usr/share/|AURORAE_DIR="${PKGDIR}/usr/share/|'         -e 's|SCHEMES_DIR="/usr/share/|SCHEMES_DIR="${PKGDIR}/usr/share/|'         -e 's|PLASMA_DIR="/usr/share/|PLASMA_DIR="${PKGDIR}/usr/share/|'         -e 's|LOOKFEEL_DIR="/usr/share/|LOOKFEEL_DIR="${PKGDIR}/usr/share/|'         -e 's|KVANTUM_DIR="/usr/share/|KVANTUM_DIR="${PKGDIR}/usr/share/|'         -e 's|WALLPAPER_DIR="/usr/share/|WALLPAPER_DIR="${PKGDIR}/usr/share/|'         install.sh
}

package() {
    cd "$srcdir/${_gitname}-build"
    PKGDIR="$pkgdir" ./install.sh
    install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE
}
