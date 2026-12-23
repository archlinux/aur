# Maintainer: Raphael Nestler (rnestler) <raphael.nestler@gmail.com>

pkgname=deploio-cli
pkgver=0.5.1
pkgrel=2
pkgdesc="CLI and dashboard for Deploio"
arch=('x86_64')
url="https://github.com/renuo/deploio-cli"
license=('MIT' 'Apache-2.0')
depends=('glibc')
makedepends=('go')
optdepends=(
  'git: detect the app from the current repository'
  'openssh: backups of dedicated databases'
  'rclone: backups of economy-tier databases'
  'rsync: backups of dedicated databases'
  'xdg-utils: open URLs from the dashboard'
)
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/${pkgver}.tar.gz")
sha256sums=('c72eba1d6e120c83a3d93a627477b32ba35cdb1e6b6d381c4809380dc2d302b9')

prepare() {
  cd "$pkgname-$pkgver"
  mkdir -p build
  go mod download -modcacherw
}

build() {
  cd "$pkgname-$pkgver"
  export CGO_CPPFLAGS="${CPPFLAGS}"
  export CGO_CFLAGS="${CFLAGS}"
  export CGO_CXXFLAGS="${CXXFLAGS}"
  export CGO_LDFLAGS="${LDFLAGS}"
  export GOFLAGS="-buildmode=pie -trimpath -buildvcs=false -ldflags=-linkmode=external -mod=readonly -modcacherw"
  go build -o build ./cmd/deploio

  local shell
  for shell in bash zsh fish; do
    ./build/deploio completion "$shell" > "build/completion.$shell"
  done
}

check() {
  cd "$pkgname-$pkgver"
  go test ./...
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 build/deploio -t "$pkgdir/usr/bin/"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
  install -Dm644 internal/nctl/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE.nctl"
  install -Dm644 build/completion.bash "$pkgdir/usr/share/bash-completion/completions/deploio"
  install -Dm644 build/completion.zsh "$pkgdir/usr/share/zsh/site-functions/_deploio"
  install -Dm644 build/completion.fish "$pkgdir/usr/share/fish/vendor_completions.d/deploio.fish"
}
