# Maintainer: Bryan Everly <bryan@theeverlys.com>
#
# AUR package.
#
# Until 2026-12-01 this installed openSUSE's unit, which runs
# /opt/sysmanage-agent/.venv/bin/python3 (this package installs to
# /usr/lib/sysmanage-agent) as a sysmanage-agent user nothing created, with no
# sudoers file: the agent could not start.  installer/arch/ now holds Arch's
# own unit, sysusers.d and tmpfiles.d entries and sudoers file; pacman's
# systemd hooks create the account and directories.
#
# pkgver is bumped to the release tag value by the ``aur`` job in
# build-and-release.yml at publish time; do not hand-edit when releasing.
# The ``0.0.0`` literal below is the sentinel sed-replace target.
#
# Dependency translation reference (see installer/opensuse/sysmanage-agent.spec
# and requirements.txt):
#   websockets   -> python-websockets
#   PyYAML       -> python-yaml
#   aiohttp      -> python-aiohttp
#   cryptography -> python-cryptography
#   psutil       -> python-psutil
#   bcrypt       -> python-bcrypt
#   aiofiles     -> python-aiofiles
#   SQLAlchemy   -> python-sqlalchemy
#   alembic      -> python-alembic
#   defusedxml   -> python-defusedxml
pkgname=sysmanage-agent
pkgver=3.16.1.24
pkgrel=1
pkgdesc="Cross-platform system management agent for SysManage"
arch=('any')
url="https://github.com/bceverly/sysmanage-agent"
license=('AGPL-3.0-or-later')
depends=(
    'python>=3.11'
    'python-aiohttp'
    'python-yaml'
    'python-bcrypt'
    'python-psutil'
    'python-cryptography'
    'python-websockets'
    'python-sqlalchemy'
    'python-aiofiles'
    'python-alembic'
    'python-defusedxml'
    'python-packaging'
    'python-idna'
    'python-mako'
    'sudo'
    # The agent upgrades itself by building this package (makepkg).
    'fakeroot'
)
# gettext: msgfmt compiles the translations (.mo is not in the source tree).
makedepends=('gettext')
# Pure Python: nothing to strip, no debug package.
options=('!strip' '!debug')
backup=('etc/sysmanage-agent.yaml' 'etc/sysmanage-agent-helper.json')
install=sysmanage-agent.install
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/bceverly/sysmanage-agent/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('2a0318b57aa2d28c8406d4ae79bb846b1ff0a8dac8c8f2a034c2a6f22918e9c2')

build() {
    cd "${srcdir}/${pkgname}-${pkgver}"
    # The release tarball carries the .po catalogs only (.mo is gitignored):
    # without this every host ran the agent in English whatever its locale.
    for po in src/i18n/locales/*/LC_MESSAGES/messages.po; do
        msgfmt -o "${po%.po}.mo" "$po"
    done
}

package() {
    cd "${srcdir}/${pkgname}-${pkgver}"

    # Install the agent script + supporting Python tree under
    # /usr/lib/sysmanage-agent (Arch convention for non-package
    # Python apps that ship as a runnable directory).
    install -d "${pkgdir}/usr/lib/${pkgname}"
    install -m 0644 main.py "${pkgdir}/usr/lib/${pkgname}/main.py"
    install -m 0644 alembic.ini "${pkgdir}/usr/lib/${pkgname}/alembic.ini"
    cp -r src "${pkgdir}/usr/lib/${pkgname}/"
    [ -d alembic ] && cp -r alembic "${pkgdir}/usr/lib/${pkgname}/" || true

    # Console launcher
    install -d "${pkgdir}/usr/bin"
    cat > "${pkgdir}/usr/bin/${pkgname}" <<'LAUNCH_EOF'
#!/bin/sh
exec /usr/bin/python3 /usr/lib/sysmanage-agent/main.py "$@"
LAUNCH_EOF
    chmod 0755 "${pkgdir}/usr/bin/${pkgname}"

    # systemd unit, its account and its directories (Arch's own: the
    # agent lives in /usr/lib/sysmanage-agent and runs the system python)
    install -Dm 0644 installer/arch/sysmanage-agent.service \
        "${pkgdir}/usr/lib/systemd/system/${pkgname}.service"
    install -Dm 0644 installer/arch/sysmanage-agent.sysusers \
        "${pkgdir}/usr/lib/sysusers.d/${pkgname}.conf"
    install -Dm 0644 installer/arch/sysmanage-agent.tmpfiles \
        "${pkgdir}/usr/lib/tmpfiles.d/${pkgname}.conf"

    # What the agent may run as root (the directory belongs to sudo)
    install -Dm 0440 installer/arch/sysmanage-agent.sudoers \
        "${pkgdir}/etc/sudoers.d/${pkgname}"
    chmod 0750 "${pkgdir}/etc/sudoers.d"

    # The malware-scan helper the other packages ship as
    # /usr/sbin/sysmanage-malware-scan (Arch's /usr/sbin is /usr/bin)
    install -Dm 0755 installer/common/malware-scan \
        "${pkgdir}/usr/bin/sysmanage-malware-scan"
    # The restore drill allow-list helper (/usr/sbin is /usr/bin on Arch).
    install -Dm 0755 installer/common/drill-firewall \
        "${pkgdir}/usr/bin/sysmanage-drill-firewall"
    # The narrow root helper (/usr/sbin is /usr/bin on Arch) and its
    # root-owned rules, kept across upgrades by ``backup=()``.
    install -Dm 0755 installer/common/agent-helper \
        "${pkgdir}/usr/bin/sysmanage-agent-helper"
    install -Dm 0644 installer/common/agent-helper-crypto \
        "${pkgdir}/usr/bin/sysmanage-agent-helper-crypto"
    install -Dm 0644 installer/common/agent-helper-repos \
        "${pkgdir}/usr/bin/sysmanage-agent-helper-repos"
    install -Dm 0644 installer/common/agent-helper-files \
        "${pkgdir}/usr/bin/sysmanage-agent-helper-files"
    install -Dm 0644 installer/common/agent-helper-plan \
        "${pkgdir}/usr/bin/sysmanage-agent-helper-plan"
    install -Dm 0644 installer/common/agent-helper-run \
        "${pkgdir}/usr/bin/sysmanage-agent-helper-run"
    install -Dm 0644 installer/common/agent-helper-ops \
        "${pkgdir}/usr/bin/sysmanage-agent-helper-ops"
    install -Dm 0644 installer/common/agent-helper-backup \
        "${pkgdir}/usr/bin/sysmanage-agent-helper-backup"
    install -Dm 0644 installer/common/agent-helper.json \
        "${pkgdir}/etc/sysmanage-agent-helper.json"

    # Example config -- package owns this path via the ``backup=()`` entry
    # so pacman keeps user edits on upgrade.
    install -d "${pkgdir}/etc"
    install -m 0640 sysmanage-agent-system.yaml \
        "${pkgdir}/etc/sysmanage-agent.yaml"

    # License + docs
    install -d "${pkgdir}/usr/share/licenses/${pkgname}"
    install -m 0644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -d "${pkgdir}/usr/share/doc/${pkgname}"
    install -m 0644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
