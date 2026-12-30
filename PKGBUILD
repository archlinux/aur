# Maintainer: Stitchless

pkgname=xremap-bin
pkgdesc='Dynamic key remapper for X11 and Wayland'
pkgver=0.15.21
pkgrel=1
provides=('xremap')
conflicts=('xremap')
license=('MIT')
url='https://github.com/xremap/xremap'
arch=('x86_64' 'aarch64')
source=("LICENSE")
source_x86_64=("$pkgname-$pkgver.tar.gz::$url/releases/download/v$pkgver/xremap-linux-x86_64-full.zip")
source_aarch64=("$pkgname-$pkgver.tar.gz::$url/releases/download/v$pkgver/xremap-linux-aarch64-full.zip")
b2sums=('5caf7612d5d1e636a60ad68135f621413b3681e4cda0e2e5d5c76e05d3adf15bc7b5cc030c7b26270fa3dfef181456bfd07d1d3330008564f1e82921eef5d16a')
b2sums_x86_64=('39a7307d397a36ae6b19ae0ca8a17a567c8ba3d4b7d22a2548eccc16933e8819c36cd1fe38fd5040e613cf961ff712ce8fa3b718ff587cc412c7528175ed9121')
b2sums_aarch64=('cb1ad5cec9d5b953da443c5cf98d277194606f4c15bf3bf74ff15883fbb05ecbc807c8a8787ddbd411d0699cd2405508a613c5ce767dc9d2865b37bf7a32cd08')

package() {
  ./xremap --completions zsh > zsh_completions
  ./xremap --completions fish > fish_completions
  ./xremap --completions bash > bash_completions
  install -Dm644 zsh_completions "$pkgdir/usr/share/zsh/site-functions/_xremap"
  install -Dm644 fish_completions "$pkgdir/usr/share/fish/vendor_completions.d/xremap.fish"
  install -Dm644 bash_completions "$pkgdir/usr/share/bash-completion/completions/xremap"
  install -Dm755 xremap "$pkgdir/usr/bin/xremap"
  install -Dm644 "LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
