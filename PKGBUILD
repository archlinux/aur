# Maintainer: xxnuo <alexcheery5@gmail.com>

pkgname=lzc-browser
pkgver=1.0.9
pkgrel=1
pkgdesc='LazyCat Browser - Fast, private web browser with LazyCat Cloud integration'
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
conflicts=('lzc-browser-bin')
options=('!strip')
source=(
  'LICENSE'
  'lzc-browser.desktop'
)
source_x86_64=("${pkgname}-${pkgver}-x86_64.zip::https://dl.lazycat.cloud/lzc-browser/releases/release/${pkgver}/linux-x64/lzc-browser-${pkgver}-linux-x64.zip")
source_aarch64=("${pkgname}-${pkgver}-aarch64.zip::https://dl.lazycat.cloud/lzc-browser/releases/release/${pkgver}/linux-arm64/lzc-browser-${pkgver}-linux-arm64.zip")
noextract=(
  "${pkgname}-${pkgver}-x86_64.zip"
  "${pkgname}-${pkgver}-aarch64.zip"
)
sha256sums=(
  '131b13f0d815c084bdcddc90c4678edc8b103b031c08002549da38e6dd82045b'
  '27fd74af84348ee139b1aabdbc49d3d23c131e9134859be7c455837d1770260b'
)
sha256sums_x86_64=('24b729a0c5667fd68ebc88be4e2b05c14fa2b793a1bf900de8f0b4ded28cea8b')
sha256sums_aarch64=('4b94afbd041432c1a59490e4ba5e6f7dba4d0690a94e7e72818cc98e43d98b07')

package() {
  install -dm0755 "${pkgdir}/opt/lazycat.cloud/lzc-browser"
  bsdtar --no-same-owner -xf "${pkgname}-${pkgver}-${CARCH}.zip" -C "${pkgdir}/opt/lazycat.cloud/lzc-browser"

  if [[ -f "${pkgdir}/opt/lazycat.cloud/lzc-browser/LICENSE" ]]; then
    install -Dm0644 "${pkgdir}/opt/lazycat.cloud/lzc-browser/LICENSE" \
      "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.MPL2"
  fi
  install -Dm0644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm0644 LICENSE "${pkgdir}/opt/lazycat.cloud/lzc-browser/LICENSE"

  # Remove standalone self-updater and Debian/Ubuntu packaging helpers on pacman-managed installs.
  rm -rf "${pkgdir}/opt/lazycat.cloud/lzc-browser/"{lzc-updater,cron,apparmor.d,default-app-block}

  find "${pkgdir}/opt/lazycat.cloud/lzc-browser" -type d -exec chmod 0755 {} +
  for exe in lzc-browser lzc-browser-bin chrome_crashpad_handler chrome-management-service; do
    if [[ -f "${pkgdir}/opt/lazycat.cloud/lzc-browser/${exe}" && ! -L "${pkgdir}/opt/lazycat.cloud/lzc-browser/${exe}" ]]; then
      chmod 0755 "${pkgdir}/opt/lazycat.cloud/lzc-browser/${exe}"
    fi
  done
  chmod 4755 "${pkgdir}/opt/lazycat.cloud/lzc-browser/chrome-sandbox"

  install -dm0755 "${pkgdir}/usr/bin"
  ln -s "/opt/lazycat.cloud/lzc-browser/lzc-browser" "${pkgdir}/usr/bin/lzc-browser"

  for size in 16 24 32 48 64 128 256; do
    install -Dm0644 "${pkgdir}/opt/lazycat.cloud/lzc-browser/product_logo_${size}.png" \
      "${pkgdir}/usr/share/icons/hicolor/${size}x${size}/apps/lzc-browser.png"
  done

  install -Dm0644 "lzc-browser.desktop" "${pkgdir}/usr/share/applications/lzc-browser.desktop"
}
