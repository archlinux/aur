# Maintainer: birdayz <https://github.com/birdayz>
# AUR package bruh-bin: the prebuilt, statically linked release binaries.
# Rendered by scripts/release/render-aur.sh on every release; @-placeholders are
# filled in from the release's SHA256SUMS. Sibling: bruh-git (builds from source).
pkgname=bruh-bin
pkgver=0.1.0
pkgrel=1
pkgdesc='A coding agent: terminal UI, web UI, script mode and MCP, for many model providers'
arch=('x86_64' 'aarch64')
url='https://github.com/birdayz/bruh'
license=('MIT')
provides=('bruh')
conflicts=('bruh' 'bruh-git')
optdepends=('firefox: the browser tool'
            'ripgrep: fast search from the shell tool'
            'git: repository-aware features and code review')
options=('!strip' '!debug')
_tag='v0.1.0'
source_x86_64=("bruh-$pkgver-linux-amd64.tar.gz::$url/releases/download/$_tag/bruh_${_tag}_linux_amd64.tar.gz")
source_aarch64=("bruh-$pkgver-linux-arm64.tar.gz::$url/releases/download/$_tag/bruh_${_tag}_linux_arm64.tar.gz")
sha256sums_x86_64=('6e5fa9134ef714c1bf129b3d5575212dc1411906eb5df02043311a674c86dc12')
sha256sums_aarch64=('e543141e04bab13ed32289916deebae317469757d6283d90eae52263a64dbd58')

package() {
  install -Dm755 bruh "$pkgdir/usr/bin/bruh"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  # The bundled skills; `bruh` reads ~/.bruh/skills, so they are offered to copy from here.
  cp -R skills "$pkgdir/usr/share/doc/$pkgname/skills"
}
