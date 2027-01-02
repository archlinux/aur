# Maintainer: MoetaYuko <loli at yuko.moe>

pkgname=systemd-oomd-defaults
_commit='b4099d623a78f61863fbad88d4a2019e761825f0'
pkgver=263
pkgrel=1
pkgdesc="Configuration files for systemd-oomd"
url="https://src.fedoraproject.org/rpms/systemd"
arch=('any')
license=('LGPL-2.1-or-later')
depends=('systemd')
source=("https://src.fedoraproject.org/rpms/systemd/raw/${_commit}/f/10-oomd-defaults.conf"
        "https://src.fedoraproject.org/rpms/systemd/raw/${_commit}/f/10-oomd-per-slice-defaults.conf"
        "https://src.fedoraproject.org/rpms/systemd/raw/${_commit}/f/10-oomd-app-slice-swap-defaults.conf")
sha256sums=('f7c8e9d3455bf54795063e3914956b4e15ba52f493b0f2304abef6326a80c6cb'
            '3f0d6882312affecddfdc5a204a44c34b90c573839f2a4850a26b44f528520bd'
            '060a3c732ad0c342da9472de12fb804397b26b6d189e1bdf8ea06676b8ef9baf')

package() {
  install -Dm0644 -t "$pkgdir"/usr/lib/systemd/oomd.conf.d/ 10-oomd-defaults.conf
  install -Dm0644 -t "$pkgdir"/usr/lib/systemd/system/system.slice.d/ 10-oomd-per-slice-defaults.conf
  install -Dm0644 -t "$pkgdir"/usr/lib/systemd/user/slice.d/ 10-oomd-per-slice-defaults.conf
  install -Dm0644 -t "$pkgdir"/usr/lib/systemd/user/app.slice.d/ 10-oomd-app-slice-swap-defaults.conf
}
