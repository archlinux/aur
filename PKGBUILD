# Maintainer: Joop Kiefte <ikojba at gmail dot com>
pkgname=lexington
pkgver=1.69.0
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
_commit=9abe7e7554cdf834b17d84f1764606ecf35eb052
_date=2026-11-30T09:44:02Z
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('b95b38da663351d600986d48f0d96d8e880e816ae540200fc2bc759f00f258d8')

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
