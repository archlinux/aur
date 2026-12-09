# Maintainer: Josef Vybíhal <josef.vybihal@gmail.com>
# If you think this package is shit, contact me with patch
# shellcheck disable=SC2164,SC2154,SC2148,SC2034

pkgname=keystore-explorer-git
pkgver=5.7.1.r5.g35c09746
pkgrel=1
pkgdesc="KeyStore Explorer is a free GUI replacement for the Java command-line utilities keytool and jarsigner."
_pkgname=${pkgname%-git}
_short_pkgname=kse
_short_pkgver=5.7.1
arch=('any')
url="https://keystore-explorer.org/"
license=('GPL-3.0')
depends=('java-runtime>=17' 'bash' 'desktop-file-utils')
makedepends=('java-environment>=17' 'gradle>=9' 'unzip' 'git' 'iproute2')
conflicts=('keystore-explorer' 'keystore-explorer-bin')
provides=('keystore-explorer')
source=("${_pkgname}::git+https://github.com/kaikramer/keystore-explorer.git")
sha256sums=('SKIP')

pkgver() {
  cd "${_pkgname}"
  git describe --long --tags | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
  cd "${_pkgname}/${_short_pkgname}"

  # get current version from source
  _v=$(grep 'KSE.Version' "src/main/resources/org/${_short_pkgname}/version.properties" | sed 's/KSE.Version=//')
  export _current_short_pkgver=${_v:-$_short_pkgver}

  # Match Gradle's bind address to the kernel's loopback source IP (fixes worker
  # daemon rejections when a non-127.0.0.1 address is primary on lo)
  : "${GRADLE_DAEMON_BIND_ADDRESS:=$(ip -4 route get 127.0.0.1 2>/dev/null | awk '{for(i=1;i<=NF;i++) if($i=="src") {print $(i+1); exit}}')}"
  export GRADLE_DAEMON_BIND_ADDRESS="${GRADLE_DAEMON_BIND_ADDRESS:-127.0.0.1}"

  # build it
  GRADLE_OPTS="-XX:MaxMetaspaceSize=384m -XX:+HeapDumpOnOutOfMemoryError -Xms256m -Xmx512m" \
    gradle --no-daemon clean build

  # extract freshly built dist file
  cd "${srcdir}"
  unzip -o "${_pkgname}/${_short_pkgname}/build/distributions/${_short_pkgname}-${_current_short_pkgver}.zip"
}

package() {
  if [[ -z "${_current_short_pkgver:-}" ]]; then
    _v=$(grep 'KSE.Version' "${srcdir}/${_pkgname}/${_short_pkgname}/src/main/resources/org/${_short_pkgname}/version.properties" | sed 's/KSE.Version=//')
    _current_short_pkgver=${_v:-$_short_pkgver}
  fi

  cd "${_short_pkgname}-${_current_short_pkgver}"

  # create dir structure in pkgdir
  install -d "${pkgdir}/usr/bin"
  install -d "${pkgdir}/opt/${_pkgname}/bin"
  install -d "${pkgdir}/opt/${_pkgname}/licenses"
  install -d "${pkgdir}/opt/${_pkgname}/lib"

  # copy app files
  install -D -m755 bin/kse "${pkgdir}/opt/${_pkgname}/bin"
  install -D -m644 lib/*.jar "${pkgdir}/opt/${_pkgname}/lib"

  # copy some reading material
  install -D -m644 "${srcdir}/${_pkgname}/${_short_pkgname}/res/readme.txt" "${pkgdir}/opt/${_pkgname}"
  install -D -m644 "${srcdir}/${_pkgname}/${_short_pkgname}/licenses/"*.txt "${pkgdir}/opt/${_pkgname}/licenses"

  # install desktop file to system
  install -D -m644 "${srcdir}/${_pkgname}/${_short_pkgname}/res/kse.desktop" "${pkgdir}/usr/share/applications/kse.desktop"

  # generate icons
  for i in 16 32 48 128 256 512; do
    install -Dm644 "${srcdir}/${_pkgname}/${_short_pkgname}/icons/kse_${i}.png" \
      "${pkgdir}/usr/share/icons/hicolor/${i}x${i}/apps/kse.png"
  done

  # provide 'kse' command
  ln -sf "/opt/${_pkgname}/bin/${_short_pkgname}" "${pkgdir}/usr/bin/${_short_pkgname}"

}
