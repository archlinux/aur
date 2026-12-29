# Maintainer: Sasha Chernyakov <sascherny at gmail dot com>
pkgname=freebuff-git
pkgver=1.0.679.r7371.g45e047d
pkgrel=1
pkgdesc="Free unlimited AI coding agent"
arch=('x86_64')
url="https://github.com/CodebuffAI/${pkgname%-git}"
license=('Apache-2.0')
depends=('glibc' 'icu')
makedepends=('git' 'bun')
provides=("${pkgname%-git}")
conflicts=("${pkgname%-git}")
source=("git+$url" "${pkgname%-git}.patch")
sha256sums=(
	'SKIP'
	'23efa123023a69392a74de3c72db5f85900d5ae94d9d31560fbf558b2b32f844'
)
options=(!debug !strip)

pkgver() {
	cd "$srcdir/${pkgname%-git}"
	git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
	cd "$srcdir/${pkgname%-git}"
	patch -p1 -i "$srcdir/${pkgname%-git}.patch" # https://github.com/CodebuffAI/freebuff/pull/1910
	bun install --frozen-lockfile --cache-dir "${srcdir}/bun-cache"
}

build() {
	cd "$srcdir/${pkgname%-git}"
	export NEXT_PUBLIC_CB_ENVIRONMENT=prod
	export NEXT_PUBLIC_CODEBUFF_APP_URL=https://www.codebuff.com
	export NEXT_PUBLIC_SUPPORT_EMAIL=support@freebuff.com
	export NEXT_PUBLIC_POSTHOG_API_KEY=dev-not-a-key
	export NEXT_PUBLIC_POSTHOG_HOST_URL=https://us.i.posthog.com
	export NEXT_PUBLIC_STRIPE_PUBLISHABLE_KEY=dev-not-a-key
	export NEXT_PUBLIC_STRIPE_CUSTOMER_PORTAL=https://billing.stripe.com/p/login/test
	export NEXT_PUBLIC_WEB_PORT=3000
	bun freebuff/cli/build.ts "$pkgver"
}

package() {
	cd "$srcdir/${pkgname%-git}"
	install -d "$pkgdir/usr/lib/"
	cp -r cli/bin "$pkgdir/usr/lib/${pkgname%-git}"
	install -d "$pkgdir/usr/bin/"
	ln -s ../lib/freebuff/freebuff "${pkgdir}/usr/bin/freebuff"
}
