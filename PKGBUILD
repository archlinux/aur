# Maintainer: ItzTas <ts.aur@imts.aleeas.com>

pkgname=coxia-bin
_pkgname=coxia
pkgver=0.1.1
pkgrel=1
pkgdesc='Brings up development environments that span several repositories, configured in Lua (prebuilt binary)'
arch=('x86_64' 'aarch64')
url='https://github.com/ItzTas/coxia'
license=('MIT')
depends=('gcc-libs' 'git' 'glibc')
optdepends=('docker-compose: run services in containers'
	'tmux: run processes in tmux windows')
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
options=('!strip' '!debug')
_releases='https://github.com/ItzTas/coxia/releases/download'
_tag=v0.1.1
source_x86_64=("$_releases/$_tag/$_pkgname-$pkgver-x86_64.tar.gz")
source_aarch64=("$_releases/$_tag/$_pkgname-$pkgver-aarch64.tar.gz")
sha256sums_x86_64=('e42a884c7128fe0dac80e7e65c2f0001fd983b39b88d71352ceb8e21a533985c')
sha256sums_aarch64=('cfd3d6e56841a655b74282bc17de2094edeb7f19ba0e09f4c251dfa02afca349')

package() {
	cd "$_pkgname-$pkgver-$CARCH"
	install -Dm0755 coxia "$pkgdir/usr/bin/coxia"
	install -Dm0644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
	install -Dm0644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
	install -Dm0644 -t "$pkgdir/usr/share/doc/$pkgname/docs" docs/*.md

	install -Dm0644 completions/coxia.bash "$pkgdir/usr/share/bash-completion/completions/coxia"
	install -Dm0644 completions/_coxia "$pkgdir/usr/share/zsh/site-functions/_coxia"
	install -Dm0644 completions/coxia.fish "$pkgdir/usr/share/fish/vendor_completions.d/coxia.fish"
}
