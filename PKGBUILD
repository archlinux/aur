# Maintainer: Kiri <kiri@vern.cc>
# Contributor: Guoyi Zhang <myname@malacology.net>
# Contributor: Henrik Grimler <henrik@grimler.se>
# Contributor: Pelle Windestam <pelle@windestam.se>
# Contributor: Felix Golatofski <contact@xdfr.de>
# Contributor: Butui Hu <hot123tea123@gmal.com>
# Contributor: Sebastiaan Lokhorst <sebastiaanlokhorst@gmail.com>

pkgname=imagej2
pkgver=2.18.0
# _pkgver=${pkgver//_/-}
pkgrel=2
pkgdesc='Open scientific N-dimensional image processing
         https://doi.org/10.1186/s12859-017-1934-z'
arch=('any')
url='https://imagej.net'
license=('BSD-2-Clause')
depends=(
  'java-runtime>=11'
  'sh'
  'hicolor-icon-theme'
)
makedepends=(
  'gendesk'
  'java-environment>=11'
  'maven'
)

source=("${pkgname}-${pkgver}.tar.gz::https://github.com/imagej/imagej2/archive/refs/tags/imagej-${pkgver}.tar.gz")
sha256sums=('35e88d1a9f25add3bcd9ea2c5fcb1da61a72a6903c226f4b74724867fe51c469')

prepare() {
  cd "${srcdir}"
  echo 'Creating desktop file'
  gendesk -f -n --pkgname "${pkgname}" \
    --pkgdesc "Open scientific N-dimensional image processing" \
    --categories=Science \
    --icon "${pkgname}" \
    --exec "${pkgname} %f"

  echo 'Creating launcher file'
  cat > "${pkgname}.sh" << EOF
#!/usr/bin/env sh
java_opts="-Dimagej.dir=/usr/share/${pkgname} -Dimagej.updater.disableAutocheck=true --add-opens=java.base/java.lang=ALL-UNNAMED"
for patcher in /usr/share/java/${pkgname}/ij1-patcher-*.jar; do
  if [ -f "\$patcher" ]; then
    java_opts="\$java_opts -javaagent:\${patcher}=init"
    break
  fi
done
exec java \$java_opts \\
  -cp "/usr/share/java/${pkgname}/*" \\
  net.imagej.Main "\$@"
EOF
}

build() {
  cd "${srcdir}/${pkgname}-imagej-${pkgver}"

  local _m2_repo="${srcdir}/.m2"
  # With -Dmaven.install.skip=true we prevent dependencies being
  # installed to ~/.m2/
  mvn -Dmaven.repo.local="${_m2_repo}" \
    clean \
    package \
    dependency:copy-dependencies \
    -DincludeScope=runtime \
    -Dmaven.test.skip=true \
    -Dmaven.install.skip=true

  mvn -Dmaven.repo.local="${_m2_repo}" \
    dependency:copy \
    -Dartifact=org.openjdk.nashorn:nashorn-core:15.7 \
    -DoutputDirectory=target/dependency
}

package() {
  cd "${srcdir}"
  install -Dm755 "${pkgname}.sh" \
                 "${pkgdir}/usr/bin/${pkgname}"
  install -Dm644 "${pkgname}.desktop" \
                 "${pkgdir}/usr/share/applications/${pkgname}.desktop"

  cd "${srcdir}/${pkgname}-imagej-${pkgver}"
  install -Dm644 target/"imagej-${pkgver}.jar" \
                 target/dependency/*.jar \
              -t "${pkgdir}/usr/share/java/${pkgname}"
  install -Dm644 about/* \
              -t "${pkgdir}/usr/share/${pkgname}/about"
  install -Dm644 "LICENSE.txt" \
              -t "${pkgdir}/usr/share/licenses/${pkgname}"

  cd "${srcdir}/${pkgname}-imagej-${pkgver}/logo"
  local r
  for r in 16 32 64 128 256; do
    install -Dm644 "${r}x${r}-shadow.png" \
                   "${pkgdir}/usr/share/icons/hicolor/${r}x${r}/apps/${pkgname}.png"
  done
  install -Dm644 "imagej2.ico" \
                 "${pkgdir}/usr/share/icons/${pkgname}.ico"

  install -d "${pkgdir}/usr/share/${pkgname}/jars"
  ln -sr "${pkgdir}/usr/share/java/${pkgname}"/* \
         "${pkgdir}/usr/share/${pkgname}/jars"
}
