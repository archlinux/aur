# Maintainer: Elton Fabricio
# Pacote de lançamento: compila da tag v$pkgver do GitHub.
# O sha256 é gravado pelo workflow de lançamento depois que a tag
# existe (antes do primeiro lançamento ele fica SKIP de propósito:
# não inventamos checksum de tarball que ainda não existe).
pkgname=bigpdfview
pkgver=1.2.0
pkgrel=1
pkgdesc="Leitor de PDF rápido para Linux, focado em imprimir com as configurações desejadas (GTK4/libadwaita/Poppler)"
arch=('x86_64' 'aarch64')
license=('GPL-2.0-or-later')
depends=('gtk4' 'libadwaita' 'poppler-glib' 'cairo' 'cups')
optdepends=('tesseract: OCR de documentos escaneados (só-imagem)'
            'tesseract-data-por: OCR em português'
            'tesseract-data-eng: OCR em inglês'
            'tesseract-data-spa: OCR em espanhol'
            'tesseract-data-fra: OCR em francês'
            'tesseract-data-deu: OCR em alemão'
            'tesseract-data-ita: OCR em italiano'
            'tesseract-data-rus: OCR em russo'
            'tesseract-data-chi_sim: OCR em chinês simplificado'
            'tesseract-data-jpn: OCR em japonês')
makedepends=('rust' 'pkgconf' 'python')
source=("$pkgname-$pkgver.tar.gz::https://github.com/eltonfabricio10/bigpdfview/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('e529c832c8b4f5655cf6e15cd2bfaa25c5aafa0c23a1483bb9809f60b3adfa91')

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
