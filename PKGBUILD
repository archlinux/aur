# Maintainer: Cleboost <clement.balarot@gmail.com>
# Contributor: missing-aur project <https://github.com/Cleboost/missing-aur>

pkgname=rustchrome-bin
pkgver=0.2.5
pkgrel=1
pkgdesc="Small, privacy-first browser in Rust using GTK3 and WebKitGTK (precompiled binary)"
url="https://github.com/RustChrome/RustChrome"
arch=("x86_64")
depends=("glibc" "gcc-libs" "gtk3" "webkit2gtk-4.1")
provides=("rustchrome")
conflicts=("rustchrome")
options=("!strip" "!debug")
license=("MIT")

source=("rustchrome-${pkgver}-x86_64-linux.tar.gz::https://github.com/RustChrome/RustChrome/releases/download/v${pkgver//_/-}/rustchrome-${pkgver//_/-}-x86_64-linux.tar.gz")
sha256sums=('2eb3520dc68c5b5654c608e4940b362d9c0909833b273acd5fbf6c425c92e0c8')

package() {
  cd "${srcdir}/rustchrome-${pkgver//_/-}-x86_64-linux"
  install -Dm755 rustchrome "${pkgdir}/usr/bin/rustchrome"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  
  printf '%s\n' \
    '[Desktop Entry]' \
    'Type=Application' \
    'Name=RustChrome' \
    'GenericName=Web Browser' \
    'Comment=Small, privacy-first browser in Rust' \
    'Exec=rustchrome' \
    'Icon=rustchrome' \
    'Terminal=false' \
    'Categories=Network;WebBrowser;' \
    | install -Dm644 /dev/stdin "${pkgdir}/usr/share/applications/rustchrome.desktop"
}

