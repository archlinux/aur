# Maintainer: MLM Games <dev@mlm.games>
pkgname=sages-bin
_pkgname=sages
pkgver=0.3.37
_tag=v0.3.37
pkgrel=1
pkgdesc='Matrix chat client built with Repose'
arch=('x86_64' 'aarch64')
url="https://github.com/mlm-games/sages"
license=('AGPL-3.0-only')
depends=()
provides=(sages)
conflicts=(sages)
options=(!strip)
source_x86_64=("sages-0.3.37-x86_64-unknown-linux-gnu.tar.gz::https://github.com/mlm-games/sages/releases/download/${_tag}/sages-0.3.37-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("sages-0.3.37-aarch64-unknown-linux-gnu.tar.gz::https://github.com/mlm-games/sages/releases/download/${_tag}/sages-0.3.37-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('4ad4c53ccf7ae17c6c14e881fbd234ee81c908ca1bfdb1ccdd0aaf1c2849de94')
sha256sums_aarch64=('6d1c08edcd4446f53bc8ecfc4aef9e6cfbf2a4ada0ff5a7388177afe08e66451')
source+=("icon.svg::https://raw.githubusercontent.com/mlm-games/sages/main/packaging/icon.svg")
sha256sums+=('SKIP')

package() {
  local dir
  if [[ "$CARCH" == "x86_64" ]]; then
    dir="${srcdir}/sages-0.3.37-x86_64-unknown-linux-gnu"
  else
    dir="${srcdir}/sages-0.3.37-aarch64-unknown-linux-gnu"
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
