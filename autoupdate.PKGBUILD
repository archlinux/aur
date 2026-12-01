# Maintainer: Moses Narrow <moe_narrow@use.startmail.com>
source PKGBUILD
# autoupdate-only rebuild: skywire-update checksum-mismatch fix (a99eda3)
pkgrel=2
# Clear inherited arch-specific sources/checksums and build function
unset source_x86_64 source_i686 source_aarch64 source_armv8 source_arm source_armv7 source_armv7l source_armv7h source_riscv64
unset sha256sums_x86_64 sha256sums_i686 sha256sums_aarch64 sha256sums_armv8 sha256sums_arm sha256sums_armv7 sha256sums_armv7l sha256sums_armv7h
unset backup _source _desktop _icon _service _script _binarchive _release_url _binaryscript _appscript
unset provides conflicts
build() { true; }
pkgname=skywire-autoupdate
pkgdesc="Skywire auto-updater: installs the latest develop binary daily (or builds from source) and updates docker deployments"
arch=('any')
depends=('skywire-bin' 'curl' 'zstd')
optdepends=('go>=1.21: source-build channels (UPDATE_CHANNEL=develop, latest or a commit)'
'docker: required for skywire-docker-update'
'docker-compose: required for skywire-docker-update')
license=('license-free')
install=skywire-autoupdate.install
_scripts=("skywire-update" "skywire-docker-update")
_services=("skywire-update.service" "skywire-docker-update.service")
_timers=("skywire-update.timer" "skywire-docker-update.timer")
source=("${_scripts[@]}" "${_services[@]}" "${_timers[@]}")
sha256sums=('59fe2b2b9ca87ae85db1bce61c0fa6ce4a02c8a7686a59a586c43e7585b6daa7'
            '94d7663bc790a7974e486bfe5e07a64c6851248e70c816d1310ba8c31b50c0cf'
            '2623526259755c4979fa7eefdbc0dee74cad7b4526735a14de608dafb4fe274d'
            '45c5cdd73839e6eae9fbda46377a5447353f315821de4707a004de1c52099b80'
            '8b37eeb9ef5b2b8b7d1057d5d6e95056f7324cb4d2ac237735b7122c97c1a7fd'
            'cc6fc91077d85643250b6c76c560e6ecf1ec9f1e677576e08998289bad2b2c94')

package() {
  _systemddir="usr/lib/systemd/system"
  mkdir -p "${pkgdir}/usr/bin"
  mkdir -p "${pkgdir}/${_systemddir}"

  for _s in "${_scripts[@]}"; do
    install -Dm755 "${srcdir}/${_s}" "${pkgdir}/usr/bin/${_s}"
  done

  for _s in "${_services[@]}"; do
    install -Dm644 "${srcdir}/${_s}" "${pkgdir}/${_systemddir}/${_s}"
  done

  for _s in "${_timers[@]}"; do
    install -Dm644 "${srcdir}/${_s}" "${pkgdir}/${_systemddir}/${_s}"
  done
}
