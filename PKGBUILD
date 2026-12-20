# Maintainer: Elton Fabricio
# Pacote de lançamento: compila da tag v$pkgver do GitHub.
# O sha256 é gravado pelo workflow de lançamento depois que a tag
# existe (antes do primeiro lançamento ele fica SKIP de propósito:
# não inventamos checksum de tarball que ainda não existe).
pkgname=bigpdfview
pkgver=1.1.0
pkgrel=1
pkgdesc="Leitor de PDF rápido para Linux, focado em imprimir com as configurações desejadas (GTK4/libadwaita/Poppler)"
arch=('x86_64' 'aarch64')
license=('GPL-2.0-or-later')
depends=('gtk4' 'libadwaita' 'poppler-glib' 'cairo' 'cups')
optdepends=('tesseract: OCR de documentos escaneados (só-imagem)'
            'tesseract-data-por: OCR em português')
makedepends=('rust' 'pkgconf' 'python')
source=("$pkgname-$pkgver.tar.gz::https://github.com/eltonfabricio10/bigpdfview/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('58ab1a5c01d47a904a7a3c31fd0ac1399a071964df6c3ffd13f8d820e619c0cd')

build() {
  cd "bigpdfview-$pkgver"  # pasta do tarball segue o nome do repositório
  cargo build --release --locked --bin bigpdfview
}

package() {
  cd "bigpdfview-$pkgver"  # pasta do tarball segue o nome do repositório
  install -Dm755 target/release/bigpdfview "$pkgdir/usr/bin/bigpdfview"
  install -Dm644 data/io.bigpdfview.BigPdfView.desktop \
    "$pkgdir/usr/share/applications/io.bigpdfview.BigPdfView.desktop"
  for _size in 16 24 32 48 64 128 256 512; do
    install -Dm644 "data/icons/hicolor/${_size}x${_size}/apps/io.bigpdfview.BigPdfView.png" \
      "$pkgdir/usr/share/icons/hicolor/${_size}x${_size}/apps/io.bigpdfview.BigPdfView.png"
  done
  install -Dm644 data/icons/hicolor/scalable/apps/io.bigpdfview.BigPdfView.svg \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/io.bigpdfview.BigPdfView.svg"
  python3 scripts/compile-translations.py "$pkgdir/usr/share/locale"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
