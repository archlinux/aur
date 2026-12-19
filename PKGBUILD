# Maintainer: D. Can Celasun <can[at]dcc[dot]im>
pkgname=commafeed
pkgver=8.0.0
pkgrel=3
pkgdesc="Google Reader inspired self-hosted personal RSS reader (native standalone version)"
url="https://github.com/Athou/commafeed"
arch=('x86_64')
license=('APACHE-2.0')
makedepends=('mandrel-bin')
replaces=('commafeed-h2' 'commafeed-postgresql' 'commafeed-mysql' 'commafeed-mariadb')
conflicts=('commafeed-h2' 'commafeed-postgresql' 'commafeed-mysql' 'commafeed-mariadb')
backup=("etc/${pkgname}/application.properties")
install="${pkgname}.install"
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/Athou/${pkgname}/archive/refs/tags/${pkgver}.tar.gz"
        "${pkgname}.service"
        "sysusers.conf"
        "tmpfiles.conf")
sha256sums=('30d68fb7fbd8cd5af32ebcb7184668470e6b540eb9007fa95a954e86a6506e64'
            'c63a7f5f900c296de2c2773fdac0fc8f444670f232e4b0a845d4702d3be3b40f'
            'a893da22f256b1e696d59ea97158fd0cd29e0a2182037d703f4b0b42b4610ac3'
            'fe2076cd9dde9887f1ce86e613688e186e03d2f10078a6c13408ef64f032177f')

build() {
  cd "${srcdir}"/${pkgname}-${pkgver}
  export JAVA_HOME=/usr/lib/jvm/java-25-mandrel/
  export GRAALVM_HOME=/usr/lib/jvm/java-25-mandrel/
  ./mvnw package -Pnative -DskipTests
}

package() {
  # The config lives in /etc so that etckeeper and friends can track it, and
  # tmpfiles.d links it into the service's $PWD/config. Not QUARKUS_CONFIG_LOCATIONS:
  # since 8.0.0 the database is picked from config sources that are read before
  # those locations, so a datasource url set there is ignored and H2 is used.
  # The ordinal stays pinned at 270: above the built-in defaults (250), below
  # environment variables and -D properties.
  install -dm755 "${pkgdir}"/etc/${pkgname}
  {
    printf '# Do not remove, this keeps the settings below at a higher priority\n'
    printf '# than the built-in defaults, but below environment variables.\n'
    printf 'config_ordinal=270\n\n'
    cat "${srcdir}"/${pkgname}-${pkgver}/commafeed-server/target/quarkus-generated-doc/application.properties
  } > "${pkgdir}"/etc/${pkgname}/application.properties
  # tmpfiles.d hands this to the commafeed group; never world-readable
  chmod 640 "${pkgdir}"/etc/${pkgname}/application.properties

  install -Dm755 "${srcdir}"/${pkgname}-${pkgver}/commafeed-server/target/${pkgname}-${pkgver}-linux-x86_64-runner \
    "${pkgdir}"/usr/bin/${pkgname}

  install -Dm644 "${srcdir}"/sysusers.conf "${pkgdir}"/usr/lib/sysusers.d/${pkgname}.conf
  install -Dm644 "${srcdir}"/tmpfiles.conf "${pkgdir}"/usr/lib/tmpfiles.d/${pkgname}.conf
  install -Dm644 "${srcdir}"/${pkgname}.service "${pkgdir}"/usr/lib/systemd/system/${pkgname}.service
}
