# Maintainer: begin-theadventure <begin-thecontact.ncncb at dralias dot com>
# Co-Maintainer: tee <teeaur at duck dot com>

_pkgname=beaver-notes
pkgname=$_pkgname-bin
pkgver=5.0.2
pkgrel=1
#pkgdesc="Your Personal Note-Taking Haven for Privacy and Efficiency (binary release)"
pkgdesc="Open-source, local-first workspace for notes, projects, and meetings"
#url="https://github.com/Daniele-rolli/Beaver-Notes"
url="https://github.com/Beaver-Notes/Beaver-Notes"
license=('MIT')
arch=('x86_64' 'aarch64')
provides=("$_pkgname")
conflicts=("$_pkgname")
source=("$url/raw/v$pkgver/LICENSE")
source_aarch64=("$url/releases/download/v$pkgver/Beaver-notes-$pkgver-aarch64.tar.gz")
source_x86_64=("$url/releases/download/v$pkgver/Beaver-notes-$pkgver-x86_64.tar.gz")
sha256sums=('593ed481f41652b46705e544226e0b58ffc046138f6a34777a0092e8d1f54b1d')
sha256sums_x86_64=('5d04a50d6451e5bbb605a96ebf33873f09f7219beaede2525d9f589a44583d38')
sha256sums_aarch64=('6f3a6b6260a9b5b737b52a0edbd9037f5103c530003c47b986b61dcfa18c38c1')
noextract=("Beaver-notes-$pkgver-aarch64.tar.gz" "Beaver-notes-$pkgver-x86_64.tar.gz")

prepare() {
  :
}

package() {
  cd "$pkgdir"
  install -d usr
  tar -C usr -axf "$srcdir/Beaver-notes-$pkgver-$CARCH.tar.gz"
  sed -i -E "s|StartupWMClass=beaver-notes|StartupWMClass=Beaver Notes|g" "usr/share/applications/$_pkgname.desktop"
  install -Dm644 "$srcdir"/LICENSE -t "usr/share/licenses/$_pkgname/"
}
