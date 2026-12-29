# Maintainer: AzPepoze
# Installs the portable release tarball from GitHub releases. Placeholders 0.3.2 and 6efe6af79cf4284bdbf3771c8a8e1e99069e5957b1186b4011ef8ee58367a007 are filled by packaging/arch/aur/render.sh.

pkgname=linux-wallpaperengine-azpepoze-bin
pkgver=0.3.2
pkgrel=1
pkgdesc="Plays Wallpaper Engine projects as animated wallpapers on Linux (prebuilt)"
arch=('x86_64')
options=('!debug')
url="https://github.com/AzPepoze/linux-wallpaperengine"
license=('GPL-3.0-only')
depends=(
    'vulkan-icd-loader'
    'libx11'
    'libxcursor'
    'libxi'
    'libxrandr'
    'libva'
    'libdrm'
    'wayland'
    'libxkbcommon'
    'systemd-libs'
)
optdepends=('qt6-webengine: web wallpapers')
provides=('linux-wallpaperengine')
conflicts=('linux-wallpaperengine')
source=("$pkgname-$pkgver.tar.gz::$url/releases/download/v$pkgver/linux-wallpaperengine-$pkgver-x86_64.tar.gz")
sha256sums=('6efe6af79cf4284bdbf3771c8a8e1e99069e5957b1186b4011ef8ee58367a007')

package() {
    local top="$srcdir/linux-wallpaperengine-$pkgver-x86_64"
    install -dm755 "$pkgdir/usr/bin" "$pkgdir/usr/lib/linux-wallpaperengine" "$pkgdir/usr/share/linux-wallpaperengine"
    install -m755 "$top"/bin/* "$pkgdir/usr/bin/"
    cp -a "$top"/lib/linux-wallpaperengine/. "$pkgdir/usr/lib/linux-wallpaperengine/"
    cp -a "$top"/share/linux-wallpaperengine/. "$pkgdir/usr/share/linux-wallpaperengine/"
    install -Dm644 "$top/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    cp -r --no-preserve=mode,ownership "$top/LICENSES" "$pkgdir/usr/share/licenses/$pkgname/"
}
