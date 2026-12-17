# Maintainer: Juliano Paiva Junho <jjunho at gmail dot com>
# SPDX-License-Identifier: 0BSD
pkgname=antigravity-autoupdate
pkgver=1.0
pkgrel=1
pkgdesc='Google Antigravity Desktop with automatic twice-daily updates'
arch=('x86_64')
url='https://github.com/jjunho/antigravity-autoupdate'
license=('0BSD' 'LicenseRef-Google-Antigravity')
depends=('python>=3.12' 'systemd' 'ca-certificates' 'bash' 'coreutils' 'util-linux' 'shadow'
         'alsa-lib' 'at-spi2-core' 'cairo' 'dbus' 'expat' 'glib2' 'glibc' 'gtk3'
         'libcups' 'libx11' 'libxcb' 'libxcomposite' 'libxdamage' 'libxext' 'libxfixes'
         'libxkbcommon' 'libxrandr' 'mesa' 'nspr' 'nss' 'pango' 'systemd-libs')
provides=('antigravity')
conflicts=('antigravity' 'antigravity-bin')
options=('!strip' '!debug')
install=antigravity-autoupdate.install
source=('antigravity-update'
        'antigravity'
        'antigravity-update.service'
        'antigravity-update.timer'
        'antigravity.desktop'
        'antigravity.png'
        'antigravity-autoupdate.install'
        'README.md'
        'LICENSE'
        'test_antigravity_update.py'
        'test_antigravity_setup.py'
        'antigravity-update.sysusers'
        'antigravity-update.tmpfiles')
sha256sums=('2ca3f4da2715bee2160389d11df5fbfbed5c5c9f5fb49838a9413dbf9e29c449'
            '3ee7e22e1ed16d5b37771b4262d8aeadf659c7317a3fbee3a488c87b39f835ce'
            '33144b9e81d42bbaf7f52b2f74b7f2599c621650d73328357c53c240de24763f'
            '48f522d1965945b6522247db8f3a9c48e6bb3054d06ed33efa239e6d2cc169be'
            'c3571fdba19417326981e182f8a3caa7f06874659caea3b96fb3468b2952ec2d'
            'b27f0e4a6f14f491ba31bb24533a1f43c677362b12a0744a53fdd09d7c785317'
            '4944d62859209ad36f19f0a9bb4224e34534195c4cb0e423ab9fc26857c53232'
            '5bd2524d1653fbf5971ddee0a6b891eb9186c1d0e95d23d8b6d27dfa9e439b32'
            '6668196519d52d349278e9b272ec3751aeb50d29a688a0eec45b3caae11b7159'
            '351d2822430e5d3deb9af4c1eccceb38cd16ceaacbcd68bb6be302c68e65f3f7'
            '3251fb88ee7f50804a67ece458836f1b9bfe8792212560654e8c8d974f959617'
            '16544136ae088be42ae93f03e2bf8651c846ce58b230c8299eb6f2dc2b8dcc02'
            '88a56b43226c2dd7a74d414374c226fa497dd076538f4e1af755add9f3c56952')

prepare() {
  # Fetch latest metadata on every build, not a cached "latest" archive.
  python -B - <<'PY'
from pathlib import Path
import runpy

root = Path('app').resolve()
root.mkdir(exist_ok=True)
runpy.run_path('antigravity-update')['update'](root)
PY
}

check() {
  python -B -m unittest discover -p 'test_*.py'
}

package() {
  local release
  release=$(readlink app/current)
  install -d "$pkgdir/usr/lib/$pkgname"
  cp -a "app/$release" "$pkgdir/usr/lib/$pkgname/$release"
  ln -s "$release" "$pkgdir/usr/lib/$pkgname/bundled"
  install -Dm644 antigravity.png \
    "$pkgdir/usr/share/icons/hicolor/512x512/apps/antigravity.png"
  install -Dm644 "app/current/LICENSE.electron.txt" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE.electron.txt"
  install -Dm755 antigravity-update "$pkgdir/usr/lib/$pkgname/antigravity-update"
  install -Dm755 antigravity "$pkgdir/usr/bin/antigravity"
  install -Dm644 antigravity-update.service \
    "$pkgdir/usr/lib/systemd/system/antigravity-update.service"
  install -Dm644 antigravity-update.timer \
    "$pkgdir/usr/lib/systemd/system/antigravity-update.timer"
  install -Dm644 antigravity-update.sysusers \
    "$pkgdir/usr/lib/sysusers.d/$pkgname.conf"
  install -Dm644 antigravity-update.tmpfiles \
    "$pkgdir/usr/lib/tmpfiles.d/$pkgname.conf"
  install -Dm644 antigravity.desktop \
    "$pkgdir/usr/share/applications/antigravity.desktop"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
