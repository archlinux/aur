# Maintainer: Kira <[@kira](https://dev.kira-linux.org/kira)>

pkgname=kira-blk-settings
pkgver=1.1.0
pkgrel=1
pkgdesc="Config to make VFS work more adequate, especially with USB Flash drives."
arch=('any')
license=('GPL3')
url="https://dev.kira-linux.org/kira-linux-packages/kira-blk-settings"

source=(
    '66-kira-vfs.conf'
    '60-kira-ioschedulers.rules'
)

sha384sums=('23de8f13fcf1bdac9fb6e39cbfb5105e915ede738058f9ed113f33fde96b545a53204fe99a73bb28385ebd86f68dcb34'
            '49eada174af9f4665cb52d51ce933a7e1848cd507c80435f893aaf6dfe4abc358d1d5182abb6e040edb5028b3cd06eea')

package() {
    install -Dm0644 "$srcdir/66-kira-vfs.conf"   "$pkgdir/etc/sysctl.d/66-kira-vfs.conf"
    install -Dm0644 "$srcdir/60-kira-ioschedulers.rules"   "$pkgdir/etc/udev/rules.d/60-kira-ioschedulers.rules"
}
