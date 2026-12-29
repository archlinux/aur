# Maintainer: xxnuo <alexcheery5@gmail.com>

pkgname=lzc-browser-nightly
pkgver=1.0.9
pkgrel=1
pkgdesc='LazyCat Browser (Nightly Channel) - Fast, private web browser with LazyCat Cloud integration'
arch=('x86_64' 'aarch64')
url='https://lazycat.cloud'
license=('LicenseRef-proprietary')
depends=(
  'alsa-lib'
  'gtk3'
  'hicolor-icon-theme'
  'libcups'
  'libxss'
  'nss'
  'ttf-font'
  'xdg-utils'
)
optdepends=(
  'cups: Printer support'
  'libgnome-keyring: Enable GNOME keyring support'
  'libnotify: Native notification support'
  'pipewire: WebRTC desktop sharing under Wayland'
)
conflicts=('lzc-browser-nightly-bin')
options=('!strip')
source=(
  'LICENSE'
  'lzc-browser-nightly.desktop'
)
source_x86_64=("${pkgname}-${pkgver}-x86_64.zip::https://dl.lazycat.cloud/lzc-browser/releases/nightly/${pkgver}/linux-x64/lzc-browser-${pkgver}-nightly-linux-x64.zip")
source_aarch64=("${pkgname}-${pkgver}-aarch64.zip::https://dl.lazycat.cloud/lzc-browser/releases/nightly/${pkgver}/linux-arm64/lzc-browser-${pkgver}-nightly-linux-arm64.zip")
noextract=(
  "${pkgname}-${pkgver}-x86_64.zip"
  "${pkgname}-${pkgver}-aarch64.zip"
)
sha256sums=(
  '131b13f0d815c084bdcddc90c4678edc8b103b031c08002549da38e6dd82045b'
  '92d44601c1b32572b149da2424b24e5b6da1804bcdd596765a5e3aebe454a357'
)
sha256sums_x86_64=('c3cceb1c3f53e586679e7fae9c26a2795e4c1570f72dc6e05035ea0ebbaa092c')
sha256sums_aarch64=('f347bd600c10331440c3d0daf3c3cd80e24a8ad6e43531202e2f43e044dfed7f')

package() {
  install -dm0755 "${pkgdir}/opt/lazycat.cloud/lzc-browser-nightly"
  bsdtar --no-same-owner -xf "${pkgname}-${pkgver}-${CARCH}.zip" -C "${pkgdir}/opt/lazycat.cloud/lzc-browser-nightly"

  if [[ -f "${pkgdir}/opt/lazycat.cloud/lzc-browser-nightly/LICENSE" ]]; then
    install -Dm0644 "${pkgdir}/opt/lazycat.cloud/lzc-browser-nightly/LICENSE" \
      "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.MPL2"
  fi
  install -Dm0644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm0644 LICENSE "${pkgdir}/opt/lazycat.cloud/lzc-browser-nightly/LICENSE"

  # Remove standalone self-updater and Debian/Ubuntu packaging helpers on pacman-managed installs.
  rm -rf "${pkgdir}/opt/lazycat.cloud/lzc-browser-nightly/"{lzc-updater,cron,apparmor.d,default-app-block}

  find "${pkgdir}/opt/lazycat.cloud/lzc-browser-nightly" -type d -exec chmod 0755 {} +
  for exe in lzc-browser-nightly lzc-browser-bin chrome_crashpad_handler chrome-management-service; do
    if [[ -f "${pkgdir}/opt/lazycat.cloud/lzc-browser-nightly/${exe}" && ! -L "${pkgdir}/opt/lazycat.cloud/lzc-browser-nightly/${exe}" ]]; then
      chmod 0755 "${pkgdir}/opt/lazycat.cloud/lzc-browser-nightly/${exe}"
    fi
  done
  chmod 4755 "${pkgdir}/opt/lazycat.cloud/lzc-browser-nightly/chrome-sandbox"

  install -dm0755 "${pkgdir}/usr/bin"
  ln -s "/opt/lazycat.cloud/lzc-browser-nightly/lzc-browser-nightly" "${pkgdir}/usr/bin/lzc-browser-nightly"

  for size in 16 24 32 48 64 128 256; do
    install -Dm0644 "${pkgdir}/opt/lazycat.cloud/lzc-browser-nightly/product_logo_${size}_nightly.png" \
      "${pkgdir}/usr/share/icons/hicolor/${size}x${size}/apps/lzc-browser-nightly.png"
  done

  install -Dm0644 "lzc-browser-nightly.desktop" "${pkgdir}/usr/share/applications/lzc-browser-nightly.desktop"
}
