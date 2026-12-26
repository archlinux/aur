# Maintainer: Project maintainers
pkgname=keylightd-bin
pkgver=0.2.3
pkgrel=1
pkgdesc='Daemon and CLI for controlling Elgato Key Lights and compatible HTTP lights'
url=https://github.com/jmylchreest/keylightd
arch=(aarch64 x86_64)
license=(MIT)
provides=(keylightd)
conflicts=(keylightd)

source_aarch64=(keylightd-bin-0.2.3-aarch64-keylightd_0.2.3_linux_arm64.tar.gz::https://github.com/jmylchreest/keylightd/releases/download/v0.2.3/keylightd_0.2.3_linux_arm64.tar.gz keylightd-bin-0.2.3-aarch64.spdx.json::https://github.com/jmylchreest/keylightd/releases/download/v0.2.3/keylightd_0.2.3_linux_arm64_sbom.spdx.json)
sha256sums_aarch64=(006d44d5df49cfea98261566b30ffc67fc31b202185972df4f20d4c22e212210 4d80fce66d63973790503f5f057b36ffdae9ad40eaef755daf06eaf0e663cfa5)

source_x86_64=(keylightd-bin-0.2.3-x86_64-keylightd_0.2.3_linux_amd64.tar.gz::https://github.com/jmylchreest/keylightd/releases/download/v0.2.3/keylightd_0.2.3_linux_amd64.tar.gz keylightd-bin-0.2.3-x86_64.spdx.json::https://github.com/jmylchreest/keylightd/releases/download/v0.2.3/keylightd_0.2.3_linux_amd64_sbom.spdx.json)
sha256sums_x86_64=(1581c59e7881b0853498afc8deaa482f2c9fe6e5c49574bb999c3a775581540b f72cba55d269de83e0e4e9d042dc4db7f329140427d194d3e562803dcfcf4ddc)

package() {
  install -Dm755 "$srcdir/keylightd" "$pkgdir/usr/bin/keylightd"
  install -Dm755 "$srcdir/keylightctl" "$pkgdir/usr/bin/keylightctl"
  install -Dm644 "$srcdir/contrib/systemd/keylightd.service" "$pkgdir/usr/lib/systemd/system/keylightd.service"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/keylightd-bin/LICENSE"
  install -Dm644 "$srcdir/README.md" "$pkgdir/usr/share/doc/keylightd-bin/README.md"
  install -Dm644 "$srcdir/keylightd-bin-0.2.3-${CARCH}.spdx.json" "$pkgdir/usr/share/doc/keylightd-bin/sbom.spdx.json"
  install -dm755 "$pkgdir/usr/lib/sysusers.d"
  printf '%s' 'u keylightd - "Key Light Daemon" /var/lib/keylightd
g keylightd -
' > "$pkgdir/usr/lib/sysusers.d/keylightd.conf"
}
