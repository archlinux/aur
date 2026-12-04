# Maintainer:  Gonçalo Pereira <goncalo_pereira@outlook.pt>

pkgname=openpnp-git
pkgver=r5155.5bd404cfc7
pkgrel=2
pkgdesc="Open Source SMT Pick and Place Hardware and Software"
arch=('aarch64' 'x86_64')
url='https://openpnp.org/'
license=('GPL3')
depends=('java-runtime>=11')
makedepends=('git' 'maven' 'java-environment>=11')
provides=('openpnp')
conflicts=('openpnp')
source=("${pkgname}::git+https://github.com/openpnp/openpnp.git"
        'OpenPnP' 'OpenPnP.desktop')
sha256sums=('SKIP'
            '2135c968f00dd92373a8f44210571c3e123168a019c65a0627f9c1cb1979d101'
            '2fbdcf9db689c5bafa3f531211c8258f57443da6197c5a18e2384bb85a492cb9')

pkgver() {
  cd "${srcdir}/${pkgname}"
  printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

prepare() {
  cd "${srcdir}/${pkgname}"
  # This obsolete test JVM option was removed in recent OpenJDK releases.
  sed -i 's/ -XX:GCLockerRetryAllocationCount=100//g' pom.xml
}

build() {
  cd "${srcdir}/${pkgname}"
  mvn -B -DskipTests package
}

check() {
  cd "${srcdir}/${pkgname}"
  mvn -B test
}

package() {
  cd "${srcdir}/${pkgname}"
  install -Dm644 target/openpnp-gui-0.0.1-alpha-SNAPSHOT.jar \
    "$pkgdir/usr/share/openpnp/openpnp.jar"
  install -Dm644 VERSION.txt "$pkgdir/usr/share/openpnp/VERSION.txt"
  install -dm755 "$pkgdir/usr/share/openpnp/lib"
  cp -a target/lib/*.jar "$pkgdir/usr/share/openpnp/lib/"
  install -Dm755 "$srcdir/OpenPnP" "$pkgdir/usr/bin/OpenPnP"
  ln -s OpenPnP "$pkgdir/usr/bin/openpnp"
  install -Dm644 "$srcdir/OpenPnP.desktop" \
    "$pkgdir/usr/share/applications/OpenPnP.desktop"
  install -Dm644 src/main/resources/icons/OpenPnP-logo.iconset/icon_128x128.png \
    "$pkgdir/usr/share/icons/hicolor/128x128/apps/OpenPnP.png"
}
