# Maintainer: bnema <b at bnema dot dev>
# The release workflow sets pkgver and publishes this file to the AUR on every
# release tag, so the AUR version never falls behind the latest tag.
pkgname=neferwl-git
pkgver=0.21.0.r0.g0ed7742
pkgrel=1
pkgdesc='A Vulkan-based tiling Wayland compositor written in Go without cgo (git version)'
arch=('x86_64' 'aarch64')
url='https://git.bnema.dev/neferwl'
license=('AGPL-3.0-only')
# Loaded at runtime (purego, no cgo): not seen by makepkg's library scan.
depends=('glibc' 'libinput' 'libxkbcommon' 'seatd' 'systemd-libs' 'vulkan-icd-loader'
	'vulkan-driver' 'wayland' 'dbus' 'libcap')
makedepends=('go>=2:1.27' 'git')
optdepends=('xorg-xwayland: X11 apps (built-in window manager)'
	'foot: default terminal'
	'fuzzel: launcher'
	'xdg-desktop-portal-gtk: file pickers and settings for apps'
	'xdg-desktop-portal-gnome: screen sharing and screenshots through the portal'
	'pipewire: screen sharing streams'
	'nefercap: screenshots and screen recording'
	'polkit: grant permissions from the denial notification'
	'polkit-gnome: polkit authentication agent for the denial notification buttons'
	'libnotify: denial notifications (notify-send)')
provides=('neferwl')
conflicts=('neferwl' 'neferwl-bin')
backup=('etc/neferwl/permissions')
install=neferwl.install
source=('git+https://git.bnema.dev/neferwl.git')
sha256sums=('SKIP')

pkgver() {
	cd neferwl
	# v0.2.0-5-gabc1234 -> 0.2.0.r5.gabc1234. Pre-release tags (v0.3.0-rc1)
	# are skipped: pacman sorts 0.3.0.rc1 after 0.3.0.
	git describe --long --tags --abbrev=7 --exclude='*-*' | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
	cd neferwl
	export GOPATH="$srcdir/gopath" GOFLAGS='-mod=readonly -modcacherw' GOTOOLCHAIN=local
	go mod download
}

build() {
	cd neferwl
	export GOPATH="$srcdir/gopath" CGO_ENABLED=0 GOTOOLCHAIN=local GOPROXY=off
	export GOFLAGS='-mod=readonly -modcacherw -trimpath -buildvcs=false -buildmode=pie'
	go build -ldflags "-X main.version=$pkgver" -o neferwl ./cmd/neferwl
}

check() {
	cd neferwl
	./neferwl version
	./neferwl validate-config examples/config
}

package() {
	cd neferwl
	install -Dm755 neferwl "$pkgdir/usr/bin/neferwl"
	install -Dm755 packaging/neferwl-session "$pkgdir/usr/bin/neferwl-session"
	install -Dm644 packaging/neferwl.service "$pkgdir/usr/lib/systemd/user/neferwl.service"
	install -Dm644 packaging/neferwl-server.service "$pkgdir/usr/lib/systemd/user/neferwl-server.service"
	install -Dm644 packaging/neferwl-shutdown.target "$pkgdir/usr/lib/systemd/user/neferwl-shutdown.target"
	install -Dm644 packaging/neferwl.desktop "$pkgdir/usr/share/wayland-sessions/neferwl.desktop"
	install -Dm644 packaging/neferwl-portals.conf "$pkgdir/usr/share/xdg-desktop-portal/neferwl-portals.conf"
	install -Dm644 examples/config "$pkgdir/usr/share/doc/neferwl/config.example"
	# Arch has no /usr/libexec: drop the Debian portal path.
	install -dm755 "$pkgdir/etc/neferwl"
	grep -v '^/usr/libexec/' packaging/permissions >"$pkgdir/etc/neferwl/permissions"
	chmod 644 "$pkgdir/etc/neferwl/permissions"
	install -Dm644 packaging/dev.bnema.neferwl.permission.policy "$pkgdir/usr/share/polkit-1/actions/dev.bnema.neferwl.permission.policy"
	install -Dm644 README.md "$pkgdir/usr/share/doc/neferwl/README.md"
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
