# Maintainer: agony <27015 at riseup dot net>

pkgname=jsign-git
pkgver=r1162.da6e998
pkgrel=1
pkgdesc='Code signing for Windows executables, Microsoft Installers and scripts (git version)'
arch=('any')
url='https://github.com/ebourg/jsign'
license=('Apache-2.0')
depends=('bash' 'java-runtime-headless>=8')
optdepends=('opensc: OPENSC and NITROKEY keystores'
            'pcsclite: PIV, OPENPGP and CRYPTOCERTUM smart cards'
            'yubico-piv-tool: YUBIKEY keystore')
makedepends=('git' 'java-environment=25' 'maven')
provides=('jsign')
conflicts=('jsign')
source=("jsign::git+${url}.git")
sha256sums=('SKIP')

_java_env() {
  export JAVA_HOME=/usr/lib/jvm/java-25-openjdk
  export PATH="${JAVA_HOME}/bin:${PATH}"
}

pkgver() {
  cd jsign
  printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

build() {
  cd jsign
  _java_env
  mvn -B -Dmaven.repo.local="${srcdir}/m2" -DskipTests -Dmaven.javadoc.skip=true -pl jsign -am clean package
}

check() {
  cd jsign
  _java_env
  # Upstream tests contact live timestamp servers
  local jar
  jar="$(grep -o 'jsign-[^/ ]*\.jar' jsign/target/deb/data/usr/share/jsign/jsign.sh)"
  local jsign=(java --sun-misc-unsafe-memory-access=allow -jar "jsign/target/${jar}")
  [[ "$("${jsign[@]}" --version)" == "Jsign ${jar:6:-4}" ]]
  printf 'Write-Output "Hello, demo"\n' > "${srcdir}/demo.ps1"
  [[ "$("${jsign[@]}" \
    --keyfile jsign-core/src/test/resources/keystores/privatekey.pkcs8.pem \
    --certfile jsign-core/src/test/resources/keystores/jsign-test-certificate-full-chain.spc \
    "${srcdir}/demo.ps1")" == "Adding Authenticode signature to ${srcdir}/demo.ps1" ]]
  grep -q '^# SIG # Begin signature block' "${srcdir}/demo.ps1"
}

package() {
  cd jsign/jsign/target
  local jar
  jar="$(grep -o 'jsign-[^/ ]*\.jar' deb/data/usr/share/jsign/jsign.sh)"
  install -Dm644 "${jar}" -t "${pkgdir}/usr/share/jsign"
  install -Dm755 deb/data/usr/share/jsign/jsign.sh -t "${pkgdir}/usr/share/jsign"
  install -Dm644 deb/data/usr/share/man/man1/jsign.1 -t "${pkgdir}/usr/share/man/man1"
  install -Dm644 deb/data/usr/share/bash-completion/completions/jsign -t "${pkgdir}/usr/share/bash-completion/completions"
  install -d "${pkgdir}/usr/bin"
  ln -s /usr/share/jsign/jsign.sh "${pkgdir}/usr/bin/jsign"
}
