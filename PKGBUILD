# Maintainer: Ondřej Hošek <ondra.hosek@gmail.com>
# Contributor: Caleb Maclennan <caleb@alerque.com>

pkgname=lib32-lua54
pkgver=5.4.9
_majorver=${pkgver%.*}
pkgrel=1
pkgdesc='Powerful lightweight programming language designed for extending applications'
arch=('x86_64')
url='https://www.lua.org/'
depends=("lua54=$pkgver" 'lib32-readline')
license=('MIT')
options=('!emptydirs')
source=(https://www.lua.org/ftp/lua-$pkgver.tar.gz
        liblua.so.patch
        paths.patch
        lua.pc
        license-from-upstream)
sha256sums=('2335b6c582a52654f94612bf10d2f4672805d05329aa6568b1d8cd9e5c6fb8e6'
            '644fba6f3e03c4d0c394d241149fc558da79d0114e7816c2a597097304249cb7'
            '88b8157d4cd7c18a64f9014db1e85895535f396b6c68c1a46a32e8e4e79b2fa0'
            '24a0f2c5fc4a415e949050ff5b021feaa9585719bb162afdc29c915c2d9a1f54'
            '142fb08b41a807b192b4b2c166696a1830a1c97967e5099ad0e579bf500e1da4')

prepare() {
  patch -d lua-$pkgver -p1 -i ../liblua.so.patch
  patch -d lua-$pkgver -p1 -i ../paths.patch
  cp -r lua-$pkgver lua++-$pkgver

  sed "s/%VER%/$_majorver/g;s/%REL%/$pkgver/g" lua.pc > lua-$pkgver/lua.pc
  sed "s/%VER%/$_majorver/g;s/%REL%/$pkgver/g;s/-llua/-llua++/g" lua.pc > lua++-$pkgver/lua.pc
  sed -e "s:llua:llua$_majorver:" -e "s:/include:/include/lua$_majorver:" -i lua{,++}-$pkgver/lua.pc
  sed -r -e "/^LUA_(SO|A|T)=/ s/lua/lua$_majorver/" -e "/^LUAC_T=/ s/luac/luac$_majorver/" -i lua{,++}-$pkgver/src/Makefile
}

build() {
  cd lua-$pkgver

  make MYCFLAGS="$CFLAGS -m32 -fPIC" MYLDFLAGS="$LDFLAGS -m32" linux-readline

  cd ../lua++-$pkgver

  make MYCFLAGS="$CXXFLAGS -m32 -fPIC" MYLDFLAGS="$LDFLAGS -m32" CC=g++ LUA_A=liblua++$_majorver.a LUA_SO=liblua++$_majorver.so linux-readline
}

package() {
  cd lua-$pkgver

  make \
    TO_BIN="lua$_majorver luac$_majorver" \
    TO_LIB="liblua$_majorver.so liblua$_majorver.so.$_majorver liblua$_majorver.so.$pkgver" \
    INSTALL_DATA='cp -d' \
    INSTALL_TOP="$pkgdir"/usr \
    INSTALL_LIB="$pkgdir"/usr/lib32 \
    INSTALL_INC="$pkgdir/usr/include/lua$_majorver" \
    INSTALL_MAN="$pkgdir"/usr/share/man/man1 \
    install

  install -Dm644 lua.pc "$pkgdir"/usr/lib32/pkgconfig/lua54.pc
  ln -sf lua54.pc "$pkgdir/usr/lib32/pkgconfig/lua$_majorver.pc"
  ln -sf lua54.pc "$pkgdir/usr/lib32/pkgconfig/lua-$_majorver.pc"

  install -Dm644 ../license-from-upstream "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

  ln -s liblua$_majorver.so "$pkgdir"/usr/lib32/liblua.so.$_majorver
  ln -s liblua$_majorver.so "$pkgdir"/usr/lib32/liblua.so.$pkgver

  cd ../lua++-$pkgver
  make \
    TO_BIN="lua$_majorver luac$_majorver" \
    TO_LIB="liblua++$_majorver.so liblua++$_majorver.so.$_majorver liblua++$_majorver.so.$pkgver" \
    INSTALL_BIN=null INSTALL_INC=null INSTALL_MAN=../null \
    INSTALL_DATA='cp -d' \
    INSTALL_TOP="$pkgdir"/usr \
    INSTALL_LIB="$pkgdir"/usr/lib32 \
    install

  install -Dm644 lua.pc "$pkgdir"/usr/lib32/pkgconfig/lua++54.pc
  ln -sf lua++54.pc "$pkgdir"/usr/lib32/pkgconfig/lua++$_majorver.pc
  ln -sf lua++54.pc "$pkgdir"/usr/lib32/pkgconfig/lua++-$_majorver.pc

  # remove directories that we get from the 64-bit installation
  rm -R "$pkgdir/usr/bin"
  rm -R "$pkgdir/usr/include"
  rm -R "$pkgdir/usr/share/man"
}
