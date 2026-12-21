# Maintainer: agony <27015 at riseup dot net>

pkgname=paranoia-bin
pkgver=0.10.0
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
sha256sums_x86_64=('041a37a90c43646ce75abd39b6c8082716fbbca3cd024d64eabb83159652894a'
                   '4a88d6b21911b33fd1a7ef8322bd79e345ca7a305b28c8c464ee5cd9b4c83fa1')
sha256sums_aarch64=('1baa741c942f4e71deca591032b58b138206ed66b088afb7db06c86f05f10439'
                    'eab1aa3b58265ddc5719d8757b2ee16614bd17f0d35d1b9cc97ab4ab43aa609b')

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
