# Maintainer: fr0stb1rd <fr0stb1rd@proton.me>

pkgname=silkroad-linux-runtime-bin
_pkgname=silkroad-linux-runtime
pkgver=1.0.2
pkgrel=1
pkgdesc='Silkroad Online compatibility layer and native launcher for Linux, prebuilt binaries'
arch=('x86_64')
url='https://github.com/leylabuyuk/silkroad-linux-runtime'
license=('MIT')
depends=(
    'glibc' 'gcc-libs' 'wine'
    'vulkan-icd-loader' 'vulkan-driver'
    # libraries used by the downloaded wine-sro-custom runner
    'libx11' 'libxext' 'libxcomposite' 'libxcursor' 'libxfixes' 'libxi'
    'libxinerama' 'libxrandr' 'libxrender' 'libxft' 'libgl' 'fontconfig' 'freetype2'
    'alsa-lib' 'libpulse' 'systemd-libs'
    # tools called at runtime
    'curl' 'tar' 'xz' 'util-linux' 'xorg-setxkbmap' 'xorg-xrandr'
    'ttf-liberation'
)
optdepends=(
    'zenity: file picker for sro-launcher'
    'kdialog: KDE file picker for sro-launcher'
    'xorg-xwayland: required on Wayland sessions'
    'vulkan-tools: vulkaninfo GPU diagnostics'
    'winetricks: optional extra runtime DLLs'
    'xdg-utils: .exe file association'
)
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
options=('!strip' '!debug')
source_x86_64=("$url/releases/download/v$pkgver/$_pkgname-$pkgver-x86_64-linux.tar.gz")
sha256sums_x86_64=('6876a521a6ed696201bcfba9cedd3eb83a73f230f4a00dff6d2048da119f8a07')

package() {
  cd "$srcdir/$_pkgname-$pkgver-x86_64-linux"

  install -Dm755 -t "$pkgdir/usr/bin" sro-launcher sro-runtime sro-router sro-splash
  install -Dm644 -t "$pkgdir/usr/share/$_pkgname" sro-injector.exe
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE LICENSE-JellyBitz-SilkroadLauncher.txt

  install -Dm644 -t "$pkgdir/usr/share/applications" "$_pkgname.desktop" sro-router.desktop
  install -Dm644 "$_pkgname.png" \
    "$pkgdir/usr/share/icons/hicolor/256x256/apps/$_pkgname.png"

  # AppStream expects the file name to match the component ID
  install -Dm644 "$_pkgname.appdata.xml" \
    "$pkgdir/usr/share/metainfo/io.github.halillcam.silkroad_linux_runtime.metainfo.xml"
}
