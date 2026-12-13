pkgname=hyakume-bin
pkgver=0.1.1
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
sha256sums_x86_64=('e72031503fbfae58715e89f0e64105f935bb59c7022ec822002f55db7d924747')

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
