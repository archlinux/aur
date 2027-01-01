# Maintainer: Bryan Everly <bryan@theeverlys.com>
#
# AUR package -- sysmanage (server) -- Phase 11.8 stub.
#
# pkgver is bumped to the release tag value by the ``aur`` job in
# .github/workflows/build-and-release.yml at publish time; do not
# hand-edit when releasing.  The ``0.0.0`` literal below is the sentinel
# sed-replace target.  The job also re-computes ``sha256sums=()`` against
# the GitHub source tarball (and ``sha512sums=()``), regenerates .SRCINFO via
# makepkg, and SSH-pushes to ssh://aur@aur.archlinux.org/sysmanage.git when
# ``aur_mode=publish`` AND the ``AUR_SSH_KEY`` repo secret is present.
#
# Python dependencies: NOT Arch's python-* packages.  That hand-written list
# drifted from requirements-prod.txt (pyotp, authlib, webauthn and cbor2 were
# missing; the first three are not in the Arch repositories) and nothing built
# the /opt/sysmanage/.venv the systemd unit runs (found 2026-12-22).  As the
# deb and RPM do, sysmanage.install builds that venv at install time with
# build-venv.sh from the hash-pinned requirements-lock.txt (ROADMAP 28.28);
# every locked project has a wheel for Arch's CPython 3.14 on x86_64, so no
# compiler is needed.  The pacman hook sysmanage-python.hook rebuilds it
# after a Python minor upgrade.
#
# The GitHub source archive has no built web UI (frontend/dist is not in
# git), so build() builds it with npm from frontend/package-lock.json, whose
# integrity hashes npm ci checks.
#
# PostgreSQL 15+ and nginx are runtime deps (matches the RPM spec which
# pins postgresql-server >= 12 and Requires: nginx).
#
# OpenBAO, the secrets broker the default config enables: the pinned upstream
# release every other SysManage package installs (2.5.4, its SHA-256 from
# installer/openbao/bao-sha256.txt, and our SHA-512), a static binary, packaged here with a
# unit.  NOT Arch's openbao package: that is 2.7, which has no "file"
# storage, so it refused SysManage's openbao.hcl and never started (container
# proof, 2026-12-22).  Hence provides/conflicts openbao, and arch is no
# longer 'any'.  sysmanage.install configures, starts, initializes and
# unseals it with the deb/RPM helper.
pkgname=sysmanage
pkgver=3.16.1.76
pkgrel=1
pkgdesc="Centralized system management server with web-based interface"
arch=('x86_64' 'aarch64')
url="https://github.com/bceverly/sysmanage"
license=('AGPL-3.0-only')
depends=(
    'python>=3.11'
    'postgresql>=15'
    'nginx'
)
provides=('openbao')
# The pinned bao is installed byte for byte as released (its SHA-256 is the
# check), never stripped or split into a debug package.
options=('!strip' '!debug')
conflicts=('openbao')
_baover=2.5.4
makedepends=('nodejs' 'npm')
backup=('etc/sysmanage.yaml' 'etc/nginx/conf.d/sysmanage-nginx.conf')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/bceverly/sysmanage/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('d13575945159dccdb76ccab7a5ad38818489b180c0f4601baa3ee5155f7affd0')
sha512sums=('b02781bf95f904ecfaa572406bed6092d636c0a158e0b70d77bc4b81b9676cd5fcd0884de88c4fe3e5401c5a7a2215724f18a0ace4ca1639fb6ed72697ba34d7')
source_x86_64=("bao_${_baover}_Linux_x86_64.tar.gz::https://github.com/openbao/openbao/releases/download/v${_baover}/bao_${_baover}_Linux_x86_64.tar.gz")
source_aarch64=("bao_${_baover}_Linux_arm64.tar.gz::https://github.com/openbao/openbao/releases/download/v${_baover}/bao_${_baover}_Linux_arm64.tar.gz")
sha256sums_x86_64=('7690853adccaf9bc413768e6bfed4d0ac5222b67f808ba71af0930189f22f94f')
sha256sums_aarch64=('05801b244f7a4fd8aac8b6e5d3b080bff95a2287e78ea601a60eb2cf2e1e99ab')
# And our SHA-512 of the same bytes (installer/openbao/bao-sha512.txt,
# ROADMAP 28.28): makepkg checks every array given.
sha512sums_x86_64=('f9ba1302130212147c03d2e95d3f0ab9d19087405eaa5690dc71371cb643eabac20484842fe11164a504bdca73377601df794140e36c31b7b9d2f052fbfadcf9')
sha512sums_aarch64=('cada2160a0ab181c8fffab93ad4f1564355af0ed66fa4d5ce8ede7dab9cc9f5a69c4d7cf329c5e97392b498b05e00850bee0447f8ca4dadc3cf0e4e969f4ebc9')
# Enables the restart watcher ("Restart SysManage now" in the UI).
install=sysmanage.install

build() {
    cd "${srcdir}/${pkgname}-${pkgver}"

    # Stamp the package version into backend/__init__.py so
    # backend.__version__ resolves at runtime (server-info + federation
    # "Reported version"), as the deb and RPM builds do.
    printf '__version__ = "%s"\n' "${pkgver}" > backend/__init__.py

    # The web UI, as the release's build-frontend job builds it.
    if [ ! -f frontend/dist/index.html ]; then
        cd frontend
        npm ci --legacy-peer-deps --no-audit --no-fund
        npm run build
        test -f dist/index.html
    fi
}

package() {
    cd "${srcdir}/${pkgname}-${pkgver}"

    # Install backend + supporting Python tree under /opt/sysmanage
    # (matches the RPM layout so configs / docs stay portable across
    # distros).
    install -d "${pkgdir}/opt/sysmanage"
    cp -r backend "${pkgdir}/opt/sysmanage/"
    # pqnative's C sources and build.py make the BSD packages' module only; a
    # Linux package never compiles them (as the RPM spec), and an 'any'
    # package carries no compiled module.
    rm -rf "${pkgdir}/opt/sysmanage/backend/security/pqnative/vendor"
    rm -f "${pkgdir}"/opt/sysmanage/backend/security/pqnative/*.c \
        "${pkgdir}"/opt/sysmanage/backend/security/pqnative/*.so \
        "${pkgdir}/opt/sysmanage/backend/security/pqnative/build.py"
    cp -r alembic "${pkgdir}/opt/sysmanage/"
    install -m 0644 alembic.ini "${pkgdir}/opt/sysmanage/alembic.ini"
    install -m 0644 requirements.txt "${pkgdir}/opt/sysmanage/requirements.txt"
    install -m 0644 requirements-prod.txt "${pkgdir}/opt/sysmanage/requirements-prod.txt"
    # What build-venv.sh installs and checks (scripts/requirements_lock.py
    # comes with scripts/).
    install -m 0644 requirements-lock.txt "${pkgdir}/opt/sysmanage/requirements-lock.txt"
    install -m 0644 requirements-lock-pip.txt "${pkgdir}/opt/sysmanage/requirements-lock-pip.txt"
    cp -r config "${pkgdir}/opt/sysmanage/"
    cp -r scripts "${pkgdir}/opt/sysmanage/"
    test -f "${pkgdir}/opt/sysmanage/scripts/requirements_lock.py"

    # The venv builder, the hook that reruns it after a Python upgrade, and
    # the service account.
    install -Dm0755 packaging/aur/build-venv.sh "${pkgdir}/usr/share/sysmanage/build-venv.sh"
    install -Dm0644 packaging/aur/sysmanage-python.hook "${pkgdir}/usr/share/libalpm/hooks/sysmanage-python.hook"
    install -Dm0644 packaging/aur/sysmanage.sysusers "${pkgdir}/usr/lib/sysusers.d/sysmanage.conf"

    # sysmanage-migrate on PATH: runs the migrations with the venv (a bare
    # system python3 has no alembic).
    install -d "${pkgdir}/usr/bin"
    ln -s /opt/sysmanage/scripts/sysmanage-migrate "${pkgdir}/usr/bin/sysmanage-migrate"

    # Air-gap bundle dispatcher template -- buildAirGapBundle.sh (in
    # scripts/) resolves this relative to itself
    # (../installer/airgap-bundle/install.sh), so it must be packaged
    # alongside scripts/ or every bundle build dies at the "dispatcher
    # template not found" preflight.
    install -Dm0755 installer/airgap-bundle/install.sh "${pkgdir}/opt/sysmanage/installer/airgap-bundle/install.sh"

    # Pre-built frontend (dist + public) so the bootstrap nginx config
    # has something to serve out of the gate.
    install -d "${pkgdir}/opt/sysmanage/frontend"
    cp -r frontend/dist "${pkgdir}/opt/sysmanage/frontend/"
    cp -r frontend/public "${pkgdir}/opt/sysmanage/frontend/"

    # Example config -- package owns this path via the ``backup=()`` entry
    # so pacman keeps user edits on upgrade.
    install -d "${pkgdir}/etc"
    install -m 0640 installer/opensuse/sysmanage.yaml.example \
        "${pkgdir}/etc/sysmanage.yaml"

    # systemd unit
    install -d "${pkgdir}/usr/lib/systemd/system"
    install -m 0644 installer/opensuse/sysmanage.service \
        "${pkgdir}/usr/lib/systemd/system/${pkgname}.service"

    # The restart watcher behind "Restart SysManage now" in the UI: the path
    # unit waits for the request file the server writes, the one-shot runs
    # the root-owned helper, which restarts sysmanage from outside its own
    # process tree (sysmanage.install enables it).
    install -m 0644 installer/restart-helper/sysmanage-restart.path \
        "${pkgdir}/usr/lib/systemd/system/sysmanage-restart.path"
    install -m 0644 installer/restart-helper/sysmanage-restart.service \
        "${pkgdir}/usr/lib/systemd/system/sysmanage-restart.service"
    install -Dm0755 installer/restart-helper/sysmanage-restart-helper.sh \
        "${pkgdir}/usr/bin/sysmanage-restart-helper"

    # OpenBAO: the pinned binary and its unit, the shared configure helper,
    # SysManage's config template and the initialize + unseal one-shot.
    install -Dm0755 "${srcdir}/bao" "${pkgdir}/usr/bin/bao"
    install -Dm0644 packaging/aur/openbao.service \
        "${pkgdir}/usr/lib/systemd/system/openbao.service"
    install -Dm0755 installer/openbao/install-openbao-linux.sh \
        "${pkgdir}/usr/share/sysmanage/openbao/install-openbao-linux.sh"
    install -Dm0644 installer/openbao/openbao.hcl \
        "${pkgdir}/usr/share/sysmanage/openbao/openbao.hcl"
    install -m 0644 installer/openbao/sysmanage-openbao-init.service \
        "${pkgdir}/usr/lib/systemd/system/sysmanage-openbao-init.service"

    # nginx site config, at the RPM's path.  Arch's nginx.conf includes no
    # conf.d: sysmanage.install adds that include once.
    install -d "${pkgdir}/etc/nginx/conf.d"
    install -m 0644 installer/opensuse/sysmanage-nginx.conf \
        "${pkgdir}/etc/nginx/conf.d/sysmanage-nginx.conf"

    # Var dirs (state + logs) -- pacman won't create empty dirs without
    # us installing them.
    install -d "${pkgdir}/var/lib/${pkgname}"
    install -d "${pkgdir}/var/log/${pkgname}"

    # License + docs
    install -d "${pkgdir}/usr/share/licenses/${pkgname}"
    install -m 0644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -d "${pkgdir}/usr/share/doc/${pkgname}"
    install -m 0644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
