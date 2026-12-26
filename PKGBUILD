# Maintainer: Alejandro Blanco <alejandro.b.e@gmail.com>
# Contributor: Attila Simon <atsitimolan@murena.io>
pkgname=digistorage-es-bin
pkgver=decf8db
pkgrel=1
pkgdesc="Digi Storage Desktop Client - Cloud storage client for Digi Spain"
arch=('x86_64')
url="https://digistorage.es"
depends=('gvfs')
license=('custom')
options=(!strip)
source=("digistorage-es-${pkgver}-linux-x86_64.tar.gz::https://digistorage.es/dl/apps/linux64"
        "digistorage-es.desktop")
sha256sums=('f887d9aaaa0407778fea0159cb38c980e54e25c5c1c6d59bd850ab72daaf24bd'
            'df37436e720cac57c11b4f379cb4a32a96a46073fbb21f306ac67402fa48227b')

prepare() {
  cd "${srcdir}"
  tar -xf "digistorage-es-${pkgver}-linux-x86_64.tar.gz"
  cd "digistorage-es"
  rm -f "Install.desktop" "installer.sh"
}

package() {
  install -Dm644 "${srcdir}/digistorage-es.desktop" "${pkgdir}/usr/share/applications/digistorage-es.desktop"

  cd "${srcdir}/digistorage-es"

  install -dm755 "${pkgdir}/opt"
  cp -r . "${pkgdir}/opt/digistorage-es"

  install -d "${pkgdir}/usr/share/icons/hicolor/64x64/apps"
  ln -s "/opt/digistorage-es/icon.png" "${pkgdir}/usr/share/icons/hicolor/64x64/apps/digistorage-es.png"

  install -d "${pkgdir}/usr/bin"
  ln -s "/opt/digistorage-es/storagegui" "${pkgdir}/usr/bin/digistorage-es"
}
