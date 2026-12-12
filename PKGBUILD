# Maintainer: Praneeth Ashok Kumar <praneethashok14@gmail.com>
pkgname=nexus-widgets
_repo=nexus-widgets
pkgver=1.1.0
pkgrel=1
pkgdesc="KDE Plasma 6 desktop and panel widgets for NEXUS: Nexus Search, Ask AI (with model choice), System Monitor and Clipboard"
arch=('any')
url="https://github.com/praneethashok14/nexus-widgets"
license=('MIT')
depends=('nexus-hub>=1.0.0' 'plasma-workspace' 'libplasma' 'plasma5support' 'kirigami'
         'libksysguard' 'ksystemstats' 'sqlite' 'qt6-tools' 'util-linux')
makedepends=('git')
checkdepends=('jq' 'kpackage' 'qt6-declarative')
source=("$_repo::git+$url.git#tag=v$pkgver")
sha256sums=('SKIP')

check() {
  cd "$_repo"
  sh tests/check.sh
}

package() {
  cd "$_repo"
  for dir in plasmoids/*/; do
    id=$(basename "$dir")
    install -d "$pkgdir/usr/share/plasma/plasmoids/$id"
    cp -r --no-preserve=ownership "$dir". "$pkgdir/usr/share/plasma/plasmoids/$id/"
  done
  find "$pkgdir/usr/share/plasma/plasmoids" -type d -exec chmod 755 {} +
  find "$pkgdir/usr/share/plasma/plasmoids" -type f -exec chmod 644 {} +
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
