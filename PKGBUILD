# Maintainer: snogard <snogardb at gmail dot com>

pkgname=me3
pkgver=0.13.0
pkgrel=1
pkgdesc='Mod Engine 3, a framework for modding and instrumenting From Software games.'
arch=('x86_64')
url="https://github.com/garyttierney/me3"

depends=(
    'glibc'
    'libgcc'
    'openssl-3'
    'hicolor-icon-theme'
)

makedepends=(
    'imagemagick'
    'sed'
)

source=("https://github.com/garyttierney/me3/releases/download/v${pkgver}/me3-linux-amd64.tar.gz")
sha256sums=('f31579deebf75b4702059694b664bdd8917c4773ab0c266715ca8f92e1e93fc1')

options=('!debug')

build() {
    magick "${srcdir}/dist/me3.ico[5]" "${srcdir}/dist/output.png"
    sizes=(16 22 32 48 64 96 128 192 256)
    for i in "${sizes[@]}"; do
        folder="hicolor/${i}x${i}/apps"
        mkdir -p $folder
        magick "${srcdir}/dist/output.png" -filter box -resize ${i}x${i} $folder/me3.png
    done

    sed -i '/Exec=me3 launch/c\Exec=me3 --windows-binaries-dir "\/usr\/share\/me3\/win64" launch -p \%f' \
        ${srcdir}/dist/me3-launch.desktop
}

package(){
    install -Dm755 ${srcdir}/dist/me3.xml ${pkgdir}/usr/share/mime/packages/me3.xml
    install -Dm755 ${srcdir}/LICENSE-APACHE ${pkgdir}/usr/share/licenses/me3/APACHE
    install -Dm755 ${srcdir}/LICENSE-MIT ${pkgdir}/usr/share/licenses/me3/MIT

    # install windows binaries
    install -dm755 ${pkgdir}/usr/share/me3/win64
    cp -r --no-preserve=mode,ownership ${srcdir}/bin/win64 "${pkgdir}/usr/share/me3/"

    # desktop file
    install -Dm755 "${srcdir}/dist/me3-launch.desktop" "${pkgdir}/usr/share/applications/me3-launch.desktop"

    #install hicolor icons
    install -dm755 ${pkgdir}/usr/share/icons
    cp -r --no-preserve=mode,ownership hicolor "${pkgdir}/usr/share/icons/"

    # binary
    install -Dm755 ${srcdir}/bin/me3 ${pkgdir}/usr/bin/me3
}
