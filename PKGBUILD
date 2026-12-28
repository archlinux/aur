# Maintainer: Sheyiyuan <sheyiyuantan90@qq.com>
pkgname=zero-beat-git
pkgver=1.0.2rc3.r55.gb11073a
pkgrel=1
pkgdesc="AI-native Linux music daemon, TUI, CLI, and MCP player for NetEase Cloud Music, Bilibili, and local library"
arch=('x86_64' 'aarch64')
url="https://github.com/Sheyiyuan/zero-beat"
license=('AGPL-3.0-only')
depends=('ffmpeg' 'alsa-lib' 'libpulse')
makedepends=('git' 'go')
provides=('zero-beat')
conflicts=('zero-beat' 'zero-beat-bin')
options=(!strip !debug)
source=("git+${url}.git")
sha256sums=('SKIP')

pkgver() {
  cd "$srcdir/zero-beat"
  local _ver
  # 只匹配主线 v* tag，跳过 mobile-v* 等移动端 tag；describe 不到时回退 Makefile 的 VERSION。
  _ver=$(git describe --tags --match 'v[0-9]*' --abbrev=0 2>/dev/null || true)
  if [ -z "$_ver" ]; then
    _ver="v$(sed -n 's/^VERSION ?= //p' Makefile)"
  fi
  _ver="${_ver#v}"
  _ver=$(printf '%s' "$_ver" | sed -E 's/-([a-zA-Z]+)\./\1/; s/-//g')
  printf '%s.r%s.g%s' \
    "$_ver" \
    "$(git rev-list --count HEAD)" \
    "$(git rev-parse --short HEAD)"
}

build() {
  cd "$srcdir/zero-beat"
  export CGO_ENABLED=0
  export GOWORK=off
  # 注入完整 pkgver（如 1.0.2rc1.r120.gabcdef），同步主版本与 CoreVersion。
  go build -buildmode=pie -trimpath -buildvcs=false \
    -ldflags "-s -w -bindnow -X main.version=${pkgver} -X github.com/sheyiyuan/zero-beat/core/session.CoreVersion=${pkgver}" \
    -o "$srcdir/zero-beat/zero" ./tui/cmd/zero
}

package() {
  cd "$srcdir/zero-beat"
  install -Dm755 zero "$pkgdir/usr/bin/zero"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -d "$pkgdir/usr/share/doc/$pkgname"
  install -m644 README.md THIRD_PARTY_NOTICES.md \
    "$pkgdir/usr/share/doc/$pkgname/"
}
