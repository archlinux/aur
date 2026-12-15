# Maintainer: mapleafgo <mapleafgo at 163 dot com>

pkgname=huncrow-bin
pkgver=0.10.1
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
sha256sums_x86_64=('e83180535e59f1630f69c18aaf29cf11a4beb6adb4ba8d0dd29bab9db21dd292')
sha256sums_aarch64=('71d455eebaf2cd64407026a252a65624bc698ec5ee89c3f1a9e3a87f0be6614a')
