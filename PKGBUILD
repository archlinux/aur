# Maintainer: hyperpuncher
pkgname=blood-lang-git
pkgver=0.0.21.r202.g339a341
pkgrel=2
pkgdesc='Self-hosting systems language written in Blood'
arch=('x86_64' 'aarch64')
url='https://blood-lang.org'
license=('MIT')
depends=('clang' 'glibc')
makedepends=('curl' 'git' 'jq')
optdepends=(
	'git: Git package dependencies'
	'lld: WebAssembly builds and link-time optimization'
	'perf: profiling with blood profile'
	'samply: profiling with blood profile'
)
provides=("blood-lang=${pkgver}")
conflicts=('blood-lang')
options=('!debug' '!strip')
source=('blood::git+https://github.com/anomalyco/blood.git#branch=dev')
sha256sums=('SKIP')

pkgver() {
	cd "${srcdir}/blood"
	git describe --tags --long --match 'v[0-9]*' --abbrev=7 | sed 's/^v//;s/-/.r/;s/-/./g'
}

prepare() {
	cd "${srcdir}/blood"
	local platform="linux-${CARCH}"
	if [[ ${CARCH} == aarch64 ]]; then
		platform='linux-arm64'
	fi
	BLOOD_SEED_DIR="${srcdir}/seed" bash .github/release/seed.sh "${platform}"
}

build() {
	cd "${srcdir}/blood"
	export HOME="${srcdir}/home"
	export XDG_CACHE_HOME="${HOME}/.cache" XDG_STATE_HOME="${HOME}/.local/state"
	export BLOOD_STD_STORE=0 BLOOD_OBJ_CACHE=0
	local seed="${srcdir}/seed/blood"
	local out="${srcdir}/out"
	local ws="${srcdir}/ws"
	local bdev_ws="${srcdir}/bdev-ws"

	chmod -R u+rwX "${out}" 2>/dev/null || true
	rm -rf "${out}" "${ws}" "${bdev_ws}" "${srcdir}/db" "${srcdir}/bdev-db"
	mkdir -p "${HOME}" "${out}"
	sh tools/stage-bootstrap-ws.sh "${ws}" .

	(
		cd "${ws}"
		"${seed}" --db "${srcdir}/db" build blood.drive.main -o "${out}/blood"
		# Strip before sealing std-store: the K2 seal binds the exact binary bytes.
		strip --strip-all "${out}/blood"
		"${out}/blood" build --std-store "${out}/std-store"
	)
	chmod -R u+rwX,go+rX,go-w "${out}/std-store"

	mkdir -p "${bdev_ws}/pkg" "${bdev_ws}/apps"
	cp -a std "${bdev_ws}/std"
	cp -a pkg/binfmt pkg/tar "${bdev_ws}/pkg/"
	cp -a apps/bdev "${bdev_ws}/apps/bdev"
	printf 'Workspace { members: ["std", "pkg/binfmt", "pkg/tar", "apps/bdev"] }\n' \
		>"${bdev_ws}/workspace.blood"
	(
		cd "${bdev_ws}"
		"${out}/blood" --db "${srcdir}/bdev-db" build bdev.main -o "${out}/blood-dev"
	)
	strip --strip-all "${out}/blood-dev"

	local version
	version=$("${out}/blood" --version | awk 'NR == 1 { print $2 }')
	sh tools/stage-compiler-share.sh --stage --root . --version "${version}" \
		--bdev "${out}/blood-dev" --share-out "${out}/share" --readme-out "${out}/README.md"
	# Without --prev-dir, stage-compiler-share writes a placeholder initial-release diff.
	rm -f "${out}/share/migrations/api-diff.txt"
}

check() {
	export HOME="${srcdir}/home"
	export XDG_CACHE_HOME="${HOME}/.cache" XDG_STATE_HOME="${HOME}/.local/state"
	unset BLOOD_STD_STORE
	mkdir -p "${HOME}"
	rm -rf "${srcdir}/hello"
	"${srcdir}/out/blood" new "${srcdir}/hello"
	cd "${srcdir}/hello"
	"${srcdir}/out/blood" test
	"${srcdir}/out/blood" run
}

package() {
	install -Dm755 -t "${pkgdir}/usr/lib/blood" "${srcdir}/out/"{blood,blood-dev}
	cp -a -t "${pkgdir}/usr/lib/blood" "${srcdir}/out/"{std-store,share}
	install -dm755 "${pkgdir}/usr/bin"
	ln -s /usr/lib/blood/blood "${pkgdir}/usr/bin/blood"
	ln -s /usr/lib/blood/blood-dev "${pkgdir}/usr/bin/blood-dev"
	install -Dm644 -t "${pkgdir}/usr/share/licenses/${pkgname}" \
		"${srcdir}/blood/"{LICENSE,UNICODE-LICENSE.txt,THIRD-PARTY-NOTICES.md}
}
