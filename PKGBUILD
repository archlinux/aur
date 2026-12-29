# Maintainer: tee < teeaur at duck dot com >
pkgname=tasks-bin
pkgver=15.16
#_tag=${pkgver/.0}
_tag=${pkgver}.0
pkgrel=1
pkgdesc="Tasks.org: Open Source, Open Protocol, To-Do Lists & Reminders that's Private, Powerful, flexible, Customizable and multilingual, with Multiple sync options"
arch=(x86_64)
url="https://tasks.org"
license=('GPL-3.0-or-later')
depends=(glib2 glibc libgcc libstdc++ hicolor-icon-theme zlib)
provides=('tasks')
conflicts=('tasks')
#source=("https://update.tasks.org/keys.asc")
#b2sums=('SKIP')
b2sums_x86_64=('7b811a56dae2dfc692c9c68659ad85393dc88f42f958a09ea8fe36f6468201e62036ae6c48cc8d429ccb916620b9bec25af20d7b4c5f5277a3de1ff487bd34ca')
#source_x86_64=("https://github.com/tasks/tasks/releases/download/$pkgver/tasks-org-$_tag-linux-amd64.tar.gz")
source_x86_64=("https://github.com/tasks/tasks/releases/download/$pkgver/tasksorg-llc-tasks-org_${_tag}_amd64.deb")
validpgpkeys=("224FA88A5A19A03B06827A1BF60CE2127D6BBBDE")

package() {
  cd "$pkgdir"
  tar -xf "$srcdir"/data.tar.xz
#  sed -i "s|/usr/lib/tasksorg-llc/tasks-org||" "tasks-org-$pkgver/share/applications/org.tasks.desktop"
#  mv "tasks-org-$pkgver" "$pkgdir/usr"
}
