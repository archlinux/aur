# Maintainer: coolcoala
# Publisher: prettyleaf
pkgname="koala-clash-bin"
pkgver="1.7.0"
pkgrel=1
pkgdesc="A geeked Mihomo client with features which improve the user experience."
arch=("x86_64" "aarch64")
url="https://github.com/coolcoala/koala-clash"
makedepends=("binutils" "tar")
depends=("libxrandr" "libxcb" "mesa" "libxdamage" "libcups"
"dbus" "alsa-lib" "pango" "glibc" "gtk3" "nspr" "gcc-libs"
"cairo" "at-spi2-core" "expat" "libxkbcommon" "glib2" "libxcomposite"
"libxext" "libx11" "nss" "systemd-libs" "libxfixes")
provides=("koala-clash=${pkgver}")
conflicts=('koala-clash' 'koala-clash-git' 'koala-clash-electron-git')
license=("GPL-3.0-only")
install=koala-clash.install
source_x86_64=("${pkgname}-${pkgver}_amd64.deb::${url}/releases/download/${pkgver}/Koala.Clash_amd64.deb")
sha256sums_x86_64=('44c90bfab7595e6f7826a3c7cafe387f7954f23d741af2de0d5b6d7ac22bf074')
source_aarch64=("${pkgname}-${pkgver}_arm64.deb::${url}/releases/download/${pkgver}/Koala.Clash_arm64.deb")
sha256sums_aarch64=('8e8138888686f8ae17609ab6c98e9e796d2e06d61d21b60220da8ac1ee5303f9')

prepare() {
        if [ "$CARCH" = "aarch64" ]; then
                ar p ${pkgname}-${pkgver}_arm64.deb data.tar.xz | tar --zstd -x
        else
                ar p ${pkgname}-${pkgver}_amd64.deb data.tar.xz | tar --zstd -x
        fi
}

package() {
    cd "$srcdir"
    cp -R usr opt "$pkgdir"
    chmod +sx "$pkgdir/opt/Koala.Clash/resources/sidecar/mihomo"
    if [ -f "$pkgdir/opt/Koala.Clash/resources/sidecar/mihomo-alpha" ]; then
        chmod +sx "$pkgdir/opt/Koala.Clash/resources/sidecar/mihomo-alpha"
    fi
}
