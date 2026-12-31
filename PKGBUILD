# Maintainer: Mark Wagie <mark dot wagie at proton dot me>
pkgname=firecrest-bin
_app_id="org.airvpn.${pkgname%-bin}"
pkgver=0.1.0
pkgrel=2
pkgdesc="Graphical client of the AirVPN Suite's Bluetit daemon"
arch=('x86_64' 'aarch64')
url="https://airvpn.org/linux/firecrest"
license=('GPL-3.0-or-later')
depends=(
  'bluetit'
  'gtk4'
)
checkdepends=('desktop-file-utils')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
install="${pkgname%-bin}.install"
source_x86_64=("https://eddie.website/repository/Firecrest/$pkgver/Firecrest-x86_64-$pkgver.tar.gz"{,.sha512,.asc})
source_aarch64=("https://eddie.website/repository/Firecrest/$pkgver/Firecrest-aarch64-$pkgver.tar.gz"{,.sha512,.asc})
sha512sums_x86_64=('a31e3f728e532f77f9d9568b8100153bdd3baeb4c4ead287b5ebca9735a55e5ccd27c453ef04ee87358a75adbc43854f61b7d15d955dc8787aaae480ca703dae'
                   '60d0c27dc20846b62e2ce79f57e33703795ff250e16b291e436b6ae5febdaed8d93a21a648c3b328d002b990eba7ab0ac8e1269199ceb201fde5f82e98a940fa'
                   'SKIP')
sha512sums_aarch64=('a29d4c2a76de6fd9b3d33f777a67378feef217dbebdb98320ce9fd0460de3b0a58dbabbef68d0a9646ad343578929e248c3773c50ca684ccf20acb88f4e9bda0'
                    'a6e09b0d4d9acfbb01f558e3124f49e10e1f2f501b2c8f9d55cf1461ac900a61267ecdd96cc5f715a1c9e051d23f91af4201bec4cff15081b9d02a4f098ec819'
                    'SKIP')
validpgpkeys=('12243800F676F47EFFAAB226D8EE31E5ED4452AF')  # AirVPN Releases <support@airvpn.org>

prepare() {
  sha512sum --check "Firecrest-${CARCH}-$pkgver.tar.gz.sha512"
}

check() {
  cd Firecrest
  desktop-file-validate "share/applications/${_app_id}.desktop"
}

package() {
  cd Firecrest
  install -Dm755 "bin/${pkgname%-bin}" -t "$pkgdir/usr/bin/"
  install -Dm644 "share/applications/${_app_id}.desktop" -t \
    "$pkgdir/usr/share/applications/"
  install -Dm644 "share/icons/hicolor/scalable/apps/${_app_id}.svg" -t \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/"
  install -Dm644 share/icons/hicolor/scalable/status/*.svg -t \
    "$pkgdir/usr/share/icons/hicolor/scalable/status/"
}
