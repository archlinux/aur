# Maintainer: Romain GERARD <archlinux@erebe.eu>

pkgname=grove-worktree-bin
_bin=gw
pkgver=1.1.22
pkgrel=1
pkgdesc='Git worktree workspace orchestrator: one command creates a workspace with worktrees from multiple repos on the same branch'
arch=('x86_64' 'aarch64')
url='https://github.com/nicksenap/grove'
license=('MIT')
depends=('git')
provides=('grove-worktree')
conflicts=('grove-worktree' 'gw')
options=('!strip' '!debug')
install="$pkgname.install"
source_x86_64=("$pkgname-$pkgver-x86_64.tar.gz::$url/releases/download/v$pkgver/${_bin}_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("$pkgname-$pkgver-aarch64.tar.gz::$url/releases/download/v$pkgver/${_bin}_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('0737c8c9cbd398d3289faad7eaaefde7775646637f337f6c6df7000af7d814e5')
sha256sums_aarch64=('91688d7bf7674baa3f38fbb0475341113e89a8bde927142f7009b97febfc7019')

build() {
  cd "$srcdir"
  mkdir -p completions home
  # Isolated HOME so generating completions can never touch the builder's config
  for sh in bash zsh fish; do
    HOME="$srcdir/home" ./"$_bin" completion "$sh" > "completions/$_bin.$sh"
  done
}

package() {
  cd "$srcdir"
  install -Dm755 "$_bin" "$pkgdir/usr/bin/$_bin"

  install -Dm644 "completions/$_bin.bash" "$pkgdir/usr/share/bash-completion/completions/$_bin"
  install -Dm644 "completions/$_bin.zsh"  "$pkgdir/usr/share/zsh/site-functions/_$_bin"
  install -Dm644 "completions/$_bin.fish" "$pkgdir/usr/share/fish/vendor_completions.d/$_bin.fish"

  install -Dm644 LICENSE      "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md    "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 CHANGELOG.md "$pkgdir/usr/share/doc/$pkgname/CHANGELOG.md"
}
