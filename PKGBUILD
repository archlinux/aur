# Maintainer: Martin Kopecký <kopecky@thekrew.app>
pkgname=spot-git
pkgver=0.16.0.r0.gf896511
pkgrel=1
pkgdesc='TOML+CSS dialog runtime for Wayland (layer-shell overlays), built from git'
arch=('x86_64')
url='https://github.com/KopyTKG/spot'
license=('MIT')
depends=('glibc' 'gtk4' 'gtk4-layer-shell')
optdepends=('wl-clipboard: submit.copy')
makedepends=('git' 'go')
provides=('spot')
conflicts=('spot' 'spot-bin')
source=("$pkgname::git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$pkgname"
  git describe --long --tags --abbrev=7 2>/dev/null | sed 's/^v//; s/\([^-]*-g\)/r\1/; s/-/./g' \
    || printf "0.r%s.g%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

build() {
  cd "$pkgname"
  export CGO_CPPFLAGS="${CPPFLAGS}" CGO_CFLAGS="${CFLAGS}" CGO_CXXFLAGS="${CXXFLAGS}"
  export CGO_LDFLAGS="${LDFLAGS}" GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
  go build -ldflags "-X main.version=$pkgver" -o spot .
  # Static, and so not pie: the mod host's sandbox grants it nothing but itself.
  CGO_ENABLED=0 GOFLAGS="-trimpath -mod=readonly -modcacherw" go build -buildmode=exe -o spot-mod-host ./cmd/spot-mod-host
  CGO_ENABLED=0 GOFLAGS="-trimpath -mod=readonly -modcacherw" go build -buildmode=exe -o spot-approve ./cmd/spot-approve
}

package() {
  cd "$pkgname"
  install -Dm755 spot "$pkgdir/usr/bin/spot"
  install -Dm755 spot-mod-host "$pkgdir/usr/bin/spot-mod-host"
  # Runs as root, through your own /etc/spot/escalate: where spot looks for it.
  install -Dm755 spot-approve "$pkgdir/usr/lib/spot/spot-approve"
  # The password popup of root commands: spot itself, by the name sudo -A
  # runs it as from the escalator (SUDO_ASKPASS, fixed in the script).
  ln -s /usr/bin/spot "$pkgdir/usr/lib/spot/spot-askpass"
  # The launcher's ready-made sources (docs/launcher.md#recipes): configs name them
  # by this path, so they work without being copied onto the PATH.
  [ ! -d examples/sources ] || install -Dm755 -t "$pkgdir/usr/lib/spot/sources" examples/sources/*.sh
  # An example only: installing an escalator is your own act.
  install -Dm755 packaging/escalate.example "$pkgdir/usr/share/spot/escalate.example"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/spot/README.md"
  # examples/ has a demo/ subdirectory, which `install -t ... examples/*` would refuse
  cp -r examples "$pkgdir/usr/share/doc/spot/"
  [ ! -d docs ] || cp -r docs "$pkgdir/usr/share/doc/spot/"   # absent before v0.2.1
  [ ! -d schema ] || { install -d "$pkgdir/usr/share/spot" && cp -r schema "$pkgdir/usr/share/spot/"; }
  [ ! -f packaging/systemd/spot.service ] ||   # absent before v0.4.1
    install -Dm644 packaging/systemd/spot.service "$pkgdir/usr/lib/systemd/user/spot.service"
}
