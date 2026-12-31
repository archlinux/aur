# Maintainer: Carlos Prieto Ortiz <prietus@live.com>

pkgname=bgmonad
pkgver=0.1.1
pkgrel=1
pkgdesc='Living wallpaper for Wayland, written and configured in Haskell'
url='https://github.com/prietus/bgmonad'
arch=('x86_64' 'aarch64')
license=('BSD-3-Clause')
# ghc: ~/.config/bgmonad/bgmonad.hs is compiled at run time, against the
# library this package also installs (like xmonad).
depends=('ghc' 'ghc-libs' 'haskell-network' 'gdk-pixbuf2')
optdepends=('rivermonad: wallpapers per workspace and the parallax between them'
            'libnotify: notifications when the configuration fails to compile')
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('addd2c74a327b508ce3f24940755ae30500111e97d062cf5d1353aa247c70ce8')

build() {
  cd $pkgname-$pkgver

  # Arch ships Haskell libraries as shared objects only: build them that
  # way, and link the user's configuration with -dynamic too.
  runhaskell Setup configure -O \
    --enable-shared \
    --enable-executable-dynamic \
    --disable-library-vanilla \
    --prefix=/usr \
    --dynlibdir=/usr/lib \
    --docdir=/usr/share/doc/$pkgname --datasubdir=$pkgname \
    --libsubdir=\$compiler/site-local/\$pkgid \
    --flags=dynamic-config \
    --ghc-option=-optl-Wl\,-z\,relro\,-z\,now \
    --ghc-option='-pie'
  runhaskell Setup build $MAKEFLAGS
  runhaskell Setup register --gen-script
  runhaskell Setup unregister --gen-script
  sed -i -r -e "s|ghc-pkg.*update[^ ]* |&'--force' |" register.sh
  sed -i -r -e "s|ghc-pkg.*unregister[^ ]* |&'--force' |" unregister.sh
}

package() {
  cd $pkgname-$pkgver

  install -Dm744 register.sh   "$pkgdir/usr/share/haskell/register/$pkgname.sh"
  install -Dm744 unregister.sh "$pkgdir/usr/share/haskell/unregister/$pkgname.sh"
  runhaskell Setup copy --destdir="$pkgdir"

  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
