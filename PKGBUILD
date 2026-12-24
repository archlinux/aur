# Maintainer: yegetables <yegetables@gmail.com>

pkgname=ego-lite-bin
pkgver=0.6.6.20
pkgrel=1
pkgdesc="The fastest browser for AI agents to run web automation"
arch=('x86_64')
url="https://lite.ego.app/"
license=('LicenseRef-proprietary')
provides=('ego-lite')
conflicts=('ego-lite')
depends=(
  'alsa-lib'
  'at-spi2-core'
  'ca-certificates'
  'cairo'
  'curl'
  'dbus'
  'expat'
  'glib2'
  'glibc'
  'gtk3'
  'libcups'
  'libgcc'
  'libx11'
  'libxcb'
  'libxcomposite'
  'libxdamage'
  'libxext'
  'libxfixes'
  'libxkbcommon'
  'libxrandr'
  'mesa'
  'nodejs'
  'nspr'
  'nss'
  'pango'
  'systemd-libs'
  'ttf-liberation'
  'xdg-utils'
)
optdepends=(
  'qt6-base: Qt6 file dialog shim'
  'qt5-base: Qt5 file dialog shim'
)
options=('!strip' '!debug' '!lto' '!emptydirs')
_drive_id=1pPHaSjE_oBheY9brM7azxIC8boeFbkje
source=("ego-lite-stable-${pkgver}-1.${CARCH}.rpm::https://drive.usercontent.google.com/download?id=${_drive_id}&export=download&confirm=t")
sha256sums=('46adf7eccbb155c718f5c4da1ea2d66913ed413011565139af7601af5d79d0b0')

package() {
  bsdtar -xf "${srcdir}/ego-lite-stable-${pkgver}-1.${CARCH}.rpm" -C "${pkgdir}"

  # Drop RPM-specific repository, cron, systemd and AppArmor integration.
  rm -rf "${pkgdir}/etc" \
    "${pkgdir}"/usr/lib/systemd/system/ego-lite-repo.* \
    "${pkgdir}"/opt/citrolabs/ego-lite/{apparmor.d,cron,default-app-block}

  # RPM %post uses update-alternatives and xdg-icon-resource; package the
  # equivalents directly so pacman owns every path.
  ln -s /opt/citrolabs/ego-lite/ego-browser "${pkgdir}/usr/bin/ego-browser"
  ln -s /opt/citrolabs/ego-lite/ego-browser-mcp "${pkgdir}/usr/bin/ego-browser-mcp"

  local size
  for size in 16 24 32 48 64 128 256; do
    install -Dm644 "${pkgdir}/opt/citrolabs/ego-lite/product_logo_${size}.png" \
      "${pkgdir}/usr/share/icons/hicolor/${size}x${size}/apps/ego-lite.png"
  done

  chmod 0755 "${pkgdir}/opt/citrolabs/ego-lite/chrome-sandbox"

  # Upstream RPM ships no license file; keep the license reference it declares.
  install -d "${pkgdir}/usr/share/licenses/${pkgname}"
  cat > "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE" <<'EOF'
ego lite is proprietary software by Citro Labs Pte. Limited.

License: Multiple, see https://lite.ego.app/
Terms of Service: https://lite.ego.app/terms
EOF
}
