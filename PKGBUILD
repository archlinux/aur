# Maintainer: Apostolos Zlatinis <remizlatinis at gmail dot com>

_pkgname=ellinify
pkgname=ellinify-bin
pkgver=0.1.6
pkgrel=1
pkgdesc='Safely install and restore Greek game localizations (prebuilt)'
arch=('x86_64')
url='https://ellinify.remiservices.uk/'
license=('MIT')
depends=('cairo' 'dbus' 'gdk-pixbuf2' 'glib2' 'glibc' 'gtk3' 'hicolor-icon-theme' 'libgcc' 'libsoup3' 'webkit2gtk-4.1')
provides=('ellinify')
conflicts=('ellinify')
source=("${_pkgname}-${pkgver}.deb::https://github.com/RemiZlatinis/ellinify/releases/download/v${pkgver}/Ellinify_${pkgver}_amd64.deb"
        "ellinify-LICENSE::https://raw.githubusercontent.com/RemiZlatinis/ellinify/v${pkgver}/LICENSE"
        "ellinify-1024.png::https://raw.githubusercontent.com/RemiZlatinis/ellinify/v${pkgver}/assets/brand/icon-1024.png")
sha256sums=('1b6f8a2020380c44014a806c56dd9a3790b06e2157ea49023a6548839de7a326'
            '943a22d07dd6d2f92e2af730c3944ecaba938853fb3a983afd43437a83ed6398'
            '4b08a9b20836b01ae5ab5df88d86506141646193ede004e969da83bfdbbc3da1')

prepare() {
  # makepkg unpacks the .deb into its data.tar.* member; the compression
  # (gzip/xz/zstd) depends on the bundler, so accept any data.tar.*.
  local data_tar found=0
  for data_tar in "${srcdir}"/data.tar.*; do
    [[ -f $data_tar ]] || continue
    found=1
    bsdtar -xf "$data_tar" -C "${srcdir}/" || return 1
  done
  (( found )) || {
    echo "error: no data.tar.* found in ${srcdir}" >&2
    return 1
  }
}

package() {
  local icons="${pkgdir}/usr/share/icons/hicolor"
  local src_icons="${srcdir}/usr/share/icons/hicolor"

  cp -a "${srcdir}/usr" "${pkgdir}/"
  install -Dm644 "${srcdir}/ellinify-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

  # The 0.1.4 deb bundles exact scale-1 icons (16–512px); add the matching scale-2
  # hicolor dirs so HiDPI lookup gets exact double-resolution files.
  install -Dm644 "${src_icons}/32x32/apps/ellinify-app.png" "${icons}/16x16@2/apps/ellinify-app.png"
  install -Dm644 "${src_icons}/64x64/apps/ellinify-app.png" "${icons}/32x32@2/apps/ellinify-app.png"
  install -Dm644 "${src_icons}/128x128/apps/ellinify-app.png" "${icons}/64x64@2/apps/ellinify-app.png"
  install -Dm644 "${src_icons}/256x256/apps/ellinify-app.png" "${icons}/128x128@2/apps/ellinify-app.png"
  install -Dm644 "${src_icons}/512x512/apps/ellinify-app.png" "${icons}/256x256@2/apps/ellinify-app.png"
  install -Dm644 "${srcdir}/ellinify-1024.png" "${icons}/512x512@2/apps/ellinify-app.png"
}
