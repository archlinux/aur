# Maintainer: mapleafgo <mapleafgo at 163 dot com>

pkgname=huncrow-bin
pkgver=0.6.0
pkgrel=1
pkgdesc="A fast, lightweight code editor rendered in native Go, with built-in LSP, Git graph, Markdown preview and terminal"
arch=('x86_64' 'aarch64')
url="https://github.com/Licoy/huncrow"
license=('AGPL-3.0-only')
depends=('gtk3')
conflicts=('huncrow')
provides=('huncrow')
options=('!strip' '!debug')
_install_path="/opt/huncrow"

source=("LICENSE::https://raw.githubusercontent.com/Licoy/huncrow/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::https://github.com/Licoy/huncrow/releases/download/v${pkgver}/huncrow-${pkgver}-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::https://github.com/Licoy/huncrow/releases/download/v${pkgver}/huncrow-${pkgver}-linux-arm64.tar.gz")

package() {
  install -dm755 "${pkgdir}${_install_path}"

  cp -a huncrow libghostty-vt.so icon.png licenses "${pkgdir}${_install_path}/"

  install -dm755 "${pkgdir}/usr/bin"
  ln -s ../../opt/huncrow/huncrow "${pkgdir}/usr/bin/huncrow"

  install -Dm644 huncrow.desktop "${pkgdir}/usr/share/applications/huncrow.desktop"
  install -Dm644 huncrow.xml "${pkgdir}/usr/share/mime/packages/huncrow.xml"
  install -Dm644 huncrow.png "${pkgdir}/usr/share/icons/hicolor/512x512/apps/huncrow.png"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

sha256sums=('8486a10c4393cee1c25392769ddd3b2d6c242d6ec7928e1414efff7dfb2f07ef')
sha256sums_x86_64=('1b5107a3b025e815dcf7fec36e5aa044767cedb01b528d745125b4b89062cca3')
sha256sums_aarch64=('19db21de0d2ae87d5f1ad93b7e719d6d6f5675286265910dc0e676f11dfb7d66')
