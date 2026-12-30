# Maintainer: coxackie <22049642+coxackie@users.noreply.github.com>
pkgname=iocaste
pkgver=0.1.1
pkgrel=1
pkgdesc='Native GTK4 notebook editor for local Jupyter kernels'
arch=('x86_64')
url='https://github.com/coxackie/iocaste'
license=('GPL-3.0-only' 'LicenseRef-BaKoMa')
depends=(
    'bubblewrap' 'cairo' 'cyllene>=0.1.0' 'cyllene-public-api=0.1' 'fontconfig' 'glib2>=2.80' 'glibc>=2.36'
    'glycin>=2.0.1' 'glycin-gtk4>=2' 'graphene' 'gtk4>=1:4.16' 'gtksourceview5' 'gumbo-parser>=0.14.1'
    'hicolor-icon-theme' 'lasem>=0.6' 'libadwaita>=1:1.8' 'libepoxy' 'libgcc'
    'md4c' 'nettle>=3.10' 'pango' 'yyjson>=0.13.0'
)
optdepends=('python-ipykernel: run Python notebooks with a local kernel'
            'python-ipywidgets: produce interactive controls from Python notebooks')
source=("$url/releases/download/v$pkgver/$pkgname-$pkgver.tar.gz")
sha256sums=('c1bb97be65ce9becd73be7e784a58fedfc8c96f46b66569b8a3f0630706d79da')

build() {
    cd "$pkgname-$pkgver"
    make PREFIX=/usr build/iocaste
}

package() {
    cd "$pkgname-$pkgver"
    make PREFIX=/usr DESTDIR="$pkgdir" install
}
