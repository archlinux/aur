# Maintainer: WeeXnes <weexnes@weexnes.dev>
# Source of truth for the AUR package; CI copies this folder into the AUR repo on every release.

pkgname=monarch-panel
pkgver=4.3.1
pkgrel=1
pkgdesc="Monarch panel: control panel for Monarch KVM hosts and any Linux server (formerly ControlCenter)"
arch=('any')
url="https://code.weexnes.dev/monarch/panel"
license=('GPL3')
depends=('nodejs>=22.13' 'openssl')
optdepends=('monarch-daemon: manage this server itself (VMs, services, storage); joins the panel automatically')
makedepends=('npm' 'git')
provides=('monarch-panel' 'controlcenter')
replaces=('controlcenter')
conflicts=('controlcenter' 'controlcenter-git')
options=('!strip')
install=monarch-panel.install
source=("monarch-panel::git+https://code.weexnes.dev/monarch/panel.git#tag=${pkgver}"
        "monarch-panel.service")
sha256sums=('SKIP'
            'SKIP')

build() {
  cd "$srcdir/monarch-panel"
  npm install
  npm run build
  npm prune --omit=dev
  # Nuxt's build cache isn't needed at runtime (and records $srcdir paths).
  rm -rf node_modules/.cache
}

package() {
  install -d "$pkgdir/opt/monarch-panel"
  cp -r "$srcdir/monarch-panel/.output/"* "$pkgdir/opt/monarch-panel/"

  # Replace the symlinked node_modules with the real production node_modules
  rm -rf "$pkgdir/opt/monarch-panel/server/node_modules"
  cp -r "$srcdir/monarch-panel/node_modules" "$pkgdir/opt/monarch-panel/server/"

  install -Dm644 "$srcdir/monarch-panel.service" "$pkgdir/usr/lib/systemd/system/monarch-panel.service"
}
