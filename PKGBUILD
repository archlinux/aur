# Maintainer: atomicfs

pkgname=pomodoro-simple-golang
_pkgname=pomodoro
pkgver=0.0.1
pkgrel=1
pkgdesc="Simple Golang pomodoro timer (AI vibe coded)"
arch=(x86_64)
url="https://git.sr.ht/~atomicfs/pomodoro"
license=(MIT)
depends=(glibc)
makedepends=('go>=2:1.27.4')
optdepends=(
	'libnotify: desktop notifications (notify-send)'
	'libpulse: sound (paplay)'
	'sound-theme-freedesktop: sound file'
)
conflicts=(pomodoro)
options=(!debug)
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('b7d9c8c9d786d2b0298342b2fa858620c2b7b4d2655575f98df780d8b4cc7243')

prepare() {
	cd "$_pkgname-v$pkgver"
	export GOPATH="$srcdir/gopath"
	go mod download -modcacherw
}

build() {
	cd "$_pkgname-v$pkgver"
	export GOPATH="$srcdir/gopath"
	export CGO_CPPFLAGS="$CPPFLAGS"
	export CGO_CFLAGS="$CFLAGS"
	export CGO_CXXFLAGS="$CXXFLAGS"
	export CGO_LDFLAGS="$LDFLAGS"
	export GOFLAGS="-buildmode=pie -trimpath -ldflags=-linkmode=external -mod=readonly -modcacherw"
	go build -o "$_pkgname" .
}

check() {
	cd "$_pkgname-v$pkgver"
	export GOPATH="$srcdir/gopath"
	export GOFLAGS="-buildmode=pie -trimpath -ldflags=-linkmode=external -mod=readonly -modcacherw"
	go test ./...
}

package() {
	cd "$_pkgname-v$pkgver"
	install -Dm755 "$_pkgname" "$pkgdir/usr/bin/$_pkgname"
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
	install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
