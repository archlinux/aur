# Maintainer: Josef Vybíhal <josef.vybihal@gmail.com>
# Author: Jiri Tyr <jiri.tyr@gmail.com>
# Contributor: Jiri Tyr <jiri.tyr@gmail.com>
# shellcheck disable=SC2164,SC2154,SC2148,SC2034
_pkg='gbt'

pkgname="$_pkg-git"
pkgver=r309.df9991c
pkgrel=1
pkgdesc='Highly configurable prompt builder for Bash and ZSH written in Go'
url='https://github.com/jtyr/gbt'
arch=('x86_64')
license=('MIT')
provides=("$_pkg")
conflicts=("$_pkg")
depends=('git' 'glibc')
makedepends=('go')
optdepends=('nerd-fonts-complete')
source=("gbt::git+https://github.com/jtyr/gbt.git")
sha256sums=('SKIP')

pkgver() {
    cd "$srcdir/$_pkg"
    printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

prepare() {
    cd "$srcdir/$_pkg"
    export GOPATH="$srcdir"
    go mod download -modcacherw
}

build() {
    cd "$srcdir/$_pkg"
    export GOPATH="$srcdir"
    export CGO_ENABLED=1
    export CGO_CPPFLAGS="${CPPFLAGS}"
    export CGO_CFLAGS="${CFLAGS}"
    export CGO_CXXFLAGS="${CXXFLAGS}"
    export CGO_LDFLAGS="${LDFLAGS}"
    export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"

    go build \
        -o "bin/$_pkg" \
        -ldflags="-linkmode=external -extldflags \"${LDFLAGS}\" -X main.version=git -X main.build=$(git rev-parse --short HEAD)" \
        "./cmd/$_pkg"
}

package() {
    install -Dm755 "$srcdir/$_pkg/bin/$_pkg" -t "$pkgdir/usr/bin"
    install -Dm644 "$srcdir/$_pkg/LICENSE" -t "$pkgdir/usr/share/licenses/$pkgname"
    install -Dm644 "$srcdir/$_pkg/README.md" -t "$pkgdir/usr/share/doc/$_pkg"
    install -dm755 "$pkgdir/usr/share/$_pkg"
    cp -r "$srcdir/$_pkg/"{sources,themes} "$pkgdir/usr/share/$_pkg/"
}
