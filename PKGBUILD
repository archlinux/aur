# Maintainer: Gamesmes90 <gamesmes90@gmail.com>

pkgname="tele2drive-git"
_pkgname="${pkgname%-git}"
pkgver=0.11.3.r31.g1fb4367
pkgrel=1
pkgdesc="Use Telegram as an unlimited drive"
arch=(x86_64)
url="https://github.com/dimzfrantic/Tele2Drive"
license=('custom')
depends=('rclone' 'fuse3')
makedepends=('nodejs' 'npm')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
source=(
    "${_pkgname}::git+https://github.com/dimzfrantic/Tele2Drive.git"
    "tele2drive.desktop"
    "tele2drive.png"
)
sha256sums=('SKIP' 
            '118571d399a9f99927b8dbc268b46ca21d9a7dbc93236fcc92ce9d07992d77b3' 
            '1b316d3484908a3ee4a3001d1e112a5a10f74ea716db1b04cd17448dd7148156')

pkgver() {
  cd "${srcdir}/${_pkgname}"
  git describe --long --tags --abbrev=7 2>/dev/null | sed 's|[v]||g;s/\([^-]*-g\)/r\1/;s/-/./g' \
    || printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
    cd "$srcdir/${_pkgname}"
    npm install
}

build() {
    cd "$srcdir/${_pkgname}"
    npm run dist:linux
}

package() {
    install -Dm644 tele2drive.desktop "${pkgdir}/usr/share/applications/tele2drive.desktop"
    install -Dm644 tele2drive.png "${pkgdir}/usr/share/pixmaps/tele2drive.png"

    cd "$srcdir/${_pkgname}/dist/linux-unpacked"
    mkdir -p "$pkgdir/opt/${_pkgname}"
    cp -r "." "$pkgdir/opt/${_pkgname}"
}
