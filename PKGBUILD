# Maintainer: TJ Smith

pkgname='cfgd'
pkgver='0.13.0'
pkgrel=1
pkgdesc='Declarative, GitOps-style machine configuration management'
arch=('aarch64' 'x86_64')
url='https://github.com/tj-smith47/cfgd'
license=('MIT' 'Apache-2.0')
depends=('glibc')
makedepends=('rust' 'cargo')
optdepends=('git: GitOps source sync from remote repositories')
conflicts=('cfgd')
provides=('cfgd')
source=("${pkgname}_${pkgver}.tar.gz::https://github.com/tj-smith47/cfgd/releases/download/v${pkgver}/cfgd-${pkgver}-source.tar.gz")
sha256sums=('2f409f6b8b7558f7a867b14898d622237753e822f19efa90ae1c342c51d4ce82')

build() {
  cd "$srcdir/$pkgname-$pkgver"
  export CFLAGS="$CFLAGS -ffat-lto-objects"
  cargo build --release --locked -p cfgd
}

package() {
  cd "$srcdir/$pkgname-$pkgver"
  install -Dm755 "target/release/cfgd" "$pkgdir/usr/bin/cfgd"
  for _l in LICENSE*; do install -Dm644 "$_l" "$pkgdir/usr/share/licenses/$pkgname/$_l"; done
  install -dm755 "$pkgdir/usr/share/man/man1" "$pkgdir/usr/share/bash-completion/completions" "$pkgdir/usr/share/zsh/site-functions" "$pkgdir/usr/share/fish/vendor_completions.d"
  "target/release/cfgd" man > "$pkgdir/usr/share/man/man1/cfgd.1"
  "target/release/cfgd" completion bash > "$pkgdir/usr/share/bash-completion/completions/cfgd"
  "target/release/cfgd" completion zsh > "$pkgdir/usr/share/zsh/site-functions/_cfgd"
  "target/release/cfgd" completion fish > "$pkgdir/usr/share/fish/vendor_completions.d/cfgd.fish"
}