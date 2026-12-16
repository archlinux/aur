# Maintainer: Fermín Olaiz <fermin@olaiz.net>

pkgname=passbolt-cli
_pkgname=go-passbolt-cli
pkgver=0.5.3
pkgrel=1
pkgdesc='Passbolt CLI tool'
arch=('x86_64' 'aarch64')
url="https://github.com/passbolt/go-passbolt-cli"
license=('MIT')
depends=('glibc')
makedepends=('go')
source=("$pkgname-$pkgver.tar.gz::https://github.com/passbolt/$_pkgname/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('e9150c09cd05d78b666cfdbe8475dd0124bbd8a4719561411a9ec82ea1980893')

prepare() {
  cd "$srcdir/$_pkgname-$pkgver"
  mkdir -p build/
  mkdir -p completion
  mkdir -p man/
  go run . completion bash >completion/bash
  go run . completion zsh >completion/zsh
  go run . completion fish >completion/fish
  go run . completion powershell >completion/powershell
  go run . gendoc --type man
}

build() {
  cd "$srcdir/$_pkgname-$pkgver"
  export CGO_CPPFLAGS="${CPPFLAGS}"
  export CGO_CFLAGS="${CFLAGS}"
  export CGO_CXXFLAGS="${CXXFLAGS}"
  export CGO_LDFLAGS="${LDFLAGS}"
  export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
  go build -ldflags "-linkmode=external -X=main.version=${pkgver} -X=main.date=$(date -u -d "@${SOURCE_DATE_EPOCH}" +"%Y-%m-%dT%H:%M:%SZ")" -o build .
}

package() {
  cd "$srcdir/$_pkgname-$pkgver"
  install -Dm755 build/$_pkgname "$pkgdir"/usr/bin/passbolt
  install -Dm644 LICENSE "$pkgdir"/usr/share/licenses/$pkgname/LICENSE
  # Completions
  install -Dm644 completion/bash "$pkgdir"/usr/share/bash-completion/completions/passbolt
  install -Dm644 completion/zsh "$pkgdir"/usr/share/zsh/site-functions/_passbolt
  install -Dm644 completion/fish "$pkgdir"/usr/share/fish/vendor_completions.d/passbolt.fish
  install -Dm644 completion/powershell "$pkgdir"/usr/share/powershell/Modules/passbolt/Completion/Passbolt.ps1
  # Man pages
  for manpage in man/*; do
    section=$(echo $manpage | rev | cut -d. -f1 | rev)
    install -Dm644 $manpage "$pkgdir/usr/share/man/man$section/$(basename $manpage)"
  done
}
