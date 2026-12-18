# Maintainer: Yuval Adam <aur@yuv.al>
pkgname=spill-bin
pkgver=0.9.0
pkgrel=2
pkgdesc='BitTorrent engine and daemon for modern swarms (prebuilt binary)'
arch=('x86_64' 'aarch64')
url='https://github.com/spillrs/spill'
license=('Apache-2.0')
provides=("spill=$pkgver")
conflicts=('spill')
options=('!strip' '!debug')
backup=('etc/spill/spill.toml')
source=("spill-$pkgver-LICENSE::$url/raw/refs/tags/v$pkgver/LICENSE"
        'spill-system.service' 'spill-user.service' 'spill.sysusers' 'spill.toml')
source_x86_64=("$url/releases/download/v$pkgver/spill-$pkgver-x86_64-unknown-linux-musl.tar.gz")
source_aarch64=("$url/releases/download/v$pkgver/spill-$pkgver-aarch64-unknown-linux-musl.tar.gz")
sha256sums=('cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30'
            '68bfe3fe058d1fd44e0b0a72f1f081fc99bc5bfbd09cb986af7aa6b888d6faf9'
            '218e80b354f01f789ab5cbed50a5304f31e97a55386c2e6feed6ffd425f6f16a'
            '48eff72045dc86fc4a8ab0e45186aadef232d03a71029e74ac42b272824968e1'
            '7b7c0138bcbf2b9be15f75577c8216ee7979787eac3da185648075dbb8a1dc2b')
sha256sums_x86_64=('e930adf339d0e403b2bcd4b9e8fd29ec546b68345ba86446b05ca20645d67db1')
sha256sums_aarch64=('b0d5c9524f2d0aebac1cd2fcc8385a0696b3a53afacfce4a3cb54de78e171cb0')

package() {
  install -Dm755 spill "$pkgdir/usr/bin/spill"
  install -Dm644 "spill-$pkgver-LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "$srcdir/spill-system.service" "$pkgdir/usr/lib/systemd/system/spill.service"
  install -Dm644 "$srcdir/spill-user.service" "$pkgdir/usr/lib/systemd/user/spill.service"
  install -Dm644 "$srcdir/spill.sysusers" "$pkgdir/usr/lib/sysusers.d/spill.conf"
  install -Dm644 "$srcdir/spill.toml" "$pkgdir/etc/spill/spill.toml"
  install -dm755 \
    "$pkgdir/usr/share/bash-completion/completions" \
    "$pkgdir/usr/share/zsh/site-functions" \
    "$pkgdir/usr/share/fish/vendor_completions.d"
  ./spill generate-shell-completion bash > "$pkgdir/usr/share/bash-completion/completions/spill"
  ./spill generate-shell-completion zsh > "$pkgdir/usr/share/zsh/site-functions/_spill"
  ./spill generate-shell-completion fish > "$pkgdir/usr/share/fish/vendor_completions.d/spill.fish"
}
