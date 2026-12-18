pkgname=rustjx-blog-bin
pkgver=0.1.1
pkgrel=1
pkgdesc='Portable RustJX blog server with Markdown posts and file-based storage'
arch=('x86_64' 'aarch64')
url='https://github.com/skorotkiewicz/rustjx-blog'
license=('MIT')
depends=('glibc' 'gcc-libs')
optdepends=('systemd: run the blog as a system service')
backup=('etc/rustjx-blog.env')
install=rustjx-blog.install
provides=("rustjx-blog=$pkgver")
conflicts=('rustjx-blog')
options=('!strip' '!debug')

_release="$url/releases/download/v$pkgver"
source_x86_64=("$pkgname-$pkgver-x86_64.tar.gz::$_release/rustjx-blog-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("$pkgname-$pkgver-aarch64.tar.gz::$_release/rustjx-blog-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('e9fc330c07ed8f3fcc35f741436e525c9c8a71a63fed8f2dfaed514ec4dd6d76')
sha256sums_aarch64=('37d8d61e3a7b1bc7a44e57ff80c350c7f371d5e8bdb04037c66b3a3e2cf185d3')

package() {
  install -Dm755 "$srcdir/rustjx-blog" "$pkgdir/usr/bin/rustjx-blog"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "$srcdir/rustjx-blog.service" "$pkgdir/usr/lib/systemd/system/rustjx-blog.service"
  sed -i 's|^ExecStart=/usr/local/bin/rustjx-blog$|ExecStart=/usr/bin/rustjx-blog|' \
    "$pkgdir/usr/lib/systemd/system/rustjx-blog.service"
  install -Dm600 "$srcdir/rustjx-blog.env.example" "$pkgdir/etc/rustjx-blog.env"
}
