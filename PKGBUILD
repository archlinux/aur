# AUR package maintainer: L1oly, Cogfly creator: Nix-main on Github
pkgname=cogfly
pkgver=1.3.0
pkgrel=2
pkgdesc="A cross-platform mod manager for Hollow Knight: Silksong."
arch=(x86_64)
url="https://github.com/Nix-main/Cogfly"
license=('GPL-3.0-only')
depends=('hicolor-icon-theme' 'zenity')
makedepends=('git' 'java-environment=25')
conflicts=('cogfly-bin' 'cogfly-git')
options=(!strip)
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz"
        "fix-cogfly.desktop.diff")
sha256sums=('90992dcab0447fba064f61da02c11b6680ae0ed1f886ba2de2c6c6539c96c79a'
            'd0ac4308c59899dbfed91503bb138c832ccc10cdf1b2dd1745eb1676731125db')

prepare() {
  cd "${srcdir}/Cogfly"
  patch -Np1 -i ../fix-cogfly.desktop.diff
}

build() {
  export JAVA_HOME=/usr/lib/jvm/default
  cd "${srcdir}/Cogfly"
  chmod +x ./gradlew
  ./gradlew clean shadowJar
  mkdir -p out
  "$JAVA_HOME/bin/jpackage" \
            --input build/libs \
            --main-jar Cogfly-${pkgver}.jar \
            --name cogfly \
            --type app-image \
            --icon resources/icons/icon.png \
            --app-version ${pkgver} \
            --dest out
}

package() {
  install -dm755 "${pkgdir}/opt/Cogfly"
  cp -a "Cogfly/out/cogfly/"* "${pkgdir}/opt/Cogfly/"

  install -dm755 "${pkgdir}/usr/bin"
  ln -s "/opt/Cogfly/bin/cogfly" "${pkgdir}/usr/bin/cogfly"

  install -Dm644 ${srcdir}/Cogfly/resources/linux/Cogfly.desktop \
    "${pkgdir}/usr/share/applications/cogfly.desktop"
  install -Dm644 ${srcdir}/Cogfly/resources/icons/icon.png \
    "${pkgdir}/usr/share/icons/hicolor/128x128/apps/cogfly.png"
}
