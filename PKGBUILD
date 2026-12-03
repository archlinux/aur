# Maintainer: mapleafgo <mapleafgo at 163 dot com>

pkgname=huncrow
pkgver=0.1.0
pkgrel=2
pkgdesc="A fast, lightweight code editor rendered in native Go, with built-in LSP, Git graph, Markdown preview and terminal"
arch=('x86_64' 'aarch64')
url="https://github.com/Licoy/huncrow"
license=('AGPL-3.0-only')
depends=('gtk3' 'hicolor-icon-theme')
optdepends=('nodejs: language server support')
_install_path="/opt/huncrow"

source=("LICENSE::https://raw.githubusercontent.com/Licoy/huncrow/v${pkgver}/LICENSE"
        huncrow-256x256.png
        huncrow-512x512.png)
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::https://github.com/Licoy/huncrow/releases/download/v${pkgver}/huncrow-${pkgver}-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::https://github.com/Licoy/huncrow/releases/download/v${pkgver}/huncrow-${pkgver}-linux-arm64.tar.gz")

package() {
  install -dm755 "${pkgdir}${_install_path}"

  cp -a huncrow libghostty-vt.so icon.png licenses "${pkgdir}${_install_path}/"

  install -dm755 "${pkgdir}/usr/bin"
  ln -s ../../opt/huncrow/huncrow "${pkgdir}/usr/bin/huncrow"

  install -Dm644 huncrow.desktop "${pkgdir}/usr/share/applications/huncrow.desktop"
  install -Dm644 huncrow.xml "${pkgdir}/usr/share/mime/packages/huncrow.xml"
  install -Dm644 huncrow-256x256.png "${pkgdir}/usr/share/icons/hicolor/256x256/apps/huncrow.png"
  install -Dm644 huncrow-512x512.png "${pkgdir}/usr/share/icons/hicolor/512x512/apps/huncrow.png"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

sha256sums=('8486a10c4393cee1c25392769ddd3b2d6c242d6ec7928e1414efff7dfb2f07ef'
            '8e19fc3994102564f6c4a2e208fc91e95466c1e48bf1b6bdc013bab0aff89a70'
            'f38134c91298d756061ef81d554d08287b526992d8a22091589cc18868eea1ec')
sha256sums_x86_64=('c72dc31b367e8f312768938d50284ba709af775ac9f7901baec63719bac1ce5e')
sha256sums_aarch64=('bc5239bb4919a41fa93958a1f76a8ff3559f05c3d2f3f8d9876e903ed0ec0735')
