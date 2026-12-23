# Maintainer: agony <27015 at riseup dot net>

pkgname=paranoia-bin
pkgver=0.11.0
pkgrel=1
pkgdesc='Local-first reverse-engineering tool for PE, ELF and Mach-O (prebuilt)'
arch=('x86_64' 'aarch64')
url='https://github.com/Altumptic/paranoia'
license=('Apache-2.0')
depends=('alsa-lib' 'at-spi2-core' 'cairo' 'dbus' 'expat' 'glib2' 'glibc' 'gtk3'
         'hicolor-icon-theme' 'libcups' 'libgcc' 'libx11' 'libxcb' 'libxcomposite'
         'libxdamage' 'libxext' 'libxfixes' 'libxkbcommon' 'libxrandr' 'mesa' 'nspr'
         'nss' 'pango' 'systemd-libs')
optdepends=('libsecret: keep the assistant API key in the keyring'
            'python: Python scripting in the app and in paranoia script'
            'xdg-utils: open links in the browser')
provides=("paranoia=${pkgver}")
conflicts=('paranoia')
_release="${url}/releases/download/v${pkgver}"
source_x86_64=("${_release}/Paranoia-${pkgver}-linux-amd64.deb"
               "${_release}/paranoia-cli-v${pkgver}-linux-x64.tar.gz")
source_aarch64=("${_release}/Paranoia-${pkgver}-linux-arm64.deb"
                "${_release}/paranoia-cli-v${pkgver}-linux-arm64.tar.gz")
sha256sums_x86_64=('1924449c9c01f4b92c59f432df5943610f8d1745a401b2e63dd0758a909ed5fb'
                   '5a0183c1322e2e1f53624f3c1602e6e0c974cfe9d76f268dfd64249500a1eafa')
sha256sums_aarch64=('02e46f76f0dedde027543f60190214254c25b98513db714e7a8cabcd54c8761c'
                    '2fa0aefc4678587ac513ba03c00ab635c0db487d0f06bda93b75e4a156438e9d')

prepare() {
  bsdtar -xf data.tar.xz
}

package() {
  install -d "${pkgdir}/usr/lib/${pkgname}" "${pkgdir}/usr/bin"
  cp -a opt/Paranoia/. "${pkgdir}/usr/lib/${pkgname}/"
  ln -s "/usr/lib/${pkgname}/paranoia" "${pkgdir}/usr/bin/paranoia-desktop"
  install -Dm755 paranoia-cli-v"${pkgver}"-linux-*/paranoia -t "${pkgdir}/usr/bin"

  sed 's|^Exec=/opt/Paranoia/paranoia|Exec=paranoia-desktop|' usr/share/applications/paranoia.desktop \
    | install -Dm644 /dev/stdin "${pkgdir}/usr/share/applications/paranoia.desktop"
  install -Dm644 usr/share/icons/hicolor/512x512/apps/paranoia.png -t "${pkgdir}/usr/share/icons/hicolor/512x512/apps"
}
