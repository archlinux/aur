pkgname=hyakume-bin
pkgver=0.2.0
pkgrel=1
pkgdesc='Simulate message scheduling and replay queue decisions in the terminal'
arch=('x86_64')
url='https://hyakume.org'
license=('Apache-2.0' 'MIT' 'Unicode-3.0')
provides=("hyakume=$pkgver")
conflicts=('hyakume')
options=('!strip' '!debug')
_archive=hyakume-linux-x64
source_x86_64=("hyakume-$pkgver-linux-x64.tar.gz::https://github.com/nuggocto/hyakume/releases/download/v$pkgver/$_archive.tar.gz")
sha256sums_x86_64=('67d1232c5582b2af1a9bf0da0ccc9a452ffb98ccecea9bdb0af199884eed27cd')

check() {
    cd "$_archive"
    [[ "$(bin/hyakume --version)" == "hyakume $pkgver" ]]
    bin/hyakume demo > /dev/null
}

package() {
    cd "$_archive"
    install -Dm755 bin/hyakume "$pkgdir/usr/bin/hyakume"
    install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname" README.md CHANGELOG.md
    install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE docs/licenses/libvaxis.txt
    cp -R docs/licenses/uucode "$pkgdir/usr/share/licenses/$pkgname/"
}
