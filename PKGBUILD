# Maintainer: le0nxx <le0nxx@users.noreply.github.com>
# Maintainer: AlphaJack <alphajack at tuta dot io>

pkgname=larpcity-bin
_pkgbase=larpcity
pkgver=1.4.4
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
sha256sums=('bfc0eeb725b4636fe48921cc0229360ba08d21327249b7a791a041768010ac19'
            'da92fbf1b40ca75f142c202e5f37e313752130d1996aa1f109ad377418d2d927'
            '61d30d390322bd004e698813df8e686f6494788688e8786cdbae1bdaad1cc28c'
            '0a1eeb1fed3763cba3e4a4880b3b31147bcc5ba28469b109db9e1dc20849b0d8'
            '7c71edd69aa281b6b20b3001fa25fd623dfce58068c4bae0f9f24bc11394452c'
            'ce2f621ba32b20817613918780c136517231b0ff42565b104f27d5e34386105d'
            '446cadbd7b2e07da41d2c9ceefb730617b0c77f2dda507e3ed237f49847da327')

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
