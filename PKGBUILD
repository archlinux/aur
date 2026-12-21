# Maintainer: Teejer <teej.d.man@gmail.com>
pkgname=opencode-teejer-git
_upstream=fc2a10777b765416528b6fbe6b93bd3c924df0db
pkgver=2.6.6.r2.g3e4fc18
pkgrel=1
pkgdesc='Teejer OpenCode fork with message, thought, and tool-run timestamp PR'
url='https://github.com/Teejer/opencode'
arch=('x86_64' 'aarch64')
license=('MIT')
depends=('glibc' 'gcc-libs' 'ripgrep')
makedepends=('bun' 'git')
provides=('opencode')
conflicts=('opencode' 'opencode-beta' 'opencode-bin' 'opencode-git')
options=('!strip' '!debug')
source=("opencode::git+${url}.git#branch=message-timestamps" 'LICENSE')
sha256sums=('SKIP' '625f0f619133f89bbbb2abe37369613dfa1885eba1e50d02170deb62bb42cb6b')

_target_arch() {
  case "$CARCH" in
    x86_64) printf 'x64-baseline\n' ;;
    aarch64) printf 'arm64\n' ;;
    *) printf 'Unsupported architecture: %s\n' "$CARCH" >&2; return 1 ;;
  esac
}

pkgver() {
  cd "$srcdir/opencode"
  local version
  version=$(sed -n 's/^[[:space:]]*"version": "\([^"]*\)",$/\1/p' package.json | head -n1)
  printf '%s.r%s.g%s\n' "$version" "$(git rev-list --count "${_upstream}..HEAD")" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd "$srcdir/opencode"
  bun install --frozen-lockfile --ignore-scripts
}

build() {
  cd "$srcdir/opencode/packages/cli"
  local target
  target=$(_target_arch)
  OPENCODE_TARGET="linux-$target" \
  OPENCODE_VERSION="$pkgver" \
  OPENCODE_CHANNEL=latest \
    bun run build --skip-install --skip-web-ui --skip-ripgrep
}

package() {
  cd "$srcdir/opencode"
  local target
  target=$(_target_arch)
  install -Dm755 "packages/cli/dist/cli-linux-$target/bin/opencode" "$pkgdir/usr/bin/opencode"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
