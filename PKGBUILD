# Maintainer: AzPepoze <https://github.com/AzPepoze>
pkgname=gdrive-bisync-git
_name=gdrive-bisync
pkgver=0.1.6.r0.g0000000
pkgrel=1
pkgdesc='Two-way sync between a local folder and Google Drive, with a terminal UI (latest commit)'
arch=('x86_64' 'aarch64')
url='https://github.com/AzPepoze/gdrive-bisync'
license=('unknown')
depends=('glibc')
makedepends=('go' 'git')
provides=("$_name")
conflicts=("$_name")
# GDRIVE_BISYNC_SOURCE lets contributors build from a local clone instead of GitHub.
source=("$_name::git+${GDRIVE_BISYNC_SOURCE:-$url.git}"
        'gdrive-bisync.service')
sha256sums=('SKIP'
            '82d268a8161ffec5d8f6c0073ff057c663d8b56d9cfd38d185d5649df4911149')

pkgver() {
  cd "$_name"
  git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
  cd "$_name"
  export GOPATH="$srcdir/gopath"
  go mod download
}

build() {
  cd "$_name"
  export GOPATH="$srcdir/gopath"
  export CGO_CPPFLAGS="$CPPFLAGS"
  export CGO_CFLAGS="$CFLAGS"
  export CGO_CXXFLAGS="$CXXFLAGS"
  export CGO_LDFLAGS="$LDFLAGS"
  export GOFLAGS='-buildmode=pie -trimpath -mod=readonly -modcacherw'
  go build -ldflags "-linkmode=external" -o "$_name" ./cmd/gdrive-bisync
}

check() {
  cd "$_name"
  export GOPATH="$srcdir/gopath"
  go test ./...
}

package() {
  cd "$_name"
  install -Dm755 "$_name" "$pkgdir/usr/bin/$_name"
  install -Dm644 "$srcdir/gdrive-bisync.service" "$pkgdir/usr/lib/systemd/user/gdrive-bisync.service"
  install -Dm644 config/config.example.json "$pkgdir/usr/share/doc/$_name/config.example.json"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$_name/README.md"
}
