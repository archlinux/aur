# Maintainer: FengYing1314 <https://github.com/FengYing1314>
# Contributor: panxuc

pkgname=fcitx5-wetypex-next-bin
pkgver=3.0.4.702
pkgrel=4
pkgdesc='WeTypeX-Next compatibility layer for Fcitx5 (prebuilt, original runtime downloaded separately)'
arch=('x86_64' 'aarch64')
url='https://github.com/FengYing1314/WeTypeX-Next'
license=('MIT' 'ISC' 'BSD-2-Clause' 'curl' 'Apache-2.0 WITH LLVM-exception')
provides=("fcitx5-wetypex-next=$pkgver" "fcitx5-wetypex=$pkgver")
conflicts=('fcitx5-wetypex-next' 'fcitx5-wetypex')
options=('!strip' '!debug')
install=fcitx5-wetypex.install
depends=('fcitx5>=5.1.9' 'fcitx5-qt' 'libime>=1.1.15' 'libc++' 'json-c' 'bubblewrap'
         'util-linux' 'python' 'python-fonttools' 'python-pillow' 'fontconfig' 'wayland'
         'qt6-base' 'qt6-svg' 'qt6-webengine' 'layer-shell-qt' 'wl-clipboard' 'pipewire'
         'ffmpeg' 'opencc' 'libnotify' 'polkit')
depends_x86_64=('curl>=8.9' 'libcurl.so')
depends_aarch64=('curl' 'libssl.so' 'libcrypto.so')
optdepends=('fcitx5-configtool: manage input methods'
            'qemu-user: original-engine compatibility for CPUs missing required instructions'
            'zenity: update installation dialog when notification actions are unavailable'
            'kdialog: KDE update installation dialog when notification actions are unavailable')

_release="$pkgver-${pkgrel%%.*}"
_native_package=fcitx5-wetypex-next
_source="$url/releases/download/v$_release/$_native_package-$_release"
source_x86_64=("$_source-x86_64.pkg.tar.zst")
source_aarch64=("$_source-aarch64.pkg.tar.zst")
sha256sums_x86_64=('3b623ceaeb88292958e167ccf3b3a867ed23c822532f203e2358fa200a5c2d35')
sha256sums_aarch64=('3903e571fcc01b616fd3edc20ba40b853c109c770568374e89cba0cb9a47ccf7')
noextract=("${source_x86_64[0]##*/}" "${source_aarch64[0]##*/}")

package() {
    bsdtar -xf "$srcdir/$_native_package-$_release-$CARCH.pkg.tar.zst" -C "$pkgdir" usr

    ln -s fcitx5-wetypex "$pkgdir/usr/share/licenses/$pkgname"

    # 仅将适配层更新交给 AUR，保留原版核心更新和回退。
    local updater="$pkgdir/usr/bin/fcitx5-wetypex-update"
    grep -qx 'PACKAGE_UPDATES = True' "$updater"
    sed -i 's/^PACKAGE_UPDATES = True$/PACKAGE_UPDATES = False/' "$updater"
}
