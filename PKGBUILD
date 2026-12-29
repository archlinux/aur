# Maintainer: Rongbo Wu <wurongbo2012@hotmail.com>
# Contributor: Adam Brenner <adam@aeb.io>

pkgname=pulsar
pkgver=5.0.2
pkgrel=1
pkgdesc='Distributed pub-sub messaging system'
arch=('x86_64' 'aarch64')
url='https://github.com/apache/pulsar'
license=('Apache-2.0')
provides=('pulsar-shell')
makedepends=('java-environment=21'
)
depends=('java-runtime=21' 'python')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/apache/${pkgname}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('1fcdd16f314f3ed1b970da02a411caa89b4984666f797f7026bb5dab10b47a81')

build() {
    cd ${pkgname}-${pkgver}
    ./gradlew assemble
}

check(){
    cd ${pkgname}-${pkgver}
    ./gradlew sanityCheck  
}

package() {
  cd ${pkgname}-${pkgver}/distribution
  install -d ${pkgdir}/opt/${pkgname}/
  install -dm777 ${pkgdir}/opt/${pkgname}/logs
  cp -r licenses/ ${pkgdir}/opt/${pkgname}

  tar -xzf server/build/distributions/apache-${pkgname}-${pkgver}-bin.tar.gz \
    --strip-components=1 -C ${pkgdir}/opt/${pkgname}/
  tar -xzf shell/build/distributions/apache-${pkgname}-shell-${pkgver}-bin.tar.gz \
    --strip-components=1 -C ${pkgdir}/opt/${pkgname}/
}
