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
            'e8788bf1759929b54fb8847720ff323ab588351311b13a41167317e7b18b6815')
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

  # Launcher: the bundle has no embedded RUNPATH, so point the loader at its
  # own lib/ dir and run with the bundle root as the working directory.
  install -d "${pkgdir}/usr/bin"
  cat > "${pkgdir}/usr/bin/panache" <<'EOF'
#!/bin/sh
cd /opt/panache || exit 1
export LD_LIBRARY_PATH="/opt/panache/lib${LD_LIBRARY_PATH:+:${LD_LIBRARY_PATH}}"
exec /opt/panache/handwriting_app "$@"
EOF
  chmod 755 "${pkgdir}/usr/bin/panache"
}
