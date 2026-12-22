# Maintainer: Rubin Simons <me@rubin55.org>

pkgname='sonarqube-cli'
pkgver=1.15.0.19232
pkgrel=1
pkgdesc="Command line interface for SonarQube Server and SonarQube Cloud"
arch=('x86_64' 'aarch64')
url="https://github.com/SonarSource/sonarqube-cli"
license=('LGPL-3.0-or-later')
depends=('gcc-libs' 'glibc' 'icu')
options=('!strip')
makedepends=('bun')
checkdepends=('git')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('e7426ffec7667b676fe6f13ee26d935bb303fb5e1b75c12ece3238e0ed1d5d10')

prepare() {
    cd "${pkgname}-${pkgver}"

    # Upstream resolves packages through a private registry mirror,
    # so make it an empty URL so bun uses the default registry.
    sed -i 's|"https://repox\.jfrog\.io/[^"]*"|""|' bun.lock
    sed -i '/^registry = /d' bunfig.toml

    # Self-update is disabled, so system status skips update checks.
    sed -i "s/it.each(\['update status', 'system status'\])/it.each(['update status'])/" \
        tests/unit/commands/update/update-version.test.ts

    # Test expects no build number in the current version, add it.
    sed -i 's/\(currentVersion: `.*\${patch}\)`/\1.'"${pkgver##*.}"'`/' \
        tests/unit/commands/update/update-version.test.ts

    # Disable self-update command.
    sed -i 's/enableSelfUpdate: true/enableSelfUpdate: false/' \
        src/core/host/distribution.ts tests/unit/core/host/distribution.test.ts

    # Hook tests expect no sonar in PATH, so hide an installed one.
    mkdir -p "${srcdir}/hookbin"
    ln -sf /usr/bin/{sh,git,grep,sed,tr} "${srcdir}/hookbin/"
    sed -i "s|'/usr/bin:/bin'|'${srcdir}/hookbin'|" \
        tests/unit/commands/integrate/git/git-husky.test.ts

    # Lower the parallelism a bit.
    sed -i 's/bun test --parallel/bun test --parallel=4/' package.json

    # Install dependencies.
    bun install --frozen-lockfile --ignore-scripts

    # Append build number to version, same way as CI does.
    bun build-scripts/set-build-number.ts "${pkgver##*.}"
}

build() {
    cd "${pkgname}-${pkgver}"
    bun build-scripts/build-binary.ts
}

check() {
    cd "${pkgname}-${pkgver}"
    export NO_COLOR=1

    # Link tests expect the sources to be in a git repository.
    git init -q

    bun run test:unit
    dist/sonarqube-cli --version
}

package() {
    cd "${pkgname}-${pkgver}"

    install -Dm755 dist/sonarqube-cli "${pkgdir}/usr/bin/sonar"

    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
