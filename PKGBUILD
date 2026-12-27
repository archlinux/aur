# Maintainer: coxackie <22049642+coxackie@users.noreply.github.com>
pkgname=iocaste
pkgver=0.1.0
pkgrel=1
pkgdesc='Native GTK4 notebook editor for local Jupyter kernels'
arch=('x86_64')
url='https://github.com/coxackie/iocaste'
license=('GPL-3.0-only' 'LicenseRef-BaKoMa')
depends=(
    'bubblewrap' 'cairo' 'cyllene>=0.1.0' 'cyllene-public-api=0.1' 'fontconfig' 'glib2>=2.80' 'glibc>=2.36'
    'glycin>=2.0.1' 'glycin-gtk4>=2' 'graphene' 'gtk4>=1:4.16' 'gtksourceview5'
    'hicolor-icon-theme' 'lasem>=0.6' 'libadwaita>=1:1.8' 'libepoxy' 'libgcc'
    'md4c' 'pango' 'yyjson>=0.13.0'
)
optdepends=('python-ipykernel: run Python notebooks with a local kernel'
            'python-ipywidgets: produce interactive controls from Python notebooks')
source=("$url/releases/download/v$pkgver/$pkgname-$pkgver.tar.gz")
sha256sums=('a3a17870e488fdabf98d56ba708ff38ca13f17e14b24a05e64f7319109ceabb7')

build() {
    cd "$pkgname-$pkgver"
    make PREFIX=/usr build/iocaste
}

package() {
    cd "$pkgname-$pkgver"
    make PREFIX=/usr DESTDIR="$pkgdir" install
}
