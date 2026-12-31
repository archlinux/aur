# Maintainer: ParticleG <particle_g@outlook.com>

pkgname=uuplugin-netns
pkgver=1.1.0
pkgrel=1
pkgdesc='Run the UU accelerator and selected games in their own network namespace, leaving host routing (e.g. a Clash TUN) alone'
arch=('any')
url='https://github.com/ParticleG/uuplugin-netns'
license=('0BSD')
depends=('bash' 'coreutils' 'dhcpcd' 'iproute2' 'sed' 'sudo' 'systemd' 'util-linux' 'uuplugin-bin')
backup=('etc/uuplugin-netns.conf')
install=uuplugin-netns.install
source=('uuplugin-netns.sh'
        'uuplugin-netns.conf'
        'uuplugin-netns.service'
        'uuplugin-netns-dhcp.service'
        '10-netns.conf'
        'uu-run'
        'LICENSE')
sha256sums=('d4767a2e8e57c34d529deb2d97e0c52a7344521f63f66b7127d0de2bbd42aca3'
            '29f6075f43c368b8f1f370ef7eaafd2491d6d421e8115d46a24a26c9b3c1bf06'
            '74654100996eaa9fb6c027b198a6e1959164a751cd158817e5a2f43147a3b6d8'
            'e8ab1b6cefbe8f30e3daf059307e45b9bd3db5a1eab04bce640c809031488079'
            '1c7518546868e21c37456aefd1ccc2f4a415d90cf3b6cdca35c6b12addec2c38'
            '3fd4a2c9680395078b637236f085db36597f0fec191a699d36c36360dd253c9b'
            'c83758694e3af4606b8b47f3d1dc215fc30357ecd3ad2c00ae0639e4f3d2d7b6')

package() {
  install -Dm755 uuplugin-netns.sh "$pkgdir/usr/lib/uuplugin-netns/uuplugin-netns"
  install -Dm755 uu-run -t "$pkgdir/usr/bin"
  install -Dm644 uuplugin-netns.conf -t "$pkgdir/etc"
  install -Dm644 uuplugin-netns.service uuplugin-netns-dhcp.service -t "$pkgdir/usr/lib/systemd/system"
  install -Dm644 10-netns.conf -t "$pkgdir/usr/lib/systemd/system/uuplugin.service.d"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
