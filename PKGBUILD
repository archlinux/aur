# Maintainer: TheHolyVeil <viewerofall>
#
# Cerberus: the graphical login manager for Theia (PAM authentication, session
# picker, DRM/KMS output), from the prebuilt release binary. It is not enabled
# for you: see the message printed after install.
pkgname=cerberus-login-bin
pkgver=1.0.0
pkgrel=1
pkgdesc='Cerberus login manager for Theia (prebuilt binary)'
arch=('x86_64')
url='https://github.com/Aion-Kosmos/TheiaDE'
license=('GPL-3.0-only')
depends=('fontconfig' 'libinput' 'libxkbcommon' 'mesa' 'pam' 'seatd' 'systemd' 'systemd-libs')
optdepends=(
  'theia-de-bin: the desktop it starts'
  'theia-de-bare-bin: the compositor-only session'
  'gnome-keyring: unlock the keyring with your login password'
)
backup=('etc/pam.d/cerberus')
# The package is named cerberus-login-* because an unrelated AUR package called
# `cerberus` (a minimal text login program) already exists. It also installs
# /usr/bin/cerberus, so the two cannot be installed together. Nothing is
# provided under the plain `cerberus` name: this is not that program.
provides=("cerberus-login=${pkgver}")
conflicts=('cerberus' 'cerberus-login')
install=cerberus-login-bin.install
options=('!strip')
_raw="https://raw.githubusercontent.com/Aion-Kosmos/TheiaDE/v${pkgver}"
source=(
  "${pkgname}-${pkgver}.tar.gz::${url}/releases/download/v${pkgver}/cerberus.tar.gz"
  "${pkgname}-${pkgver}-TRADEMARK.md::${_raw}/TRADEMARK.md"
)
sha256sums=('056e5ff1264542d740c18e6c43b8cce4a57ace9cd8dfea12e3ccb428b943b876'
            'e547920853d2e190e2627e9d622ce5ad8bda50524fecfc670a167b8cf936c5cb')

package() {
  cd cerberus
  install -Dm755 cerberus "${pkgdir}/usr/bin/cerberus"
  install -Dm644 dist/pam.d/cerberus "${pkgdir}/etc/pam.d/cerberus"
  # The shipped unit targets the source-install path; a package lives in /usr/bin.
  sed 's|/usr/local/bin/cerberus|/usr/bin/cerberus|' dist/cerberus.service \
    | install -Dm644 /dev/stdin "${pkgdir}/usr/lib/systemd/system/cerberus.service"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-TRADEMARK.md" \
    "${pkgdir}/usr/share/licenses/${pkgname}/TRADEMARK.md"
}
