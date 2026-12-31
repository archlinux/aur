pkgname=fengus
pkgver=1.0.0
pkgrel=1
pkgdesc="Fengus client launcher with automatic updates"
arch=('x86_64')
url="https://github.com/PortalTeam-Studios/client-update"
license=('custom:Proprietary')
depends=('fuse2')
provides=('fengus')
conflicts=('fengus')
noextract=('Fengus-Linux-x86_64.AppImage')
options=('!strip')
source=('Fengus-Linux-x86_64.AppImage::https://github.com/PortalTeam-Studios/client-update/releases/download/v${pkgver}/Fengus-Linux-x86_64.AppImage'
        'fengus-wrapper.sh'
        'fengus.desktop'
        'fengus.png'
        'LICENSE')
sha256sums=('79ea48bdb9983b68d85e332329d0845533f2dd9000710f47ac222420d43b69f9'
            '01545a7b5215de0939eaa128d92644d308300031e37fc0ba456f197a57fd3a3c'
            'c0f46b6773be9e9da773b8f798b058242d4017db4dae30000675c5423aaed6ea'
            'da42620567d7ce68f6144d64bc37002d9480026f0419fad46badcd5c8de7612e'
            '1c9c79c04802d538d5d21556ab618c4674f2b1c3605bf05de456043eb3526781')

package() {
  install -Dm755 "$srcdir/Fengus-Linux-x86_64.AppImage" "$pkgdir/opt/fengus/game.AppImage"
  install -Dm755 "$srcdir/fengus-wrapper.sh" "$pkgdir/usr/bin/fengus"
  install -Dm644 "$srcdir/fengus.desktop" "$pkgdir/usr/share/applications/com.portalteam.fengus.launcher.desktop"
  install -Dm644 "$srcdir/fengus.png" "$pkgdir/usr/share/icons/hicolor/256x256/apps/fengus.png"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/fengus/LICENSE"
}
