# Maintainer: AzPepoze
# Builds the current git checkout with xmake (same steps as packaging/arch/PKGBUILD).

pkgname=linux-wallpaperengine-azpepoze-git
pkgver=0.3.2
pkgrel=1
pkgdesc="Plays Wallpaper Engine projects as animated wallpapers on Linux (git build)"
arch=('x86_64')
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
    'ffmpeg'
    'cjson'
    'lz4'
    'shader-slang'
)
optdepends=('qt6-webengine: web wallpapers')
makedepends=('xmake' 'clang' 'lld' 'pkgconf' 'git' 'wayland-protocols' 'qt6-webengine')
provides=('linux-wallpaperengine')
conflicts=('linux-wallpaperengine')
source=("$pkgname::git+$url.git")
sha256sums=('SKIP')

pkgver() {
    cd "$srcdir/$pkgname"
    local version
    version="$(<VERSION)"
    printf "%s.r%s.g%s" "$version" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

prepare() {
    cd "$srcdir/$pkgname"
    git submodule update --init
}

build() {
    cd "$srcdir/$pkgname"
    xmake f -P . -m release -y
    xmake build -P .
}

package() {
    cd "$srcdir/$pkgname"
    xmake install -P . --root -o "$pkgdir/usr" linux-wallpaperengine linux-wallpaperengine-webrender mpris wayland x11
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    cp -r --no-preserve=mode,ownership LICENSES "$pkgdir/usr/share/licenses/$pkgname/"
}
