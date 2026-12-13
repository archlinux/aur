#Maintainer: zayatura <zayatura@mailbox.org>
pkgname=infra-arcana
pkgver=24.0.0
pkgrel=1
epoch=
pkgdesc="Roguelike game inspired by H.P. Lovecraft"
arch=('i686' 'x86_64')
url="https://sites.google.com/site/infraarcana/home"
license=('custom:Infra Arcana License')
groups=()
makedepends=(icoutils)
depends=('sdl2_image' 'sdl2_mixer' 'hicolor-icon-theme')
conflicts=('infra-arcana-git')

install=${pkgname}.install
source=("ia_linux_x64_v$pkgver.zip::https://gitlab.com/martin-tornqvist/ia/-/jobs/artifacts/v$pkgver/download?job=build-linux"
    "icon_v$pkgver.ico::https://gitlab.com/martin-tornqvist/ia/-/raw/v$pkgver/icon/icon.ico?inline=false"
    "${pkgname}.install"
    "${pkgname}.desktop"
    "${pkgname}")
sha256sums=('89839aba9eba1857b2de8cabcd4e8ad5149aad077991164bea78380b0a510ac9'
         '5c5b0b435e5effead5a700bc870aaf227536f32e736348f23956048d7c3225fd'
         '3675cbaa28ce7e9e99271914f957cdbec942799aef0f88584cd99ddd642360d2'
         'cc38ecfb7529cefabb350c9269349477f028629f8d32d75aaea03b7bb3571869'
         '2db47e30b1277a8cf61d48d21260c3e1743d23c22f5d937fb515365de58605d9')

prepare() {
  icotool -x -o . icon_v$pkgver.ico
}

package() {
  cd $srcdir/ia_linux_x64_v$pkgver
  
  #install licenses (glob, since the set of license files changes between releases)
  install -Dm644 -t "${pkgdir}/usr/share/licenses/${pkgname}/" ./LICENSE*.txt

  #install docs
  install -DTm644 "./contact.txt" \
    "${pkgdir}/usr/share/doc/${pkgname}/contact.txt"
  install -DTm644 "./credits.txt" \
    "${pkgdir}/usr/share/doc/${pkgname}/credits.txt"
  install -DTm644 "./release_history.txt" \
    "${pkgdir}/usr/share/doc/${pkgname}/release_history.txt"

  # copy data
  mkdir -p "${pkgdir}/opt/${pkgname}/"
  cp -R ./audio "${pkgdir}/opt/${pkgname}/"
  cp -R ./data "${pkgdir}/opt/${pkgname}/"
  cp -R ./gfx "${pkgdir}/opt/${pkgname}/"
  cp ./manual.txt "${pkgdir}/opt/${pkgname}/"

  # copy main binary
  install -Dm755 ./ia "${pkgdir}/opt/${pkgname}/infra-arcana"

  # install the launcher file, meant to launch the game from the command-line
  install -Dm755 "${srcdir}/${pkgname}" "${pkgdir}/usr/bin/${pkgname}"

  #install icons
  install -Dm644 "${srcdir}/icon_v${pkgver}_1_16x16x32.png" \
    "$pkgdir/usr/share/icons/hicolor/16x16/apps/${pkgname}.png"
  install -Dm644 "${srcdir}/icon_v${pkgver}_2_32x32x32.png" \
    "$pkgdir/usr/share/icons/hicolor/32x32/apps/${pkgname}.png"
  install -Dm644 "${srcdir}/icon_v${pkgver}_3_48x48x32.png" \
    "$pkgdir/usr/share/icons/hicolor/48x48/apps/${pkgname}.png"
  install -Dm644 "${srcdir}/icon_v${pkgver}_4_64x64x32.png" \
    "$pkgdir/usr/share/icons/hicolor/64x64/apps/${pkgname}.png"
  install -Dm644 "${srcdir}/icon_v${pkgver}_5_128x128x32.png" \
    "$pkgdir/usr/share/icons/hicolor/128x128/apps/${pkgname}.png"
  install -Dm644 "${srcdir}/icon_v${pkgver}_6_256x256x32.png" \
    "$pkgdir/usr/share/icons/hicolor/256x256/apps/${pkgname}.png"
  # install the .desktop file
  install -Dm644 "${srcdir}/${pkgname}.desktop" \
    "$pkgdir/usr/share/applications/${pkgname}.desktop"
}
