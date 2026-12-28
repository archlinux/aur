# Maintainer: kralonur

pkgbase=eim-bin
pkgname=('eim-cli' 'eim-gui')
pkgver=0.23.4
pkgrel=2
arch=('x86_64' 'aarch64' 'armv7h')
url="https://github.com/espressif/idf-im-ui"
license=('Apache-2.0')
depends=('bison' 'ccache' 'cmake' 'dfu-util' 'flex' 'git' 'gperf' 'libffi' 'libusb'
         'openssl' 'python' 'python-pip' 'wget')
_gui_depends=('cairo' 'dbus' 'gdk-pixbuf2' 'glib2' 'glibc' 'gtk3' 'libgcc' 'libsoup3' 'webkit2gtk-4.1')
makedepends=('unzip')
options=('!debug' '!strip')

_release="$url/releases/download/v$pkgver"
_icon="eim-$pkgver.png::https://raw.githubusercontent.com/espressif/idf-im-ui/v$pkgver/src-tauri/icons/icon.png"
source=('eim-gui.desktop')
source_x86_64=("eim-cli-$pkgver-x86_64.zip::$_release/eim-cli-linux-x64.zip"
               "eim-gui-$pkgver-x86_64.zip::$_release/eim-gui-linux-x64.zip"
               "$_icon")
source_aarch64=("eim-cli-$pkgver-aarch64.zip::$_release/eim-cli-linux-aarch64.zip"
                "eim-gui-$pkgver-aarch64.zip::$_release/eim-gui-linux-aarch64.zip"
                "$_icon")
source_armv7h=("eim-cli-$pkgver-armv7h.zip::$_release/eim-cli-linux-armv7.zip")
# Both archives contain a file named eim. Extract each in its own package function.
noextract=("eim-cli-$pkgver-x86_64.zip" "eim-gui-$pkgver-x86_64.zip"
           "eim-cli-$pkgver-aarch64.zip" "eim-gui-$pkgver-aarch64.zip"
           "eim-cli-$pkgver-armv7h.zip")
sha256sums=('eb574ade90f636523bb00078df0b92dfd8e289c31f136af257953e689ac84d69')
sha256sums_x86_64=('11a6ade5ef9e2f4635389175942ade0541404a6da146979a6540303f4d2c0467'
                   'ddf9c4aa8a90309823df9a8279ea8b200f253535a53335de4489c7db333d77fa'
                   '780e992f87e6622361a1cb54681d4d215d8b2c0232e96f55aaa682b0ee51bc41')
sha256sums_aarch64=('805feb15de291a9db6dc184f985e99d397fafc0cc237b07db837b3d59688168c'
                    '916b4f98a2549ae042ab15304643205a290b32e6532b741dc1e4d30347395c04'
                    '780e992f87e6622361a1cb54681d4d215d8b2c0232e96f55aaa682b0ee51bc41')
sha256sums_armv7h=('30de03a0a89234bc3b866896fe7ee5da18a571e9bd0cec772f711bc58bc9406e')

_install_completions() {
  local _cmd="$1"

  "$pkgdir/usr/bin/$_cmd" completions bash > "$srcdir/$_cmd.bash"
  "$pkgdir/usr/bin/$_cmd" completions zsh > "$srcdir/$_cmd.zsh"
  "$pkgdir/usr/bin/$_cmd" completions fish > "$srcdir/$_cmd.fish"
  "$pkgdir/usr/bin/$_cmd" completions elvish > "$srcdir/$_cmd.elvish"
  "$pkgdir/usr/bin/$_cmd" completions powershell > "$srcdir/$_cmd.ps1"

  install -Dm644 "$srcdir/$_cmd.bash" "$pkgdir/usr/share/bash-completion/completions/$_cmd"
  install -Dm644 "$srcdir/$_cmd.zsh" "$pkgdir/usr/share/zsh/site-functions/_$_cmd"
  install -Dm644 "$srcdir/$_cmd.fish" "$pkgdir/usr/share/fish/vendor_completions.d/$_cmd.fish"
  install -Dm644 "$srcdir/$_cmd.elvish" "$pkgdir/usr/share/elvish/lib/$_cmd.elv"
  install -Dm644 "$srcdir/$_cmd.ps1" "$pkgdir/usr/share/powershell/Completions/$_cmd.ps1"
}

package_eim-cli() {
  pkgdesc="ESP-IDF installation manager (CLI)"
  provides=("eim=$pkgver")
  conflicts=('eim')

  unzip -p "eim-cli-$pkgver-$CARCH.zip" eim > eim-cli
  install -Dm755 eim-cli "$pkgdir/usr/bin/eim"
  _install_completions eim
}

package_eim-gui() {
  pkgdesc="ESP-IDF installation manager (GUI)"
  arch=('x86_64' 'aarch64')
  depends_x86_64=("${_gui_depends[@]}")
  depends_aarch64=("${_gui_depends[@]}" 'pango' 'xz' 'zlib')

  unzip -p "eim-gui-$pkgver-$CARCH.zip" eim > eim-gui
  install -Dm755 eim-gui "$pkgdir/usr/bin/eim-gui"
  install -Dm644 "eim-$pkgver.png" "$pkgdir/usr/share/pixmaps/eim-gui.png"
  install -Dm644 eim-gui.desktop "$pkgdir/usr/share/applications/eim-gui.desktop"
}
