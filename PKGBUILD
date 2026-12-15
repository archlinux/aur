# Maintainer: mapleafgo <mapleafgo at 163 dot com>

pkgname=sshyard-bin
pkgver=1.13.0
pkgrel=1
pkgdesc="A native desktop SSH / SFTP client with terminals, file management and AI assistance"
arch=('x86_64' 'aarch64')
url="https://github.com/Licoy/sshyard"
license=('AGPL-3.0-only')
depends=('gtk3' 'libsecret')
conflicts=('sshyard')
provides=('sshyard')
options=('!strip' '!debug')
_install_path="/opt/sshyard"

source=("LICENSE::https://raw.githubusercontent.com/Licoy/sshyard/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::https://github.com/Licoy/sshyard/releases/download/v${pkgver}/sshyard-${pkgver}-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::https://github.com/Licoy/sshyard/releases/download/v${pkgver}/sshyard-${pkgver}-linux-arm64.tar.gz")

package() {
  install -dm755 "${pkgdir}${_install_path}"

  cp -a sshyard icon.png licenses "${pkgdir}${_install_path}/"

  install -dm755 "${pkgdir}/usr/bin"
  ln -s ../../opt/sshyard/sshyard "${pkgdir}/usr/bin/sshyard"

  install -Dm644 sshyard.desktop "${pkgdir}/usr/share/applications/sshyard.desktop"
  install -Dm644 sshyard.png "${pkgdir}/usr/share/icons/hicolor/512x512/apps/sshyard.png"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

sha256sums=('8486a10c4393cee1c25392769ddd3b2d6c242d6ec7928e1414efff7dfb2f07ef')
sha256sums_x86_64=('1efff650b4d2738aa5f5e745038b55f8c5030fdd42935dc9878e4ef5bf9d3445')
sha256sums_aarch64=('5fe4b8ce194b6f59b6556384bb4b86667871134c552172c059df06d5d4441d82')
