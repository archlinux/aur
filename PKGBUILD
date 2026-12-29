# Maintainer: Ada <ada@timfalken.com>
# CI (desktop/packaging/aur/publish.sh) zet pkgver, _tag en sha256sums.
pkgname=kluis-bin
pkgver=0.2.1
pkgrel=1
_tag=v0.2.1
pkgdesc='Kluis: wachtwoorden zoeken en kopiëren met je SSH-sleutel (tray-app en CLI)'
arch=('x86_64')
url='https://projects.timfalken.com/kluis'
_repo='https://git.timfalken.com/projects-timfalken-com/kluis'
license=('MIT')
depends=('webkit2gtk-4.1' 'gtk3' 'libayatana-appindicator' 'glibc' 'gcc-libs' 'systemd')
optdepends=('openssh: ssh-agent en sleutels')
install=kluis-bin.install
provides=('kluis')
conflicts=('kluis')
options=('!strip' '!debug')
source=("kluis-${_tag}-x86_64-linux.tar.gz::${_repo}/-/releases/${_tag}/assets/kluis-${_tag}-x86_64-linux.tar.gz")
sha256sums=('d24dade21d6307dbfabf08ccc6d7f74d1af8c0cb1f64dca6a0f17c1c9cfcf1bf')

package() {
  cp -a "$srcdir/usr" "$pkgdir/"
  chmod 755 "$pkgdir/usr/bin/kluis"
  if [ -x "$pkgdir/usr/lib/kluis/kluis-uhid" ]; then
    chmod 755 "$pkgdir/usr/lib/kluis/kluis-uhid"
  fi
}
