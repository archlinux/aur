# Maintainer: ItzTas <ts.aur@imts.aleeas.com>

pkgname=coxia-bin
_pkgname=coxia
pkgver=0.2.0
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
_tag=v0.2.0
source_x86_64=("$_releases/$_tag/$_pkgname-$pkgver-x86_64.tar.gz")
source_aarch64=("$_releases/$_tag/$_pkgname-$pkgver-aarch64.tar.gz")
sha256sums_x86_64=('58d1e7ec9278126e4cf75ed468c27e24cddff61fb87f12beb7d637f6660ec9c7')
sha256sums_aarch64=('a0eb2b05c93051865a3968dc12f46c33ebe1dfffe1a3577024f01cfb6ada6fc8')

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
