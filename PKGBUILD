# Maintainer: Autumn (Bee) <10378052+bee-san at users dot noreply dot github dot com>

pkgname=mangatan-bin
_pkgname=mangatan
pkgver=1.3.7
pkgrel=1
pkgdesc="Read manga and light novels, and watch anime"
arch=('x86_64')
url="https://github.com/1Selxo/Mangatan"
license=('GPL-3.0-only')

makedepends=('patchelf')
depends=(
  'alsa-lib'
  'at-spi2-core'
  'cairo'
  'fontconfig'
  'gdk-pixbuf2'
  'glib2'
  'glibc'
  'gtk3'
  'harfbuzz'
  'libepoxy'
  'libgcc'
  'libsecret'
  'libstdc++'
  'libsoup3'
  'mpv'
  'pango'
  'webkit2gtk-4.1'
  'xdg-desktop-portal'
  'xdg-user-dirs'
  'xdg-utils'
  'zlib-ng-compat'
)

optdepends=(
  'xdg-desktop-portal-gtk: File picker on desktops without a portal backend'
  'mangatan-extension-server: Mihon extension support via the Mihon bridge'
)

provides=('mangatan' 'mangayomi')
conflicts=(
  'mangatan'
  'mangatan-git'
  'mangayomi'
  'mangayomi-bin'
  'mangayomi-git'
)
options=('!strip')

source=(
  "mangatan.desktop::https://raw.githubusercontent.com/1Selxo/Mangatan/v${pkgver}/linux/mangayomi.desktop"
  "LICENSE-${pkgver}::https://raw.githubusercontent.com/1Selxo/Mangatan/v${pkgver}/LICENSE"
)
source_x86_64=(
  "${pkgname}-${pkgver}-${CARCH}.tar.gz::${url}/releases/download/v${pkgver}/Mangatan-v${pkgver}-linux-${CARCH}.tar.gz"
)

sha256sums=(
  '69621d0b47b80b6cd97b3c27e69dc309fa571af7b6f838125138daceaaacf1cc'
  'e57f1c320b8cf8798a7d2ff83a6f9e06a33a03585f6e065fea97f1d86db84052'
)
sha256sums_x86_64=(
  '06ee2f3ba581f8dc3c7e5fafc6579b22be863629509bb591de7049e38d69d0f2'
)

package() {
  local bundle="${srcdir}/Mangatan-v${pkgver}-linux-${CARCH}"

  install -dm755 "${pkgdir}/usr/lib/${_pkgname}"
  cp -a "${bundle}/." "${pkgdir}/usr/lib/${_pkgname}/"

  install -dm755 "${pkgdir}/usr/bin"
  ln -s "/usr/lib/${_pkgname}/mangayomi" "${pkgdir}/usr/bin/mangatan"
  ln -s "/usr/lib/${_pkgname}/mangayomi" "${pkgdir}/usr/bin/mangayomi"

  find "${pkgdir}/usr/lib/${_pkgname}/lib" \
    -maxdepth 1 -type f -name '*.so' \
    -exec patchelf --set-rpath '$ORIGIN' {} +

  install -Dm644 \
    "${bundle}/data/flutter_assets/assets/app_icons/icon.png" \
    "${pkgdir}/usr/share/pixmaps/mangayomi.png"

  install -Dm644 "${srcdir}/mangatan.desktop" \
    "${pkgdir}/usr/share/applications/mangayomi.desktop"

  install -Dm644 "${srcdir}/LICENSE-${pkgver}" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
