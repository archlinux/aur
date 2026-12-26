# Maintainer: Elton Fabricio
# Pacote único do BigPDFView no AUR: baixa o tarball binário pronto
# do GitHub Release (compilado no GitHub pelo workflow de lançamento)
# e instala sem compilar nada na máquina do usuário. O sha256 é
# gravado pelo workflow depois que o tarball existe (antes do
# primeiro lançamento com binário ele fica SKIP de propósito: não
# inventamos checksum do que ainda não existe).
pkgname=bigpdfview
pkgver=1.2.20
pkgrel=1
pkgdesc="Leitor de PDF rápido para Linux, focado em imprimir com as configurações desejadas (GTK4/libadwaita/Poppler) — binário pronto, sem compilar"
arch=('x86_64')
url="https://github.com/eltonfabricio10/bigpdfview"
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
            'tesseract-data-jpn: OCR em japonês'
            'python: motor da voz natural da leitura em voz alta (baixado na primeira vez, a pedido)'
            'curl: baixar o motor e a voz natural na primeira vez'
            'pipewire: tocar a voz natural (pw-play; ou alsa-utils)'
            'alsa-utils: tocar a voz natural (aplay; ou pipewire)')
# Binário já stripado no lançamento; makepkg não mexe nele.
options=('!strip' '!debug')
source=("$pkgname-$pkgver.tar.gz::https://github.com/eltonfabricio10/bigpdfview/releases/download/v$pkgver/bigpdfview-$pkgver-linux-x86_64.tar.gz")
sha256sums=('da03b4ec29b479fba03601b641dc2563b9917ee34aee8877406d73274f42f794')

package() {
  cd "bigpdfview-$pkgver-linux-x86_64"
  install -Dm755 bin/bigpdfview "$pkgdir/usr/bin/bigpdfview"
  install -Dm644 share/applications/io.bigpdfview.BigPDFView.desktop \
    "$pkgdir/usr/share/applications/io.bigpdfview.BigPDFView.desktop"
  for _size in 16 24 32 48 64 128 256 512; do
    install -Dm644 "share/icons/hicolor/${_size}x${_size}/apps/io.bigpdfview.BigPDFView.png" \
      "$pkgdir/usr/share/icons/hicolor/${_size}x${_size}/apps/io.bigpdfview.BigPDFView.png"
  done
  install -Dm644 share/icons/hicolor/scalable/apps/io.bigpdfview.BigPDFView.svg \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/io.bigpdfview.BigPDFView.svg"
  for _mo in share/locale/*/LC_MESSAGES/bigpdfview.mo; do
    _lang="$(basename "$(dirname "$(dirname "$_mo")")")"
    install -Dm644 "$_mo" "$pkgdir/usr/share/locale/$_lang/LC_MESSAGES/bigpdfview.mo"
  done
  install -Dm644 share/licenses/bigpdfview/LICENSE \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 share/doc/bigpdfview/README.md \
    "$pkgdir/usr/share/doc/$pkgname/README.md"
}
