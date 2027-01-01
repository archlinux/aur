# Maintainer: MLM Games <dev@mlm.games>
pkgname=sages-bin
_pkgname=sages
pkgver=0.3.34
_tag=v0.3.34
pkgrel=1
pkgdesc='Matrix chat client built with Repose'
arch=('x86_64' 'aarch64')
url="https://github.com/mlm-games/sages"
license=('AGPL-3.0-only')
depends=()
provides=(sages)
conflicts=(sages)
options=(!strip)
source_x86_64=("sages-0.3.34-x86_64-unknown-linux-gnu.tar.gz::https://github.com/mlm-games/sages/releases/download/${_tag}/sages-0.3.34-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("sages-0.3.34-aarch64-unknown-linux-gnu.tar.gz::https://github.com/mlm-games/sages/releases/download/${_tag}/sages-0.3.34-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('0503061723f0af1a4473267def17eab42adf5469156a38d28be1d5f3ad28d0f8')
sha256sums_aarch64=('e15382f7b1ff891ac6939ccbdf7b1cf96dee01c3ebd3df123d037d59e7014c80')
source+=("icon.svg::https://raw.githubusercontent.com/mlm-games/sages/main/packaging/icon.svg")
sha256sums+=('SKIP')

package() {
  local dir
  if [[ "$CARCH" == "x86_64" ]]; then
    dir="${srcdir}/sages-0.3.34-x86_64-unknown-linux-gnu"
  else
    dir="${srcdir}/sages-0.3.34-aarch64-unknown-linux-gnu"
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
