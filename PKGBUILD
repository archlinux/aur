# Maintainer: MCore Contributors
pkgname=mcore-bin
pkgver=0.1.0
pkgrel=1
pkgdesc='MCore — Lightweight GTK4/Libadwaita hardware control and installer assistant for MSI laptops (msi-ec)'
arch=('x86_64')
url='https://github.com/MerlinHermes04/MCore'
license=('MIT')
depends=('gtk4' 'libadwaita' 'polkit')
optdepends=(
  'dkms: install msi-ec kernel module via DKMS'
  'git: clone msi-ec source repository'
)
provides=('mcore')
conflicts=('mcore')
source=("https://github.com/MerlinHermes04/MCore/releases/download/v0.1.0/mcore-v0.1.0-x86_64-linux.tar.gz")
sha256sums=('1edaeabd211bb587ac717e9f0e7502e67527682eca899415a62aecbf9fee8951')

package() {
  cd "${srcdir}/mcore-v0.1.0-x86_64-linux"
  install -Dm755 mcore "${pkgdir}/usr/bin/mcore"
  install -Dm644 io.github.dango_docs.MCore.desktop "${pkgdir}/usr/share/applications/io.github.dango_docs.MCore.desktop"
  install -Dm644 io.github.dango_docs.MCore.svg "${pkgdir}/usr/share/icons/hicolor/scalable/apps/io.github.dango_docs.MCore.svg"
  install -Dm644 README.md "${pkgdir}/usr/share/doc/mcore/README.md"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
