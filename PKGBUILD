# Maintainer: lightjunction <lightjunction.me@gmail.com>

pkgname=astrbot-git
_pkgname=astrbot
_srcname=AstrBot
pkgver=4.30.4.r26.ge49716550
pkgrel=1

pkgver() {
    # shellcheck disable=SC2154 # makepkg provides srcdir.
    cd "$srcdir/$_srcname" || return 1
    # Keep VCS versions reproducible across clone configurations and Git versions.
    local _ver
    if _ver=$(git describe --long --tags --abbrev=9 2>/dev/null); then
        # Normalize git describe output like v4.22.2-66-gaa279f0c4 -> 4.22.2.r66.gaa279f0c4
        printf '%s' "$_ver" | sed 's/\([^-]*-g\)/r\1/;s/-/./g' | sed 's/^v//g'
    else
        # No tags reachable — use commit count + short hash
        printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=9 HEAD)"
    fi
}

pkgdesc="Agentic IM Chatbot infrastructure with systemd multi-instance support"
arch=('any')
url="https://github.com/AstrBotDevs/AstrBot"
license=('AGPL-3.0-only')

depends=('python>=3.12' 'uv' 'util-linux' 'gettext')
makedepends=('git')
optdepends=('certbot: HTTPS certificate helper for astrbotctl certbot')

provides=("$_pkgname")
conflicts=("$_pkgname")

source=(
    "git+https://github.com/AstrBotDevs/AstrBot.git#branch=master"
    "astrbotctl"
    "astrbotctl.functions"
    "astrbot@.service"
    "tmpl.conf"
    "no-dashboard-password-in-startup-log.patch"
)

sha256sums=('SKIP'
    '1447237e72553a161978e9842a498d56345c671b284db9dc482bfbe541c78a93'
    '8ace9ba6f96ff5883d256f4ef76b9aa6ab77cd11f4819f6cd616255ca0d5bc5a'
    '30d88bd2ade1ac0963e8c09721dbfc5c0fa72c0a1d6ec71ef04824dbe06a5372'
    '3e957409c2386f1730a1c4aac174a5a2390bf430646f0af752a750199df19e5f'
    'e6578fa3b374308bf906a2a821895ca3eb20072641b75ce5b8beb6a0fd661220')

install=astrbot-git.install

prepare() {
    # shellcheck disable=SC2154 # makepkg provides srcdir.
    cd "$srcdir/$_srcname" || return 1

    local target="astrbot/dashboard/server.py"
    local preimage_hash="735e4a88a2462cd83458656126f1bb1016008b91044932797a471191403f857f"
    local postimage_hash="cf4b73914eb4079d150e834cfb1cbda1d80a224fb3979203e46d931c1041cd90"
    local observed_hash

    _dashboard_credentials_hash() {
        python - "$1" <<'PY'
import ast
import hashlib
import pathlib
import sys

source = pathlib.Path(sys.argv[1]).read_bytes()
tree = ast.parse(source.decode("utf-8"))
matches = [
    node for node in ast.walk(tree)
    if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
    and node.name == "_build_dashboard_credentials_display"
]
if len(matches) != 1:
    raise SystemExit("expected one dashboard credential-display function")
node = matches[0]
lines = source.splitlines(keepends=True)
separator = lines[node.end_lineno:node.end_lineno + 1]
if separator != [b"\n"]:
    raise SystemExit("credential-display function must retain one reviewed separator line")
reviewed_span = b"".join(lines[node.lineno - 1:node.end_lineno + 1])
print(hashlib.sha256(reviewed_span).hexdigest())
PY
    }

    _assert_dashboard_credentials_postimage() {
        python - "$1" <<'PY'
import ast
import pathlib
import sys

tree = ast.parse(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
matches = [node for node in ast.walk(tree) if isinstance(node, ast.FunctionDef)
           and node.name == "_build_dashboard_credentials_display"]
if len(matches) != 1:
    raise SystemExit("expected one dashboard credential-display function")
node = matches[0]
if any(
    isinstance(part, ast.FormattedValue)
    and isinstance(part.value, ast.Name)
    and part.value.id == "generated_password"
    for part in ast.walk(node)
):
    raise SystemExit("generated dashboard password is still rendered")
clear_at = next((
    index for index, statement in enumerate(node.body)
    if isinstance(statement, ast.Expr)
    and isinstance(statement.value, ast.Call)
    and isinstance(statement.value.func, ast.Attribute)
    and statement.value.func.attr == "__setattr__"
    and len(statement.value.args) >= 2
    and isinstance(statement.value.args[1], ast.Constant)
    and statement.value.args[1].value == "_generated_dashboard_password"
), None)
if clear_at is None or not any(isinstance(statement, ast.Return) for statement in node.body[clear_at + 1:]):
    raise SystemExit("generated dashboard password is not cleared before the displayed return")
if not any(
    isinstance(part, ast.Constant)
    and isinstance(part.value, str)
    and "it is not logged" in part.value
    for part in ast.walk(node)
):
    raise SystemExit("password-free startup notice is missing")
PY
    }

    observed_hash="$(_dashboard_credentials_hash "$target")" || return 1
    case "$observed_hash" in
    "$preimage_hash")
        patch --dry-run --batch --forward --fuzz=0 -p1 -i "$srcdir/no-dashboard-password-in-startup-log.patch" || return 1
        patch --batch --forward --fuzz=0 -p1 -i "$srcdir/no-dashboard-password-in-startup-log.patch" || return 1
        ;;
    "$postimage_hash")
        git diff --quiet -- "$target" && {
            error "dashboard credential postimage is clean upstream code; review before accepting it"
            return 1
        }
        patch --reverse --dry-run --batch --forward --fuzz=0 -p1 -i "$srcdir/no-dashboard-password-in-startup-log.patch" || {
            error "dashboard credential postimage is not reversibly produced by the reviewed patch"
            return 1
        }
        ;;
    *)
        error "dashboard credential-display function has an unreviewed preimage"
        return 1
        ;;
    esac

    [ "$(_dashboard_credentials_hash "$target")" = "$postimage_hash" ] || {
        error "dashboard credential patch did not produce the reviewed postimage"
        return 1
    }
    _assert_dashboard_credentials_postimage "$target"
}

check() {
    # shellcheck disable=SC2154 # makepkg provides srcdir.
    cd "$srcdir/$_srcname" || return 1
    local _errcnt=0
    local _prompt_file="astrbot/core/astr_main_agent_resources.py"

    if [ -f astrbot/core/tools/prompts.py ]; then
        _prompt_file="astrbot/core/tools/prompts.py"
    fi

    # Syntax check: compile all .py files in key modules
    python -m py_compile astrbot/core/astr_main_agent_resources.py || _errcnt=$((_errcnt + 1))
    python -m py_compile astrbot/dashboard/server.py || _errcnt=$((_errcnt + 1))
    python -m py_compile astrbot/core/astr_agent_tool_exec.py || _errcnt=$((_errcnt + 1))
    python -m py_compile "$_prompt_file" || _errcnt=$((_errcnt + 1))
    python -m py_compile astrbot/core/core_lifecycle.py || _errcnt=$((_errcnt + 1))
    python -m py_compile astrbot/core/db/sqlite.py || _errcnt=$((_errcnt + 1))

    # Symbol checks (曾炸过的 import 路径)
    grep -q "class AstrBotDashboard" astrbot/dashboard/server.py || _errcnt=$((_errcnt + 1))
    if grep -R --include="*.py" -q "BACKGROUND_TASK_WOKE_USER_PROMPT" astrbot/core; then
        grep -q "BACKGROUND_TASK_WOKE_USER_PROMPT" "$_prompt_file" || _errcnt=$((_errcnt + 1))
    fi
    if grep -R --include="*.py" -q "CONVERSATION_HISTORY_INJECT_PREFIX" astrbot/core; then
        grep -q "CONVERSATION_HISTORY_INJECT_PREFIX" "$_prompt_file" || _errcnt=$((_errcnt + 1))
    fi
    grep -q "class AstrBotCoreLifecycle" astrbot/core/core_lifecycle.py || _errcnt=$((_errcnt + 1))
    if grep -Fq 'Initial password: {generated_password}' astrbot/dashboard/server.py; then
        echo "❌ dashboard credential patch did not remove password interpolation"
        _errcnt=$((_errcnt + 1))
    fi

    [ "$_errcnt" -eq 0 ] || {
        echo "❌ check() failed with $_errcnt error(s)"
        exit 1
    }
}

package() {
    # shellcheck disable=SC2154 # makepkg provides pkgdir.
    install -dm755 "$pkgdir/opt/astrbot"

    # The VCS source extracts to AstrBot/, while the package name stays lowercase.
    # Use dotglob so hidden files are included in the application payload.
    shopt -s dotglob
    cp -a "$srcdir"/"$_srcname"/* "$pkgdir/opt/astrbot/"
    shopt -u dotglob

    # Runtime payload is package-managed; do not ship VCS history or alternates.
    rm -rf "$pkgdir/opt/astrbot/.git"

    # Store version inside the application directory
    echo "$pkgver" >"$pkgdir/opt/astrbot/.version"

    if [ -f "$pkgdir/opt/astrbot/LICENSE" ]; then
        install -Dm644 "$pkgdir/opt/astrbot/LICENSE" \
            "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    else
        install -Dm644 /dev/null "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    fi

    install -Dm644 "$srcdir/tmpl.conf" "$pkgdir/etc/astrbot/tmpl.conf"
    install -Dm755 "$srcdir/astrbotctl" "$pkgdir/usr/bin/astrbotctl"
    install -Dm644 "$srcdir/astrbotctl.functions" \
        "$pkgdir/usr/bin/astrbotctl.functions"
    install -Dm644 "$srcdir/astrbot@.service" \
        "$pkgdir/usr/lib/systemd/system/astrbot@.service"
}
