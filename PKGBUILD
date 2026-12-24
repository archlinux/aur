# Maintainer: Christopher Patrick Fair <christopherpatrickfair@gmail.com>
pkgname=latinwords
pkgver=1.0.2
pkgrel=1
pkgdesc="Go Whitaker's WORDS with plain-English grammar, full declensions/conjugations, paragraph translator, CLI, and Wails GUI"
arch=('x86_64' 'aarch64')
url="https://github.com/chrisfair/latinwords"
license=('MIT' 'LicenseRef-PublicDomain')
depends=('gtk3' 'webkit2gtk-4.1')
makedepends=('go' 'nodejs' 'npm' 'pkgconf')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/chrisfair/${pkgname}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('e0f2d2f324260b9610a8ecdb2fcef010401fc3d4610a0e9f3568ac72a4a969fe')

build() {
  cd "${srcdir}/${pkgname}-${pkgver}"

  cd frontend
  npm ci --no-audit --no-fund
  npm run build
  cd ..

  export CGO_CPPFLAGS="${CPPFLAGS}"
  export CGO_CFLAGS="${CFLAGS}"
  export CGO_CXXFLAGS="${CXXFLAGS}"
  export CGO_LDFLAGS="${LDFLAGS}"
  export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"

  mkdir -p bin build/bin
  go build -o bin/latinwords ./cmd/latinwords
  go build -tags "desktop,production,webkit2_41" -o build/bin/latinwords-gui .
}

check() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  go test ./internal/...
}

package() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  install -Dm755 bin/latinwords "${pkgdir}/usr/bin/latinwords"
  install -Dm755 build/bin/latinwords-gui "${pkgdir}/usr/bin/latinwords-gui"
  install -Dm644 packaging/latinwords.1 "${pkgdir}/usr/share/man/man1/latinwords.1"
  install -Dm644 packaging/latinwords.desktop "${pkgdir}/usr/share/applications/latinwords.desktop"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
