# Maintainer: Ivan Potiienko (xxanqw)
pkgname=gtasa-open-downgrader-bin
pkgver=0.3.2
pkgrel=1
pkgdesc='Downgrade GTA San Andreas and manage mods and multiplayer clients'
arch=('x86_64')
url='https://github.com/xxanqw/gtasa-open-downgrader'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libglvnd' 'libx11' 'libxcursor' 'libxi'
         'libxinerama' 'libxkbcommon' 'libxrandr' 'libxxf86vm' 'wayland' 'xz')
provides=('gtasa-open-downgrader')
conflicts=('gtasa-open-downgrader')
options=('!strip' '!debug')
source=("gtasa-open-downgrader-${pkgver}-linux-x86_64.tar.gz::$url/releases/download/v0.3.2/gtasa-open-downgrader-linux-x86_64.tar.gz")
sha256sums=('83d66d640ef63b792aa4606fbeb25f6123053dbdfcba2e872f7a398d15ab64de')

package() {
    cd "$srcdir/gtasa-open-downgrader"
    bash packaging/arch/install-package.sh "$pkgdir" "$pkgname"
}
