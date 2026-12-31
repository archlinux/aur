# Maintainer: Ada <ada@timfalken.com>
# CI (desktop/packaging/aur/publish.sh) zet pkgver, _tag en sha256sums.
pkgname=kluis-bin
pkgver=0.2.4
pkgrel=1
_tag=v0.2.4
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
sha256sums=('d2b50caff10bfd4ccb7ad092dea57d155904f18bea45c9b1ff9e044d1d9c1632')

package() {
  cp -a "$srcdir/usr" "$pkgdir/"
  chmod 755 "$pkgdir/usr/bin/kluis"
  if [ -x "$pkgdir/usr/lib/kluis/kluis-uhid" ]; then
    chmod 755 "$pkgdir/usr/lib/kluis/kluis-uhid"
  fi
}
