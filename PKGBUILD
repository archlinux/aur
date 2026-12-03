pkgname=granit
pkgver=2026.09.22
pkgrel=1
pkgdesc='Terminal-based Markdown knowledge manager'
arch=('x86_64')
url='https://github.com/Artaeon/granit'
license=('MIT')
depends=(
  glibc
)
makedepends=(
  git
  go
)
optdepends=(
  'aspell: spell checking'
  'git: vault history and synchronization'
  'hunspell: alternative spell checker'
  'ollama: local AI provider'
  'pandoc: document export'
  'wl-clipboard: clipboard integration on Wayland'
  'xclip: clipboard integration on X11'
  'xdg-utils: open external files and links'
  'xsel: alternative clipboard integration on X11'
)
source=("git+$url.git#tag=v$pkgver")
sha256sums=('70aa17efa7c3fe25180d10a82602a01a34f0165a3b1e47c4f486b2419fa0f042')

prepare() {
  cd "$pkgname"
  GOPATH="$srcdir" GOTOOLCHAIN=local go mod download -modcacherw
}

build() {
  cd "$pkgname"
  export GOPATH="$srcdir"
  export GOTOOLCHAIN=local
  export CGO_ENABLED=1
  export CGO_CPPFLAGS="$CPPFLAGS"
  export CGO_CFLAGS="$CFLAGS"
  export CGO_CXXFLAGS="$CXXFLAGS"
  export CGO_LDFLAGS="$LDFLAGS"
  export GOFLAGS='-buildmode=pie -trimpath -mod=readonly -modcacherw'

  local _ldflags="-linkmode=external -compressdwarf=false -X main.version=$pkgver"
  _ldflags+=" -X main.commit=$(git rev-parse HEAD)"
  _ldflags+=" -X main.date=$(date -u -d "@$SOURCE_DATE_EPOCH" +%Y-%m-%dT%H:%M:%SZ)"
  go build -ldflags "$_ldflags" -o granit ./cmd/granit

  ./granit man > granit.1
  ./granit completion bash > granit.bash
  ./granit completion zsh > _granit
  ./granit completion fish > granit.fish
}

check() {
  cd "$pkgname"
  GOPATH="$srcdir" GOTOOLCHAIN=local go test -mod=readonly -modcacherw ./cmd/... ./internal/...
}

package() {
  cd "$pkgname"
  install -Dm755 granit "$pkgdir/usr/bin/granit"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 granit.1 "$pkgdir/usr/share/man/man1/granit.1"
  install -Dm644 granit.bash "$pkgdir/usr/share/bash-completion/completions/granit"
  install -Dm644 _granit "$pkgdir/usr/share/zsh/site-functions/_granit"
  install -Dm644 granit.fish "$pkgdir/usr/share/fish/vendor_completions.d/granit.fish"
}
