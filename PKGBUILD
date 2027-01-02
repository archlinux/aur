# Maintainer: 0x90shell
_pkgname=gamepad-osk
pkgname=gamepad-osk-git
pkgver=r312.58324cf
pkgrel=1
pkgdesc="Gamepad-controlled on-screen keyboard for Linux"
arch=('x86_64' 'aarch64')
url="https://github.com/0x90shell/gamepad-osk"
license=('MIT')
depends=('sdl3' 'sdl3_ttf' 'wayland' 'libx11' 'ttf-promptfont')
makedepends=('git' 'go' 'libx11' 'wayland' 'wlr-protocols')
provides=('gamepad-osk')
conflicts=('gamepad-osk' 'gamepad-osk-bin')
source=("${_pkgname}::git+${url}.git")
sha256sums=('SKIP')
install=gamepad-osk-git.install

pkgver() {
  cd "$_pkgname"
  printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
  cd "$_pkgname"
  export CGO_CPPFLAGS="${CPPFLAGS}"
  export CGO_CFLAGS="${CFLAGS}"
  export CGO_CXXFLAGS="${CXXFLAGS}"
  export CGO_LDFLAGS="${LDFLAGS}"
  export GOFLAGS="-buildmode=pie -trimpath -ldflags=-linkmode=external -mod=readonly -modcacherw"
  go build -o gamepad-osk .
}

check() {
  cd "$_pkgname"
  go test ./...
}

package() {
  cd "$_pkgname"
  install -Dm755 gamepad-osk "$pkgdir/usr/bin/gamepad-osk"
  install -Dm644 config.example "$pkgdir/usr/share/gamepad-osk/config"
  install -Dm644 gamepad-osk.service "$pkgdir/usr/lib/systemd/user/gamepad-osk.service"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 gamepad-osk.1 "$pkgdir/usr/share/man/man1/gamepad-osk.1"
  # Up to 3.0.0 the rule also opened the keyboards to every program
  if grep -q '^KERNEL=="event' gamepad-osk.udev; then
    error "this source has the old udev rule"
    return 1
  fi
  install -Dm644 gamepad-osk.udev "$pkgdir/usr/lib/udev/rules.d/70-gamepad-osk.rules"
}
