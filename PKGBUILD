# Maintainer: archelinux maintainers (https://github.com/archelinux/archelinux/issues)
pkgname=arche-swayfx
pkgver=1.0.0
pkgrel=10
pkgdesc='Rounded window corners and dark app preference for the archelinux Sway session'
arch=('any')
url='https://github.com/archelinux/archelinux'
license=('GPL-3.0-only')
depends=('swayfx' 'gsettings-desktop-schemas')
backup=('etc/sway/config.d/90-arche-corners.conf')
source=('90-arche-corners.conf::https://raw.githubusercontent.com/archelinux/archelinux/79310ce61a2326e2a1b5bc5093c576beda77a40d/pkgs/arche-swayfx/90-arche-corners.conf'
        '90_arche-dark.gschema.override::https://raw.githubusercontent.com/archelinux/archelinux/79310ce61a2326e2a1b5bc5093c576beda77a40d/pkgs/arche-swayfx/90_arche-dark.gschema.override')
sha256sums=('8f74ac6b40568ba48e95f97b9f0108b296919ea6a135eaa9368d395bb419d46d'
            '2d9c3360c076e738f763e28962f7243087312bbdaf02cc8980ccedb9e7db2ec9')

package() {
  install -Dm644 "$srcdir/90-arche-corners.conf" "$pkgdir/etc/sway/config.d/90-arche-corners.conf"
  # archelinux Sway prefers dark apps; other desktops keep their own default.
  install -Dm644 "$srcdir/90_arche-dark.gschema.override" "$pkgdir/usr/share/glib-2.0/schemas/90_arche-dark.gschema.override"
}
