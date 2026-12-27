# Maintainer: alcxyz <alcxyz@users.noreply.github.com>
# Source: https://github.com/alcxyz/DankCalendar/tree/main/aur
# scripts/aur-package.sh fills in pkgver and _commit.
pkgname=dux-shell-plugin-dankcalendar
pkgver=0.8.0
_commit=3e4a507fc1118016b5e2ff7bbef7ef8332e5f5f1
pkgrel=1
pkgdesc='CalDAV and Google calendar plugin for Dux Shell (DMS)'
arch=(x86_64 aarch64)
url=https://github.com/alcxyz/DankCalendar
license=(MIT)
depends=('dux-shell>=2.0.0' glibc libnotify libsecret org.freedesktop.secrets tzdata)
makedepends=(git go python)
install=$pkgname.install
source=("DankCalendar::git+$url.git#commit=$_commit")
# The commit ID already identifies the source.
sha256sums=(SKIP)

build() {
  cd DankCalendar
  export CGO_ENABLED=1
  export CGO_CPPFLAGS="$CPPFLAGS"
  export CGO_CFLAGS="$CFLAGS"
  export CGO_CXXFLAGS="$CXXFLAGS"
  export CGO_LDFLAGS="$LDFLAGS"
  export GOFLAGS='-buildmode=pie -trimpath -mod=readonly -modcacherw'
  rm -rf "$srcdir/stage"
  # Stops unless this commit carries the release tag of its plugin.json version.
  python scripts/package.py --release --output "$srcdir/stage"
}

check() {
  cd DankCalendar
  go test ./...
}

package() {
  install -Dm755 stage/bin/dankcalendar "$pkgdir/usr/bin/dankcalendar"
  # Dux Shell loads system plugins from here.
  install -d "$pkgdir/etc/xdg/quickshell/dms-plugins"
  cp -r --no-preserve=ownership stage/share/dms-plugins/DankCalendar "$pkgdir/etc/xdg/quickshell/dms-plugins/"
  install -Dm644 DankCalendar/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
