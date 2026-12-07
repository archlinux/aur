# Maintainer: Martynas Mickevičius <self at 2m dot lt>

pkgname=coursier
pkgver=2.1.27
pkgrel=1
pkgdesc="Pure Scala Artifact Fetching"
# The JVM launcher is architecture-independent, including aarch64.
arch=('any')
url="http://get-coursier.io"
license=('Apache-2.0')
depends=('java-runtime-headless>=17' 'bash')

source=("builder-$pkgver::https://github.com/coursier/coursier/releases/download/v${pkgver}/coursier")
sha256sums=('3ca246c74dd46225cc9c1e708a06a50529aa0b554cd5bff93324bf5e6fe065a6')
noextract=("builder-$pkgver")

build() {
  cd "${srcdir}"
  mkdir -p cache bin
  export COURSIER_CACHE="${srcdir}/cache"
  sh ./builder-$pkgver bootstrap \
    "io.get-coursier:coursier-cli_3:${pkgver}" \
    --no-default \
    -r central \
    -r typesafe:ivy-releases \
    -f -o "bin/coursier" \
    --standalone
}

package() {
  install -D -m755 "${srcdir}/bin/coursier" "${pkgdir}/usr/bin/coursier"
}
