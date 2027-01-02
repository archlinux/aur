# Maintainer: devome <evinedeng@hotmail.com>

pkgname=asgi-webdav
pkgver=2.4.1
pkgrel=1
pkgdesc="Asynchronous WebDAV server with multi-provider and permission control"
arch=("any")
url="https://github.com/rexzhang/${pkgname}"
license=("MIT")
backup=("etc/${pkgname}/"{${pkgname}.env,config.json})
install="${pkgname}.install"
provides=("python-${pkgname}")
conflicts=("python-${pkgname}")
replaces=("python-${pkgname}")
depends=("python-aiofiles" "python-asgiref" "python-asgi-middleware-static-file" "python-chardet" "python-click"
         "python-dataclass-click" "python-dataclass-wizard" "python-dotenv" "python-httptools" "python-jinja"
         "python-lazy-imports" "python-uvloop" "python-xmltodict" "uvicorn")
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
checkdepends=("python-asyncssh" "python-httpx2" "python-httpx2-kerberos" "python-icecream" "python-pytest" "python-pytest-asyncio" "python-pytest-cov" "python-pytest-mock" "python-requests")
optdepends=("python-bonsai: LDAP support"
            "python-httpx2: WEBHDFS support"
            "python-httpx2-kerberos: WEBHDFS support")
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz"
        "${pkgname}.env"
        "${pkgname}.service"
        "${pkgname}.user.service"
        "${pkgname}.sysusers"
        "config.json")
sha256sums=('8714e01aff3057359602a593c0f728924f9973efb4815fdf10a699fc62d944cb'
            '323b0abc7b6e632f63ccf0fe65e36b6d3c16e1d12e778a3d77d6e26df35e6660'
            'e21bb1d4536f7357a0e68d357c8c99f08e345244504d9806d33d16471c88a0b7'
            '1e9c22437357e84737f7f581cdfdb2706203a5d6b7bb8061f486095331c7fd02'
            'd230496ce61436b709d34078273df5e4b6036eab316b5c9f54f5d261a5c61ea8'
            'd10c0e9cafc0e1df19a842d78b0e6d537369752ee00e3d33c87ae8579b3d336c')

build() {
    cd "${pkgname}-${pkgver}"
    python -m build --wheel --no-isolation
}

check() {
    cd "${pkgname}-${pkgver}"
    pytest -v
}

package() {
    install -Dm644 "${pkgname}.service"      "${pkgdir}/usr/lib/systemd/system/${pkgname}.service"
    install -Dm644 "${pkgname}.user.service" "${pkgdir}/usr/lib/systemd/user/${pkgname}.service"
    install -Dm644 "${pkgname}.sysusers"     "${pkgdir}/usr/lib/sysusers.d/${pkgname}.conf"
    install -Dm644 "${pkgname}.env"          "${pkgdir}/etc/${pkgname}/${pkgname}.env"
    install -Dm644 "config.json"             "${pkgdir}/etc/${pkgname}/config.json"

    cd "${pkgname}-${pkgver}"
    install -Dm644 LICENSE                   "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    python -m installer --destdir=${pkgdir}  dist/*.whl

    cd docs
    find . -type f -exec install -Dm644 {}   "${pkgdir}/usr/share/doc/${pkgname}/{}" \;
}
