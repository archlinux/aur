# Maintainer: Project maintainers
pkgname=refind-btrfs-snapshots-bin
pkgver=0.2.2
pkgrel=1
pkgdesc='Boot entry generator for Btrfs snapshots in rEFInd'
url=https://github.com/jmylchreest/refind-btrfs-snapshots
arch=(aarch64 x86_64)
license=(GPL-3.0-or-later)
depends=(btrfs-progs util-linux)
provides=(refind-btrfs-snapshots)
conflicts=(refind-btrfs-snapshots)
backup=(etc/refind-btrfs-snapshots.yaml)

source_aarch64=(refind-btrfs-snapshots-bin-0.2.2-aarch64-0::https://github.com/jmylchreest/refind-btrfs-snapshots/releases/download/v0.2.2/refind-btrfs-snapshots-linux-arm64)
sha256sums_aarch64=(8c3b260387e5be8a129989af60ab4014adebb8afd3261ff0946082af9b2b2337)

source_x86_64=(refind-btrfs-snapshots-bin-0.2.2-x86_64-0::https://github.com/jmylchreest/refind-btrfs-snapshots/releases/download/v0.2.2/refind-btrfs-snapshots-linux-amd64)
sha256sums_x86_64=(249d85ba8437afc1523165bdd0b3a8bed05b151306b442f73e20c1580cb726e5)

source=(refind-btrfs-snapshots-bin-0.2.2-extra0::https://raw.githubusercontent.com/jmylchreest/refind-btrfs-snapshots/v0.2.2/configs/refind-btrfs-snapshots.yaml refind-btrfs-snapshots-bin-0.2.2-extra1::https://github.com/jmylchreest/refind-btrfs-snapshots/releases/download/v0.2.2/refind-btrfs-snapshots.service refind-btrfs-snapshots-bin-0.2.2-extra2::https://github.com/jmylchreest/refind-btrfs-snapshots/releases/download/v0.2.2/refind-btrfs-snapshots.path refind-btrfs-snapshots-bin-0.2.2-extra3::https://raw.githubusercontent.com/jmylchreest/refind-btrfs-snapshots/v0.2.2/LICENSE)
sha256sums=(84cb402634172150c058086453d3e59b4c06d358915ebf95f519d963521819b1 fc411f49cb7c01cc187cab2af7bbd3325fced6e69a823779285ddfd2d8f997e0 32bee81ce37ed6fe8aecb5fa11d4fe7c7a2004d1dd22ad6d5a8908c627ff13c1 43e0c515d28e72a55a4afe9413174a3c8d14c600df93bff1df8102bed2ae0c5a)

package() {
  install -Dm644 "$srcdir/refind-btrfs-snapshots-bin-0.2.2-extra0" "$pkgdir/etc/refind-btrfs-snapshots.yaml"
  install -Dm644 "$srcdir/refind-btrfs-snapshots-bin-0.2.2-extra1" "$pkgdir/usr/lib/systemd/system/refind-btrfs-snapshots.service"
  install -Dm644 "$srcdir/refind-btrfs-snapshots-bin-0.2.2-extra2" "$pkgdir/usr/lib/systemd/system/refind-btrfs-snapshots.path"
  install -Dm644 "$srcdir/refind-btrfs-snapshots-bin-0.2.2-extra3" "$pkgdir/usr/share/licenses/refind-btrfs-snapshots-bin/LICENSE"
  install -Dm755 "$srcdir/refind-btrfs-snapshots-bin-0.2.2-${CARCH}-0" "$pkgdir/usr/bin/refind-btrfs-snapshots"
}
