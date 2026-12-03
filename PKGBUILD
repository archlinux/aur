# Maintainer: tee < teeaur at duck dot com >
pkgname=tasks-bin
pkgver=15.14.2
_pkgverz=${pkgver/.0}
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
b2sums_x86_64=('6c2b6caf36524e47ed08924c0f2afc6e797794cfe54f099104cf5201129400a70cc3033f2cfe626a28619c95c9c1afe7fc27ce9c9151ccf10b07869ec4f2bc61')
source_x86_64=("https://github.com/tasks/tasks/releases/download/$_pkgverz/tasks-org-$pkgver-linux-amd64.tar.gz")
validpgpkeys=("224FA88A5A19A03B06827A1BF60CE2127D6BBBDE")

package() {
  sed -i "s|/usr/lib/tasksorg-llc/tasks-org||" "tasks-org-$pkgver/share/applications/org.tasks.desktop"
  mv "tasks-org-$pkgver" "$pkgdir/usr"
}
