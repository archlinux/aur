# Maintainer: npil <npil>
# Contributor: fossdd <fossdd@pwned.life>
pkgname=lyrebird-proxy
pkgver=0.10.2
pkgrel=1
pkgdesc="pluggable transport proxy for Tor, implementing obfs4"
url="https://gitlab.torproject.org/tpo/anti-censorship/pluggable-transports/lyrebird"
license=('BSD-3-Clause' 'GPL-3.0-or-later')
arch=('x86_64' 'aarch64' 'armv7h')
depends=('glibc')
makedepends=('go' 'git')
_commit=0b5d00a0abb2ba558b242713be19a96b377a64fd  # 0.10.2 is a lightweight tag; the commit is signed
source=("$pkgname::git+$url.git#commit=$_commit?signed")
sha256sums=('SKIP')  # validate against upstream's PGP signature instead
validpgpkeys=(
  '40BBCBED223F5EB2A03EF657D7D7A110ABC79A6C'  # Shelikhoo <shelikhoo@torproject.org>
  '07948FFA64160A425BCD27EAC732B1D1C28F4E2F'  # Ruben Pollan (meskio) <meskio@torproject.org>
  '5A618CE840883942BAF1334F009DE379FD9B7B90'  # Cecylia Bocovich (cohosh) <cohosh@torproject.org>
)

build() {
  cd "$srcdir/$pkgname"

  export CGO_CPPFLAGS="$CPPFLAGS"
  export CGO_CFLAGS="$CFLAGS"
  export CGO_CXXFLAGS="$CXXFLAGS"
  export CGO_LDFLAGS="$LDFLAGS"
  export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"

  go build -v -ldflags="-linkmode=external -X main.lyrebirdVersion=$pkgver" -o lyrebird ./cmd/lyrebird
}

check() {
  cd "$srcdir/$pkgname"

  go test ./...
}

package() {
  cd "$srcdir/$pkgname"

  install -Dm0755 lyrebird "$pkgdir/usr/bin/lyrebird"

  install -Dm0644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm0644 LICENSE-GPL3.txt "$pkgdir/usr/share/licenses/$pkgname/LICENSE-GPL3.txt"
}
