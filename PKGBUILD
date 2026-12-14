# Maintainer: Sheyiyuan <sheyiyuantan90@qq.com>
pkgname=zero-beat-git
pkgver=1.0.0.r21.g3b2c4a7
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
  # main 是伞仓，应用 tag 在 release 分支上，describe 不到时用 Makefile 的 VERSION。
  _ver=$(git describe --tags --abbrev=0 2>/dev/null || true)
  if [ -z "$_ver" ]; then
    _ver="v$(sed -n 's/^VERSION ?= //p' Makefile)"
  fi
  _ver="${_ver#v}"
  printf '%s.r%s.g%s' \
    "${_ver//-}" \
    "$(git rev-list --count HEAD)" \
    "$(git rev-parse --short HEAD)"
}

prepare() {
  cd "$srcdir/zero-beat"
  git submodule update --init zero-beat-core zero-beat-tui
}

build() {
  cd "$srcdir/zero-beat/zero-beat-tui"
  export CGO_ENABLED=0
  export GOWORK=off
  # 子模块里的 core 比已发布模块 tag 新。关掉 go.work 后改指这次检出的 core。
  go mod edit -replace github.com/sheyiyuan/zero-beat-core=../zero-beat-core
  # 注入完整 pkgver（如 0.8.0.r14.gabcdef），-git 包的「关于」不再显示截断的 tag。
  go build -buildmode=pie -trimpath -buildvcs=false \
    -ldflags "-s -w -bindnow -X main.version=${pkgver}" \
    -o "$srcdir/zero-beat/zero" ./cmd/zero
}

package() {
  cd "$srcdir/zero-beat"
  install -Dm755 zero "$pkgdir/usr/bin/zero"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -d "$pkgdir/usr/share/doc/$pkgname"
  install -m644 README.md THIRD_PARTY_NOTICES.md \
    "$pkgdir/usr/share/doc/$pkgname/"
}
