# Maintainer: noraj <printf %s 'YWxleGFuZHJlLnphbm5pQGV1cm9wZS5jb20='|base64 -d>
# Previous maintainer: spikecodes <19519553+spikecodes@users.noreply.github.com>

pkgname=sdns-git
_pkgname=${pkgname%-git}
pkgver=1.9.4.r5.gf2859af
pkgrel=1
pkgdesc='Recursive DNS resolver server with DNSSEC support, focused on preserving privacy.'
arch=('x86_64')
# website: https://sdns.dev/
url="https://github.com/semihalev/$_pkgname"
license=('MIT')
makedepends=('go' 'git')
provides=("$_pkgname")
conflicts=("$_pkgname-bin" "$_pkgname")
source=("git+${url}.git")
sha512sums=('SKIP')

pkgver() {
  cd "${_pkgname}"

  ( set -o pipefail
    git describe --long --tags --abbrev=7 2>/dev/null |
      sed 's/^v\([0-9]\)/\1/;s/\([^-]*-g\)/r\1/;s/-/./g' ||
    printf "%s.%s" "$(git rev-list --count HEAD)" \
      "$(git rev-parse --short=7 HEAD)"
  )
}

build() {
  cd "${_pkgname}"

  GOPATH="$srcdir" go mod download
  GOPATH="$srcdir" go build \
    -trimpath \
    -buildmode=pie \
    -mod=readonly \
    -modcacherw \
    -ldflags "-s -w" \
    -o $_pkgname .
}

package() {
  cd "${_pkgname}"

  # binary
  install -Dm 755 $_pkgname "$pkgdir/usr/bin/$_pkgname"
  # documentation
  install -Dm 644 -t "$pkgdir/usr/share/doc/$_pkgname/" {BENCHMARKS,README}.md
  find docs -type f -name '*.md' -exec install -Dm 644 {} "$pkgdir/usr/share/doc/$_pkgname/"{} \;
  # license
  install -Dm 644 LICENSE "$pkgdir/usr/share/licenses/$_pkgname/LICENSE"
}

