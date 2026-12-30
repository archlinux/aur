# Maintainer: Marc Jose <marc at hahn-jose dot de>

pkgname=betterleaks-git
_pkgname=${pkgname%-git}
pkgver=2.0.3.r89.g45718e1
pkgrel=1
pkgdesc="Secrets scanner for git repositories, files and directories (development version)"
arch=('x86_64' 'aarch64')
url="https://github.com/betterleaks/betterleaks"
license=('MIT')
depends=('glibc')
makedepends=('git' 'go')
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
source=("git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$_pkgname"
  git describe --long --tags --abbrev=7 --match 'v*' | sed 's/^v//;s/-rc\./rc/;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
  cd "$_pkgname"
  git clean -dfx
  export GOPATH="$srcdir/gopath"
  go mod download -modcacherw
}

build() {
  cd "$_pkgname"
  export GOPATH="$srcdir/gopath"
  export CGO_ENABLED=1
  export CGO_CPPFLAGS="$CPPFLAGS"
  export CGO_CFLAGS="$CFLAGS"
  export CGO_CXXFLAGS="$CXXFLAGS"
  export CGO_LDFLAGS="$LDFLAGS"
  export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
  # betterleaks refuses to load its config unless its own version is valid semver
  local _version=$(git describe --long --tags --abbrev=7 --match 'v*' | sed 's/^v//;s/-\([0-9]*\)-g/+r\1.g/')
  go build -ldflags "-linkmode=external -X=github.com/betterleaks/betterleaks/v2/version.Version=$_version" -o "$_pkgname" .
}

check() {
  cd "$_pkgname"
  export GOPATH="$srcdir/gopath"
  export GOFLAGS="-mod=readonly -modcacherw"
  go test ./...
  ./"$_pkgname" config check config/betterleaks.toml
}

package() {
  cd "$_pkgname"
  install -Dm755 "$_pkgname" -t "$pkgdir/usr/bin/"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
  install -Dm644 README.md docs/*.md -t "$pkgdir/usr/share/doc/$pkgname/"
}
