# Maintainer: D. Can Celasun <can[at]dcc[dot]im>
pkgname=commafeed
pkgver=8.0.0
pkgrel=1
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
            '2668c71f722cad92fa649f130512ecd980a80767ac2809925002b9251b9d24d3'
            'a893da22f256b1e696d59ea97158fd0cd29e0a2182037d703f4b0b42b4610ac3'
            'b661db668a2455443f9b15cfa275ba12cb2e80f855e0df3975e01264c9bdaf5c')

build() {
  cd "${srcdir}"/${pkgname}-${pkgver}
  export JAVA_HOME=/usr/lib/jvm/java-25-mandrel/
  export GRAALVM_HOME=/usr/lib/jvm/java-25-mandrel/
  ./mvnw package -Pnative -DskipTests
}

package() {
  # The config lives in /etc so that etckeeper and friends can track it, and is
  # pulled in via QUARKUS_CONFIG_LOCATIONS in the service unit. Sources loaded
  # that way inherit the ordinal of whatever set the property (300, for an
  # environment variable), so pin it to 270 instead: above the built-in defaults
  # (250) and $PWD/config (260), below environment variables and -D properties.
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
