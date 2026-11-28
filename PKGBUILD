# Maintainer: Manuel Hüsers <aur@huesers.de>
# Contributor: Vincent Kobel (v@kobl.one)

pkgname='gvisor-git'
_pkgbin='runsc'
_pkgshim='containerd-shim-runsc-v1'
pkgver=20261123.1
pkgrel=1
pkgdesc='OCI container sandbox runtime focused on security, efficiency, and ease of use'
arch=('x86_64' 'aarch64')
url='https://gvisor.dev'
license=('Apache-2.0')
makedepends=('git' 'bazel')
optdepends=(
	'docker: Docker runtime integration'
	'containerd: containerd shim integration'
)
provides=(
	"${pkgname%-git}"
)
conflicts=(
	"${pkgname%-git}"
)
source=("git+https://github.com/google/${pkgname%-git}")
sha512sums=('SKIP')

pkgver() {
	cd "${pkgname%-git}"
	git describe --long --tags | sed 's/\([^-]*-g\)/r\1/;s/release-//g;s/-/./g'
}

prepare() {
	cd "${pkgname%-git}"
	bazel-real --output_user_root="$srcdir/bazel-root" fetch \
		--repository_cache="$srcdir/bazel-cache" \
		--compilation_mode=opt \
		//:release
	bazel-real --output_user_root="$srcdir/bazel-root" shutdown
}

build() {
	cd "${pkgname%-git}"
	bazel-real --output_user_root="$srcdir/bazel-root" build \
		--repository_cache="$srcdir/bazel-cache" \
		--compilation_mode=opt \
		--nofetch \
		--verbose_failures \
		//:release
	bazel-real --output_user_root="$srcdir/bazel-root" shutdown
}

package() {
	cd "${pkgname%-git}/bazel-bin/release"
	install -Dm755 "$_pkgbin" "$pkgdir/usr/lib/${pkgname%-git}/$_pkgbin"
	install -Dm755 -t "$pkgdir/usr/lib/${pkgname%-git}/gvisor-bin" gvisor-bin/*
	install -Dm755 "$_pkgshim" "$pkgdir/usr/bin/$_pkgshim"
	ln -s "../lib/${pkgname%-git}/$_pkgbin" "$pkgdir/usr/bin/$_pkgbin"
}
