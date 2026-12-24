# Maintainer: agony <27015 at riseup dot net>

pkgname=jsign
pkgver=7.7
pkgrel=1
pkgdesc='Code signing for Windows executables, Microsoft Installers and scripts'
arch=('any')
url='https://github.com/ebourg/jsign'
license=('Apache-2.0')
depends=('bash' 'java-runtime-headless>=8')
optdepends=('opensc: OPENSC and NITROKEY keystores'
            'pcsclite: PIV, OPENPGP and CRYPTOCERTUM smart cards'
            'yubico-piv-tool: YUBIKEY keystore')
makedepends=('java-environment=25' 'maven')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('dcab1bde37d95490a3fa46bdc5f237c072edf15c5b10550fbd7077a22830ed3a')

_java_env() {
  export JAVA_HOME=/usr/lib/jvm/java-25-openjdk
  export PATH="${JAVA_HOME}/bin:${PATH}"
}

build() {
  cd "${pkgname}-${pkgver}"
  _java_env
  mvn -B -Dmaven.repo.local="${srcdir}/m2" -DskipTests -Dmaven.javadoc.skip=true -pl jsign -am clean package
}

check() {
  cd "${pkgname}-${pkgver}"
  _java_env
  # Upstream tests contact live timestamp servers
  local jsign=(java --sun-misc-unsafe-memory-access=allow -jar "jsign/target/jsign-${pkgver}.jar")
  [[ "$("${jsign[@]}" --version)" == "Jsign ${pkgver}" ]]
  printf 'Write-Output "Hello, demo"\n' > "${srcdir}/demo.ps1"
  [[ "$("${jsign[@]}" \
    --keyfile jsign-core/src/test/resources/keystores/privatekey.pkcs8.pem \
    --certfile jsign-core/src/test/resources/keystores/jsign-test-certificate-full-chain.spc \
    "${srcdir}/demo.ps1")" == "Adding Authenticode signature to ${srcdir}/demo.ps1" ]]
  grep -q '^# SIG # Begin signature block' "${srcdir}/demo.ps1"
}

package() {
  cd "${pkgname}-${pkgver}/jsign/target"
  install -Dm644 "jsign-${pkgver}.jar" -t "${pkgdir}/usr/share/jsign"
  install -Dm755 deb/data/usr/share/jsign/jsign.sh -t "${pkgdir}/usr/share/jsign"
  install -Dm644 deb/data/usr/share/man/man1/jsign.1 -t "${pkgdir}/usr/share/man/man1"
  install -Dm644 deb/data/usr/share/bash-completion/completions/jsign -t "${pkgdir}/usr/share/bash-completion/completions"
  install -d "${pkgdir}/usr/bin"
  ln -s /usr/share/jsign/jsign.sh "${pkgdir}/usr/bin/jsign"
}
