# Maintainer: WeeXnes <weexnes@weexnes.dev>
# Source of truth for the AUR package; CI copies this folder into the AUR repo on every release.

pkgname=controlcenter
pkgver=3.5.3
pkgrel=1
pkgdesc="ControlCenter: self-hosted control panel for Linux servers and KVM hosts"
arch=('any')
url="https://code.weexnes.dev/ControlCenter"
license=('GPL3')
depends=('nodejs>=22.13' 'openssl')
optdepends=('controlcenter-daemon: manage this server itself (VMs, services, storage); joins the panel automatically')
makedepends=('npm')
provides=('controlcenter')
conflicts=('controlcenter-git')
options=('!strip')
install=controlcenter.install
source=("${pkgname}-${pkgver}.tar.gz::https://code.weexnes.dev/~downloads/projects/73/archives?revision=${pkgver}&format=tgz"
        "controlcenter.service")
sha256sums=('SKIP'
            'SKIP')

build() {
  cd "$srcdir"
  npm install
  npm run build
  npm prune --omit=dev
}

package() {
  install -d "$pkgdir/opt/controlcenter"
  cp -r "$srcdir/.output/"* "$pkgdir/opt/controlcenter/"

  # Replace the symlinked node_modules with the real production node_modules
  rm -rf "$pkgdir/opt/controlcenter/server/node_modules"
  cp -r "$srcdir/node_modules" "$pkgdir/opt/controlcenter/server/"

  install -Dm644 "$srcdir/controlcenter.service" "$pkgdir/usr/lib/systemd/system/controlcenter.service"
}
