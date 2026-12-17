# Maintainer: linzhizhi <qimuzi@aliyun.com>

pkgname=panache-app
pkgver=1.26.0
pkgrel=1
pkgdesc='Panache — 把文字、公式、表格和电路图排成手写稿的离线工作台（官方预编译包）'
arch=('x86_64')
url='https://github.com/SXP-Simon/Panache'
license=('AGPL-3.0-only')
depends=('gtk3' 'libgl' 'hicolor-icon-theme')
optdepends=('xdg-utils')
source=("Flutter-Panache-${pkgver}-linux-x64.tar.gz::https://github.com/SXP-Simon/Panache/releases/download/v${pkgver}/Flutter-Panache-${pkgver}-linux-x64.tar.gz"
        'panache.desktop')
sha256sums=('0aa78fc338cc5ff1402d8529d8e6b447f2430c58959ec9b10d1fba73b5819298'
            '41af891b793dc4f8db4a230b6097984f60a915e7cac2b467933c06b91f13ffa3')
options=('!strip' '!debug')

package() {
  # Install the upstream bundle under /opt/panache
  install -d "${pkgdir}/opt"
  cp -r "${srcdir}/Panache" "${pkgdir}/opt/panache"

  # Desktop entry (file, not directory)
  install -Dm644 "${srcdir}/panache.desktop" \
    "${pkgdir}/usr/share/applications/panache.desktop"

  # Icon shipped inside the upstream bundle
  install -Dm644 "${srcdir}/Panache/data/flutter_assets/assets/branding/panache.png" \
    "${pkgdir}/usr/share/icons/hicolor/512x512/apps/panache.png"

}
