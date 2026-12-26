# Maintainer: tee < teeaur at duck dot com >
pkgname=tasks-bin
pkgver=15.15.0
_tag=${pkgver/.0}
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
b2sums_x86_64=('1d11eca6dd7edab61462db6ad134bfa1df2dc022a216dea84919c86b738bf2dd7322e156a1ec9eb5a12359912b998a7e7643ced574f560ecc1b8308967007f5d')
source_x86_64=("https://github.com/tasks/tasks/releases/download/$_tag/tasks-org-$pkgver-linux-amd64.tar.gz")
validpgpkeys=("224FA88A5A19A03B06827A1BF60CE2127D6BBBDE")

package() {
  sed -i "s|/usr/lib/tasksorg-llc/tasks-org||" "tasks-org-$pkgver/share/applications/org.tasks.desktop"
  mv "tasks-org-$pkgver" "$pkgdir/usr"
}
