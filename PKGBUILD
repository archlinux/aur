# Maintainer: Aleksandr Ryzhkov <nietonchique@users.noreply.github.com>
# Prebuilt binary from the GitHub release tarball produced by
# .github/workflows/release.yml. For a source build see the -git variant.
_pkgname=aoostar-lcd
pkgname=${_pkgname}-bin
pkgver=1.3.0
pkgrel=1
pkgdesc='Glanceable front-panel status display for the AOOSTAR WTR MAX home server'
arch=('x86_64')
url='https://github.com/nietonchique/aoostar-lcd'
if (( $(vercmp "$pkgver" 1.2.0) > 0 )); then
  license=('LicenseRef-MITNC-1.0 AND (MIT OR Apache-2.0) AND OFL-1.1')
else
  license=('MIT' 'Apache')
fi
depends=('glibc' 'gcc-libs' 'systemd-libs')
optdepends=('smartmontools: disk temperatures and SMART health data'
            'zfs-utils: ZFS pool usage page'
            'nvidia-utils: GPU telemetry via nvidia-smi'
            'docker: container CPU/RAM statistics')
provides=("${_pkgname}=${pkgver}")
conflicts=("${_pkgname}")
backup=('etc/aoostar-lcd.toml')
# Keep each release in a separate makepkg cache entry.
source=("${_pkgname}-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz::${url}/releases/download/v${pkgver}/${_pkgname}-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
sha256sums=('e1044419b550f203213e114be7f0dd41be2d139caa68f4114ba87b2a530cd287')

# No build(): nothing to compile, no makedepends. The tarball carries a
# top-level dir that makepkg extracts into $srcdir automatically.
package() {
  cd "${_pkgname}-v${pkgver}-x86_64-unknown-linux-gnu"

  install -Dm755 aoostar-lcd       "${pkgdir}/usr/bin/aoostar-lcd"
  install -Dm644 aoostar-lcd.service "${pkgdir}/usr/lib/systemd/system/aoostar-lcd.service"
  # pacman protects /etc: modified files are kept on upgrade, the new one
  # lands as /etc/aoostar-lcd.toml.pacnew (declared via backup=()).
  install -Dm644 config.example.toml "${pkgdir}/etc/aoostar-lcd.toml"

  install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  local notices="${pkgdir}/usr/share/licenses/${pkgname}"
  if (( $(vercmp "$pkgver" 1.2.0) > 0 )); then
    install -Dm644 LICENSE "$notices/LICENSE"
    install -Dm644 -t "$notices/asterctl-lcd" asterctl-lcd/LICENSE-{MIT,APACHE}
    install -Dm644 -t "$notices/fonts" fonts/OFL{,-Noto}.txt
  else
    install -Dm644 -t "$notices" LICENSE-MIT LICENSE-APACHE
  fi
}
