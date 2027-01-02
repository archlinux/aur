# Maintainer: H3mul <phil.d324@gmail.com>
pkgname=isolait-git
pkgver=r246.g0952e5e
pkgrel=1
pkgdesc='Rootless sandbox for AI coding agents, on bubblewrap (builds from git)'
arch=('x86_64' 'aarch64')
url='https://github.com/H3mul/isolait'
license=('MIT')
depends=('bubblewrap>=0.8')
makedepends=('git' 'go>=2:1.27.3')
optdepends=('git: review and snapshots of what an agent changed'
            'systemd: resource limits for each session')
provides=('isolait')
conflicts=('isolait')
options=('!debug')
source=("isolait::git+$url.git#branch=main")
sha256sums=('SKIP')
# smoke-test: isolait version

pkgver() {
  cd isolait
  # upstream has no tags yet; a tagged version sorts above r<count>
  ( set -o pipefail
    git describe --long --tags --abbrev=7 2>/dev/null | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g' ||
    printf 'r%s.g%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
  )
}

build() {
  cd isolait
  # static: the binary is also the init inside the sandbox
  CGO_ENABLED=0 go build -trimpath -mod=readonly -modcacherw \
    -ldflags "-X github.com/H3mul/isolait/internal/cli.version=$pkgver" -o isolait .
}

package() {
  cd isolait
  install -Dm755 isolait -t "$pkgdir/usr/bin"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname"
  cp -r docs "$pkgdir/usr/share/doc/$pkgname/"
}
