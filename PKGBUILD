# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>
# Contributor: Jonian Guveli <jonian@hardpixel.eu>
# Contributor: Giusy Digital <kurmikon@libero.it>

_pkgauthor=pulsar-edit
_pkgname=pulsar
pkgname=${_pkgname}-bin
pkgver=1.133.1
pkgrel=1
pkgdesc="A community-led hyper-hackable text editor, built on electron"

arch=("x86_64")
license=("MIT")
url="https://github.com/${_pkgauthor}/${_pkgname}"

provides=("${_pkgname}")
conflicts=("${pkgname%-bin}")

depends=('glibc' 'libgcc' 'libstdc++' 'glib2' 'bash' 'python' 'at-spi2-core' 'libx11' 'gyp' 'python-packaging' 'wayland' 'libxext' 'perl' 'libdrm' 'libxdamage' 'gtk3' 'python-typing_extensions' 'libsecret' 'pango' 'zlib' 'dbus' 'libxcb' 'libxkbfile' 'libxcomposite' 'libxfixes' 'libxkbcommon' 'libxrandr' 'nss' 'curl' 'cairo' 'mesa' 'libcups' 'nspr' 'expat' 'nodejs' 'alsa-lib' 'ripgrep' 'ctags' 'git' 'hunspell' 'hicolor-icon-theme')

source=("${_pkgname}-${pkgver}.deb::${url}/releases/download/v${pkgver}/Linux.${_pkgname}_${pkgver}_amd64.deb")
sha256sums=('9519edd53ded14eb82ad74505fa01490704ff0d6def32ff1f439ebfe76464444')


prepare() {
  bsdtar xf data.tar.xz
}

package() {
  mv opt "${pkgdir}/"
  mv usr "${pkgdir}/"

  # Cleanup specs. Remove if implemented upstream
  find "${pkgdir}/opt/Pulsar/resources/app/ppm" -type d -name "spec" -exec rm -rf {} +
  find "${pkgdir}/opt/Pulsar/resources/app.asar.unpacked" -type d -name "spec" -exec rm -rf {} +

  install -Dm644 "${pkgdir}/opt/Pulsar/resources/${_pkgname}.svg" -t "${pkgdir}/usr/share/icons/hicolor/scalable/apps/"

  chmod +x "${pkgdir}/opt/Pulsar/resources/${_pkgname}.sh"

  install -Dm755 -d "${pkgdir}/usr/bin"
  ln -sf "/opt/Pulsar/resources/${_pkgname}.sh" "${pkgdir}/usr/bin/${_pkgname}"

  install -Dm755 -d "${pkgdir}/usr/share/licenses/${pkgname}/"
  ln -sf "opt/Pulsar/resources/LICENSE.md" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

  rm -rf "${pkgdir}/usr/share/doc/${_pkgname}/"
}
