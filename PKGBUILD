# Maintainer: Elton Fabricio
# Pacote único do BigPDFEditor no AUR: baixa o tarball binário pronto
# do GitHub Release (compilado no GitHub pelo workflow de lançamento)
# e instala sem compilar nada na máquina do usuário. O sha256 é
# gravado pelo workflow depois que o tarball existe (antes do
# primeiro lançamento com binário ele fica SKIP de propósito: não
# inventamos checksum do que ainda não existe).
pkgname=bigpdfeditor
pkgver=1.0.2
pkgrel=1
pkgdesc="Editor de PDF enxuto para Linux: preencher formulários, reescrever parágrafos e salvar cópia (GTK4/libadwaita/Poppler) — binário pronto, sem compilar"
arch=('x86_64')
url="https://github.com/eltonfabricio10/bigpdfeditor"
license=('GPL-2.0-or-later')
depends=('gtk4' 'libadwaita' 'poppler-glib')
# Binário já stripado no lançamento; makepkg não mexe nele.
options=('!strip' '!debug')
source=("$pkgname-$pkgver.tar.gz::https://github.com/eltonfabricio10/bigpdfeditor/releases/download/v$pkgver/bigpdfeditor-$pkgver-linux-x86_64.tar.gz")
sha256sums=('b72fcf228fbfd89dfb01e9575a8f79c6c28c1fdb9c447af6596482468f16653a')

package() {
  cd "bigpdfeditor-$pkgver-linux-x86_64"
  install -Dm755 bin/bigpdfeditor "$pkgdir/usr/bin/bigpdfeditor"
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
  install -Dm644 share/doc/bigpdfeditor/README.md \
    "$pkgdir/usr/share/doc/$pkgname/README.md"
}
