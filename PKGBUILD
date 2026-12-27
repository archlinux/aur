# Maintainer: alcxyz <alcxyz@users.noreply.github.com>
# Source: https://github.com/alcxyz/DankSession/tree/main/aur
# scripts/aur-package.sh fills in pkgver and _commit.
pkgname=dux-shell-plugin-danksession
pkgver=0.4.0
_commit=31114a0ae40a04ff4a100349dc9338cb2177a023
pkgrel=1
pkgdesc='Session restore plugin and service for Dux Shell (DMS) on Hyprland'
arch=(x86_64 aarch64)
url=https://github.com/alcxyz/DankSession
license=(MIT)
depends=('dux-shell>=2.0.0' glibc hyprland 'systemd>=254')
makedepends=(git go python)
install=$pkgname.install
source=("DankSession::git+$url.git#commit=$_commit"
        danksession.service)
# The commit ID already identifies the source.
sha256sums=(SKIP
            8f3c4422467a25af327a40f7304077f33c42adada1a5d64033c514ac43680495)

build() {
  cd DankSession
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
  cd DankSession
  go test ./...
}

package() {
  install -Dm755 stage/bin/danksession "$pkgdir/usr/bin/danksession"
  install -Dm644 danksession.service "$pkgdir/usr/lib/systemd/user/danksession.service"
  # Dux Shell loads system plugins from here.
  install -d "$pkgdir/etc/xdg/quickshell/dms-plugins"
  cp -r --no-preserve=ownership stage/share/dms-plugins/DankSession "$pkgdir/etc/xdg/quickshell/dms-plugins/"
  install -Dm644 DankSession/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
