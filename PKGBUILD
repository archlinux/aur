# Maintainer: Andres Morey <andres@kubetail.com>

pkgname=kubetail-desktop-bin
pkgver=0.1.0
pkgrel=1
pkgdesc="Desktop app for Kubetail, a real-time logging dashboard for Kubernetes"
arch=('x86_64' 'aarch64')
url="https://github.com/kubetail-org/kubetail"
license=('Apache-2.0' 'LGPL-2.0-or-later' 'GPL-2.0-or-later' 'BSD-3-Clause')
# A library linked by kubetail-desktop, bwrap or pasta, and the tray's
# libayatana-appindicator, which the app loads at run time.
depends=(
  'cairo'
  'dbus'
  'gcc-libs'
  'gdk-pixbuf2'
  'glib2'
  'glibc'
  'gtk3'
  'libayatana-appindicator'
  'libcap'
  'libsoup3'
  'webkit2gtk-4.1'
)
provides=('kubetail-desktop')
conflicts=('kubetail-desktop')
# The release's programs go in as built.
options=('!strip' '!debug')

source_x86_64=("kubetail-desktop-${pkgver}-linux-amd64.deb::https://github.com/kubetail-org/kubetail/releases/download/desktop%2Fv${pkgver}/kubetail-desktop-${pkgver}-linux-amd64.deb")
source_aarch64=("kubetail-desktop-${pkgver}-linux-arm64.deb::https://github.com/kubetail-org/kubetail/releases/download/desktop%2Fv${pkgver}/kubetail-desktop-${pkgver}-linux-arm64.deb")

sha256sums_x86_64=('90a65d7e7e906c064a16b1125e18f6368346aba648ecdf7217b52753f4e9606c')
sha256sums_aarch64=('d27a37ea17066e5563cb874c7bbd2765ddd04d404ca45022197e438b4a489410')

package() {
  bsdtar -xpf "${srcdir}"/data.tar.* -C "${pkgdir}"

  # Arch runs no AppArmor by default and does not restrict unprivileged user
  # namespaces, so nothing loads the .deb's profiles here.
  rm -r "${pkgdir}/usr/lib/kubetail-desktop/apparmor" \
    "${pkgdir}/usr/share/doc/kubetail-desktop/apparmor-LICENSE"
}
