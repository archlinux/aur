# Maintainer: neko_ayaya
# Maintainer: liblaf <30631553+liblaf@users.noreply.github.com>

pkgname=mihomo-smart-bin
pkgver=1.19.37.alpha.smart.r4955.gff00ee3
pkgrel=1
_commit=ff00ee3
pkgdesc='Mihomo proxy kernel with the Smart policy group and the large LightGBM model (x86-64-v3)'
arch=('x86_64')
url='https://github.com/vernesong/mihomo'
license=('GPL-3.0-or-later')
provides=('mihomo' 'clash-meta')
conflicts=('mihomo' 'clash-meta')
backup=('etc/mihomo/config.yaml')
options=('!strip' '!debug')
source=(
  "mihomo-${_commit}.pkg.tar.zst::https://github.com/vernesong/mihomo/releases/download/Prerelease-Alpha/mihomo-linux-amd64-v3-alpha-smart-${_commit}.pkg.tar.zst"
  "Model-large-${pkgver}-${pkgrel}.bin::https://github.com/vernesong/mihomo/releases/download/LightGBM-Model/Model-large.bin"
)
noextract=("mihomo-${_commit}.pkg.tar.zst")
sha256sums=('6d79f4ef98919c2ac215b73aab944d4a4f96f088d9d1568c4fed22ee762ace5f'
            '832920df1290454710dd04aa4c7d4b5324edfd7816a7c9ad2272708b5d5a13a8')

package() {
  # Upstream's archive includes a standard GPLv3 file under licenses/mihomo and a
  # template unit mihomo@.service identical to mihomo.service (ignoring %i).
  bsdtar --exclude='usr/share/licenses' --exclude='usr/lib/systemd/system/mihomo@.service' \
    -xf "mihomo-${_commit}.pkg.tar.zst" -C "${pkgdir}" usr etc
  rmdir --ignore-fail-on-non-empty "${pkgdir}/usr/share"
  # mihomo loads the Smart model from its configuration directory.
  install -Dm644 "Model-large-${pkgver}-${pkgrel}.bin" "${pkgdir}/etc/mihomo/Model.bin"
}
