# Maintainer: legit{biz} research <research at legitbiz dot xyz>
pkgname=lazyvirt-bin
_pkgname=lazyvirt
pkgver=0.3.0
pkgrel=1
pkgdesc="Terminal UI for libvirt/KVM virtual machines, local or over SSH"
arch=('x86_64' 'aarch64')
url="https://github.com/NPCmillionaire/lazyvirt"
license=('MIT')
provides=('lazyvirt')
conflicts=('lazyvirt')
optdepends=('libvirt: manage VMs on this machine'
            'openssh: manage remote hosts and ssh into VMs')
options=('!debug' '!strip')
source=("LICENSE-$pkgver::https://raw.githubusercontent.com/NPCmillionaire/lazyvirt/v$pkgver/LICENSE")
source_x86_64=("$_pkgname-$pkgver-x86_64::$url/releases/download/v$pkgver/${_pkgname}-linux-amd64")
source_aarch64=("$_pkgname-$pkgver-aarch64::$url/releases/download/v$pkgver/${_pkgname}-linux-arm64")
sha256sums=('e2b5375c14ef17d7d7b50a16d5745f8e53f20eb0eeb2089779f7b103472e9c0b')
sha256sums_x86_64=('4d48974fc1b4c3fe8258443e8754e6864417cd5ce57328732b3634c0e05380f6')
sha256sums_aarch64=('aa2948bf785bcf63aaedda2db08c7bfe960eb60199c27ad3a439686b031dc1c6')

package() {
  install -Dm755 "$_pkgname-$pkgver-$CARCH" "$pkgdir/usr/bin/lazyvirt"
  install -Dm644 "LICENSE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
