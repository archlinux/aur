# Maintainer: le0nxx <le0nxx@users.noreply.github.com>
# Maintainer: AlphaJack <alphajack at tuta dot io>

pkgname=larpcity-bin
_pkgbase=larpcity
pkgver=1.4rc3
pkgrel=1
pkgdesc='Xbox Series compatibility layer that runs the title through Wine/Proton (LarpCity, Linux/Proton build)'
arch=('x86_64')
url='https://larpcity.xyz'
license=('GPL-3.0-or-later')
depends=('bash' 'hicolor-icon-theme' 'umu-launcher' 'vulkan-driver' 'winetricks' 'cabextract' 'python' 'python-pyqt6')
optdepends=(
  'proton-ge-custom-bin>=1:GE_Proton11_16: Proton runtime (alternatively Proton Experimental from Steam)'
  'mangohud: FPS/CPU/GPU overlay, enabled with MANGOHUD=1'
  'xdg-utils: open folders from larpcity-config'
)
provides=("$_pkgbase")
conflicts=("$_pkgbase" "$_pkgbase-git")
options=(!strip !debug)

# pkgver 1.4rc3 -> tag v1.4-rc.3, asset larp-v1.4-linux-rc.3-linux-FULL.zip
_ver=${pkgver%%rc*}
_rc=${pkgver#"$_ver"}
_rc=${_rc:+-rc.${_rc#rc}}
_tag="v${_ver}${_rc}"
_zip="larp-v${_ver}-linux${_rc}-linux-FULL.zip"

source=(
  "$_zip::https://git.larpcity.xyz/larpcity/larp/releases/download/$_tag/$_zip"
  'larpcity.sh'
  'larpcity-config.py'
  'larpcity.desktop'
  'larpcity-config.desktop'
  'larpcity.svg'
  'larpcity-256.png'
)
sha256sums=(
  '64575c5360f0e36368c69114643c394faf5f88088a3dbe25aa0573cc6a3f3bec'
  'SKIP'
  'SKIP'
  'SKIP'
  'SKIP'
  'SKIP'
  'SKIP'
)

package() {
  install -dm755 "$pkgdir/opt/$_pkgbase"
  bsdtar -xf "$srcdir/$_zip" -C "$pkgdir/opt/$_pkgbase" --strip-components=1

  # the zip ships group-writable files
  chmod -R go-w "$pkgdir/opt/$_pkgbase"
  chmod 755 "$pkgdir/opt/$_pkgbase/linux/"*.sh
  chmod 644 "$pkgdir/opt/$_pkgbase/linux/config.example.env"

  install -Dm755 "$srcdir/larpcity.sh" "$pkgdir/usr/bin/$_pkgbase"
  install -Dm755 "$srcdir/larpcity-config.py" "$pkgdir/usr/bin/$_pkgbase-config"
  install -Dm644 "$srcdir/larpcity.desktop" "$pkgdir/usr/share/applications/$_pkgbase.desktop"
  install -Dm644 "$srcdir/larpcity-config.desktop" "$pkgdir/usr/share/applications/$_pkgbase-config.desktop"
  install -Dm644 "$srcdir/larpcity.svg" "$pkgdir/usr/share/icons/hicolor/scalable/apps/$_pkgbase.svg"
  install -Dm644 "$srcdir/larpcity-256.png" "$pkgdir/usr/share/icons/hicolor/256x256/apps/$_pkgbase.png"

  install -Dm644 "$pkgdir/opt/$_pkgbase/LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
