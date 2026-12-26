# Maintainer: MatricalDefunkt <dev <at> matricaldefunkt <dot> me>
#
# This PKGBUILD downloads and installs PraxisLIVE from the official installers at
# https://github.com/codelerity/praxislive-installers

pkgname=praxis-live-bin
pkgver=6.8.0
pkgrel=1
_build=1   # upstream installer build (release tag suffix)
_debrel=1  # revision in the upstream .deb filename
pkgdesc="Hybrid visual IDE for live programming"
arch=('x86_64')
url='https://www.praxislive.org/'
license=('GPL3')
depends=('java-environment>=21' 'glibc' 'gcc-libs')
optdepends=('jack: for JACK audio support'
            'pipewire-jack: alternative JACK implementation')
options=('!strip')
install=praxis-live-bin.install
source=("https://github.com/codelerity/praxislive-installers/releases/download/v${pkgver}-build${_build}/praxislive_${pkgver}-${_debrel}_amd64.deb")
sha256sums=('ef6d82a7fd2a4c5f8ccdf0a5b914957cde59df0d414cbdfac144aca5aac7c163')

package() {
  cd "${srcdir}"

  # Extract data from deb package
  bsdtar -xf data.tar.xz -C "${pkgdir}"

  # Fix permissions
  find "${pkgdir}" -type d -exec chmod 755 {} \;
  find "${pkgdir}" -type f -exec chmod 644 {} \;

  # Make executables executable in all bin directories
  find "${pkgdir}" -type f -path "*/bin/*" -exec chmod 755 {} \;
  
  # Ensure all .sh files are executable
  find "${pkgdir}" -type f -name "*.sh" -exec chmod 755 {} \;

  # Fix any symlinks or scripts in /usr/bin
  if [ -d "${pkgdir}/usr/bin" ]; then
    chmod 755 "${pkgdir}/usr/bin/"* 2>/dev/null || true
  fi

  # Remove the bundled JDK (incompatible with Arch Linux)
  # The bundled JDK cannot spawn processes due to glibc incompatibility
  rm -rf "${pkgdir}/usr/lib/praxislive/jdk"

  # Configure to use system Java instead of bundled JDK
  # Comment out the jdkhome setting in praxislive.conf
  sed -i 's/^jdkhome=/#jdkhome=/' "${pkgdir}/usr/lib/praxislive/etc/praxislive.conf"

  # Install license if it exists in the package
  if [ -f "${pkgdir}/usr/lib/praxislive/LICENSE" ]; then
    install -Dm 0644 "${pkgdir}/usr/lib/praxislive/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  fi
}
