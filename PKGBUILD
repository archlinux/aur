# Maintainer: myuki <mioki dot cinnamon650 at 8shield dot net>
# Contributor: Seth Hoong <hoong seth at gmail dot com>

pkgname=sillytavern
_pkgname=SillyTavern
pkgver=1.20.1
pkgrel=1
pkgdesc="Locally installed user interface for LLMs, image generation, and TTS voice models"
arch=('x86_64' 'armv7h' 'aarch64')
url="https://github.com/SillyTavern/$_pkgname"
license=('AGPL-3.0-only')
depends=('nodejs')
makedepends=('npm' 'jq')
conflicts=('sillytavern-git')
options=('!strip' '!debug')
install=sillytavern.install
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$pkgver.tar.gz")
b2sums=('39a7e97ee48c984534c49ba5ba96be5a4100c9d4ea560888a4cd395083e1a0b28401ad260eb6c55f7c6a579918e13c708ee5ee4f0b699e04f15991e8bd016c81')

prepare() {
	cd "$srcdir/$_pkgname-$pkgver"
	npm ci --cache="$srcdir/npm-cache" --omit=dev --ignore-scripts
}

build() {
	cd "$srcdir/$_pkgname-$pkgver"
	npm rebuild --cache="$srcdir/npm-cache"
}

package() {
	cd "$srcdir/$_pkgname-$pkgver"
	install -dm755 "$pkgdir/usr/share/$pkgname"
	cp -r . "$pkgdir/usr/share/$pkgname"

	# Remove references to $pkgdir
	find "$pkgdir" -name package.json -print0 | xargs -r -0 sed -i '/_where/d'

	# Remove references to $srcdir
	local tmppackage="$(mktemp)"
	local pkgjson="$pkgdir/usr/share/$pkgname/package.json"

	jq '.|=with_entries(select(.key|test("_.+")|not))' "$pkgjson" > "$tmppackage"
	mv "$tmppackage" "$pkgjson"
	chmod 644 "$pkgjson"

	find "$pkgdir" -type f -name package.json | while read pkgjson; do
		local tmppackage="$(mktemp)"
		jq 'del(.man)' "$pkgjson" > "$tmppackage"
		mv "$tmppackage" "$pkgjson"
		chmod 644 "$pkgjson"
	done

	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
	install -Dm755 /dev/stdin "$pkgdir/usr/bin/$pkgname" <<-EOF
		#!/bin/sh
		_config_dir="\${XDG_CONFIG_HOME:-\$HOME/.config}/$pkgname"
		_data_dir="\${XDG_DATA_HOME:-\$HOME/.local/share}/$pkgname"
		mkdir -p "\$_config_dir" "\$_data_dir"
		cd /usr/share/$pkgname && exec node /usr/share/$pkgname/server.js --dataRoot "\$_data_dir" --configPath "\$_config_dir/config.yaml" "\$@"
	EOF
}
