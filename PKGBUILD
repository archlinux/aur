# Maintainer: MLM Games <dev@mlm.games>
pkgname=sages-bin
_pkgname=sages
pkgver=0.3.41
_tag=v0.3.41
pkgrel=1
pkgdesc='Matrix chat client built with Repose'
arch=('x86_64' 'aarch64')
url="https://github.com/mlm-games/sages"
license=('AGPL-3.0-only')
depends=()
provides=(sages)
conflicts=(sages)
options=(!strip)
source_x86_64=("sages-0.3.41-x86_64-unknown-linux-gnu.tar.gz::https://github.com/mlm-games/sages/releases/download/${_tag}/sages-0.3.41-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("sages-0.3.41-aarch64-unknown-linux-gnu.tar.gz::https://github.com/mlm-games/sages/releases/download/${_tag}/sages-0.3.41-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('ad42b840762fa924bde453f2b91fd575cb73f7c4e777ba388664f696724c05b7')
sha256sums_aarch64=('da4ed5532f56a124a3ba23a0e8a21658b683b3c746285e8923de34fc89a25552')
source+=("icon.svg::https://raw.githubusercontent.com/mlm-games/sages/main/packaging/icon.svg")
sha256sums+=('SKIP')

package() {
  local dir
  if [[ "$CARCH" == "x86_64" ]]; then
    dir="${srcdir}/sages-0.3.41-x86_64-unknown-linux-gnu"
  else
    dir="${srcdir}/sages-0.3.41-aarch64-unknown-linux-gnu"
  fi
  install -Dm755 "${dir}/sages" "${pkgdir}/usr/bin/sages"

  install -Dm644 /dev/stdin "${pkgdir}/usr/share/applications/sages.desktop" << DESKTOP_EOF
[Desktop Entry]
Name=Sages
Comment=Matrix chat client
MimeType=x-scheme-handler/matrix;x-scheme-handler/sages;
Exec=sages %U
Icon=sages
Terminal=false
Type=Application
Categories=Network;InstantMessaging;Chat;
Keywords=matrix;chat;messenger;encrypted;e2ee;
StartupNotify=true
StartupWMClass=Sages
DESKTOP_EOF

  install -Dm644 "${srcdir}/icon.svg" "${pkgdir}/usr/share/pixmaps/sages.svg"
  install -Dm644 "${srcdir}/icon.svg" "${pkgdir}/usr/share/icons/hicolor/scalable/apps/sages.svg"
}
