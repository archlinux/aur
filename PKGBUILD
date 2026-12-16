# Maintainer: Mark Weiman <mark.weiman@markzz.com>
# Contributor: hdhoang <arch@hdhoang.space>

pkgname=nginx-mod-fancyindex
_nginxver=$(pacman -Si nginx | grep Version | awk '{print $3}' | sed 's|\([^-]*\).*|\1|')
_fancyindexver=0.6.0
pkgver=${_fancyindexver}+${_nginxver}
pkgrel=1
_modname="${pkgname#nginx-mod-}"

pkgdesc='Fancy indexes module for the Nginx web server'
arch=('i686' 'x86_64')
depends=("nginx=${_nginxver}")
makedepends=("nginx-src=${_nginxver}")
url="https://github.com/aperezdc/ngx-fancyindex"
license=('BSD')

source=(https://github.com/aperezdc/ngx-$_modname/archive/v${_fancyindexver}.tar.gz
)
validpgpkeys=(B0F4253373F8F6F510D42178520A9993A1C052F8) # Maxim Dounin <mdounin@mdounin.ru>
md5sums=('b3ea4d8125e9557951b1d4c0e540c74f')

prepare() {
  cp -r /usr/src/nginx .
}

build() {
  cd "$srcdir"/nginx
  ./configure --with-compat --add-dynamic-module=../ngx-$_modname-${_fancyindexver}
  make modules
}

package() {
  install -Dm644 "$srcdir/"ngx-$_modname-${_fancyindexver}/LICENSE \
                 "$pkgdir"/usr/share/licenses/$pkgname/LICENSE

  cd "$srcdir"/nginx/objs
  for mod in *.so; do
    install -Dm755 $mod "$pkgdir"/usr/lib/nginx/modules/$mod
  done
}

