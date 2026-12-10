# Maintainer: Joop Kiefte <ikojba at gmail dot com>
pkgname=lexington
pkgver=1.85.0
pkgrel=1
pkgdesc="Screenplay converter: Fountain, Final Draft, PDF, HTML, LaTeX, DOCX/ODT and more"
arch=('x86_64' 'aarch64')
url="https://github.com/LaPingvino/lexington"
license=('MIT')
depends=('glibc')
makedepends=('go')
optdepends=('pandoc-cli: EPUB and other pandoc output formats'
            'wkhtmltopdf: HTML-to-PDF conversion (-to htmlpdf)'
            'texlive-latex: LaTeX-to-PDF conversion (-to latexpdf)'
            'calibre: e-book formats through ebook-convert'
            'tesseract: reading scanned PDFs with OCR')
# the tag's commit and its time, as the release builds stamp them
_commit=eea53204ae5e847cab30b3686491728c27a00e54
_date=2026-12-10T20:51:35Z
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('6c37ab8e89813ee3f771eb93e23f58dae70f85544ba75b9d7dfb6807fb6998a0')

prepare() {
  cd "$pkgname-$pkgver"
  export GOPATH="$srcdir/gopath"
  go mod download -modcacherw
}

build() {
  cd "$pkgname-$pkgver"
  export GOPATH="$srcdir/gopath"
  export CGO_CPPFLAGS="${CPPFLAGS}"
  export CGO_CFLAGS="${CFLAGS}"
  export CGO_CXXFLAGS="${CXXFLAGS}"
  export CGO_LDFLAGS="${LDFLAGS}"
  export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw -buildvcs=false"
  go build -ldflags "-linkmode=external -X main.version=v$pkgver -X main.commit=$_commit -X main.date=$_date" \
    -o lexington .
}

check() {
  cd "$pkgname-$pkgver"
  ./lexington -version 2>&1 | grep -qF "Lexington version v$pkgver (commit: $_commit"
  printf 'INT. KITCHEN - DAY\n\nANNA\nHello.\n' > check.fountain
  ./lexington check.fountain check.celtx
  ./lexington check.celtx check-back.fountain
  grep -qx 'INT. KITCHEN - DAY' check-back.fountain
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 lexington "$pkgdir/usr/bin/lexington"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md CHANGELOG.md -t "$pkgdir/usr/share/doc/$pkgname"
}
