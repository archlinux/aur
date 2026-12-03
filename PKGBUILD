# Maintainer: Manuel Wiesinger <m {you know what belongs here} mmap {and here} at>

_srcname=libretiny
pkgname=ltchiptool-data
pkgver=1.4.0
# lightweight tag -> tag is not signed, only the commit
_commit=c81bc9cef83ffd42fcffce32b8b08793b2400b9f
pkgrel=2
pkgdesc="LibreTiny board/family data snapshot for ltchiptool"
arch=('any')
url="https://docs.libretiny.eu"
license=('MIT')
makedepends=('git' 'python')
validpgpkeys=('A874B6246D23954F506CC60C43037AC62A600562') # Kuba Szczodrzyński <kuba [this: @] szczodrzynski [and a dot] pl>
source=("${_srcname}-${pkgver}::git+https://github.com/libretiny-eu/libretiny.git#commit=$_commit?signed")
b2sums=('cf2b34b3a826ecf7d76595e38a6b408e688ff09b11d1744efe3a577a80ffba8b3a2f8e62bbf60c6c452f22d323b60b10ba60765c4e5615ea9281196aabd1ee38')

package()
{
    cd $_srcname-$pkgver
    local python_site=$(python -c 'import site; print(site.getsitepackages()[0])')
    local dst=$pkgdir/$python_site/ltchiptool

    install -Dm644 platform.json -t $dst/
    install -Dm644 families.json -t $dst/

    find boards/ -name \*.json -exec install -Dm644 {} $dst/{} \;

    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/MIT"
}
