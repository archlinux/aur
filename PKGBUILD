# Maintainer: Elton Fabricio
# Pacote único do BigPDFEditor no AUR: baixa o tarball binário pronto
# do GitHub Release (compilado no GitHub pelo workflow de lançamento)
# e instala sem compilar nada na máquina do usuário. O sha256 é
# gravado pelo workflow depois que o tarball existe (antes do
# primeiro lançamento com binário ele fica SKIP de propósito: não
# inventamos checksum do que ainda não existe).
# O motor é o PDFium (libpdfium.so, ~8,0 MB, BSD-3-Clause),
# embutido no tarball em lib/bigpdfeditor/ porque não há pacote
# dele nos repositórios oficiais do Arch — instalado, o conjunto
# fica em ~11 MB. Por isso poppler-glib saiu do depends: a
# migração pro PDFium aposentou o Poppler.
pkgname=bigpdfeditor
pkgver=1.0.30
pkgrel=1
pkgdesc="Editor de PDF enxuto para Linux: preencher formulários, reescrever parágrafos e salvar cópia (GTK4/libadwaita/PDFium embutido) — binário pronto, sem compilar"
arch=('x86_64')
url="https://github.com/eltonfabricio10/bigpdfeditor"
license=('GPL-2.0-or-later' 'BSD-3-Clause')
# adwaita-fonts: fonte da interface do libadwaita/GNOME; sem ela
# o Pango avisa que AdwaitaSans-Regular não foi encontrada e cai
# pra outra fonte do sistema.
depends=('gtk4' 'libadwaita' 'adwaita-fonts')
# Binário já stripado no lançamento; makepkg não mexe nele.
options=('!strip' '!debug')
source=("$pkgname-$pkgver.tar.gz::https://github.com/eltonfabricio10/bigpdfeditor/releases/download/v$pkgver/bigpdfeditor-$pkgver-linux-x86_64.tar.gz")
sha256sums=('bcb5e5ca425e6e21691c7f29702658149e49b2711b120da5af00657726a897f0')

package() {
  cd "bigpdfeditor-$pkgver-linux-x86_64"
  install -Dm755 bin/bigpdfeditor "$pkgdir/usr/bin/bigpdfeditor"
  # Motor PDFium embutido: o app procura /usr/lib/bigpdfeditor/.
  install -Dm755 lib/bigpdfeditor/libpdfium.so \
    "$pkgdir/usr/lib/bigpdfeditor/libpdfium.so"
  install -Dm644 share/applications/br.bigpdfeditor.Editor.desktop \
    "$pkgdir/usr/share/applications/br.bigpdfeditor.Editor.desktop"
  for _size in 16 24 32 48 64 128 256 512; do
    install -Dm644 "share/icons/hicolor/${_size}x${_size}/apps/br.bigpdfeditor.Editor.png" \
      "$pkgdir/usr/share/icons/hicolor/${_size}x${_size}/apps/br.bigpdfeditor.Editor.png"
  done
  install -Dm644 share/icons/hicolor/scalable/apps/br.bigpdfeditor.Editor.svg \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/br.bigpdfeditor.Editor.svg"
  for _mo in share/locale/*/LC_MESSAGES/bigpdfeditor.mo; do
    _lang="$(basename "$(dirname "$(dirname "$_mo")")")"
    install -Dm644 "$_mo" "$pkgdir/usr/share/locale/$_lang/LC_MESSAGES/bigpdfeditor.mo"
  done
  install -Dm644 share/licenses/bigpdfeditor/LICENSE \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 share/licenses/bigpdfeditor/THIRD-PARTY-LICENSES.md \
    "$pkgdir/usr/share/licenses/$pkgname/THIRD-PARTY-LICENSES.md"
  install -Dm644 share/licenses/bigpdfeditor/pdfium/LICENSE \
    "$pkgdir/usr/share/licenses/$pkgname/pdfium/LICENSE"
  for _aviso in share/licenses/bigpdfeditor/pdfium/licenses/*; do
    install -Dm644 "$_aviso" \
      "$pkgdir/usr/share/licenses/$pkgname/pdfium/licenses/$(basename "$_aviso")"
  done
  install -Dm644 share/doc/bigpdfeditor/README.md \
    "$pkgdir/usr/share/doc/$pkgname/README.md"
}
