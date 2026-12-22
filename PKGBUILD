# Maintainer: Yuval Adam <aur@yuv.al>
pkgname=spill-bin
pkgver=0.9.3
pkgrel=1
pkgdesc='BitTorrent engine and daemon for modern swarms (prebuilt binary)'
arch=('x86_64' 'aarch64')
url='https://github.com/spillrs/spill'
license=('Apache-2.0')
provides=("spill=$pkgver")
conflicts=('spill')
options=('!strip' '!debug')
backup=('etc/spill/spill.toml')
source=("spill-$pkgver-LICENSE::$url/raw/refs/tags/v$pkgver/LICENSE"
        'spill-system.service' 'spill-user.service' 'spill.sysusers' 'spill.tmpfiles' 'spill.toml')
source_x86_64=("$url/releases/download/v$pkgver/spill-$pkgver-x86_64-unknown-linux-musl.tar.gz")
source_aarch64=("$url/releases/download/v$pkgver/spill-$pkgver-aarch64-unknown-linux-musl.tar.gz")
sha256sums=('cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30'
            '6338521f958cc4ec924fe1c6ffeff061f2a9ee114466ef3ef8d44f0cb6a16809'
            '63823c9811430e54479b3283abe9bee1a9b63b059520dfe561c945ab6f81fdea'
            '48eff72045dc86fc4a8ab0e45186aadef232d03a71029e74ac42b272824968e1'
            'e5cddcf77a8f559c7e391e903902d4a8f3bb73cd6df05cf5f7b6865a4ad63d11'
            '4f05efc9f70af7a4492e7dff0526d1f7d8eb6f7d8543efba0bfba62e38ac27ec')
sha256sums_x86_64=('3a36ac5f825ca6d07e97dbd5f719b619e8f6d5b3ad60355a6e18a841ef6e8cf7')
sha256sums_aarch64=('7f82ff5db94ce491657023dbac204ee5f33de42836be8186b51a953bc942402e')

package() {
  install -Dm755 spill "$pkgdir/usr/bin/spill"
  install -Dm644 "spill-$pkgver-LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "$srcdir/spill-system.service" "$pkgdir/usr/lib/systemd/system/spill.service"
  install -Dm644 "$srcdir/spill-user.service" "$pkgdir/usr/lib/systemd/user/spill.service"
  install -Dm644 "$srcdir/spill.sysusers" "$pkgdir/usr/lib/sysusers.d/spill.conf"
  install -Dm644 "$srcdir/spill.tmpfiles" "$pkgdir/usr/lib/tmpfiles.d/spill.conf"
  install -Dm644 "$srcdir/spill.toml" "$pkgdir/etc/spill/spill.toml"
  install -dm755 \
    "$pkgdir/usr/share/bash-completion/completions" \
    "$pkgdir/usr/share/zsh/site-functions" \
    "$pkgdir/usr/share/fish/vendor_completions.d"
  ./spill generate-shell-completion bash > "$pkgdir/usr/share/bash-completion/completions/spill"
  ./spill generate-shell-completion zsh > "$pkgdir/usr/share/zsh/site-functions/_spill"
  ./spill generate-shell-completion fish > "$pkgdir/usr/share/fish/vendor_completions.d/spill.fish"
}
