#!/usr/bin/env python3
"""Fit Omarchy's shell to a system it does not own. Usage: adapt.py <omarchy tree>

Every edit checks what it replaces, so an upstream change stops the build."""
import json, re, sys
from pathlib import Path

root = Path(sys.argv[1])

def edit(name, *pairs):
    path = root / name; text = path.read_text()
    for old, new in pairs:
        if text.count(old) != 1: sys.exit(f"{name}: expected once, found {text.count(old)}: {old!r}")
        text = text.replace(old, new)
    path.write_text(text)

# Menu entries that need Omarchy's packages, boot setup or repositories.
HIDE = """install.ai install.cli install.service install.development install.editor install.gaming install.browser
    install.windows install.preinstalls install.style.font.maple
    remove.ai remove.cli remove.service remove.development remove.gaming remove.browser remove.preinstalls
    remove.factory-reset remove.security.fido2 remove.security.fingerprint
    update.channel update.password setup.region.edition
    setup.security.fido2 setup.security.fingerprint setup.security.passwordless-sudo
    setup.security.passwordless-login setup.security.secure-boot
    system.screensaver trigger.toggle.screensaver-on trigger.toggle.screensaver-off
    appearance.branding.screensaver trigger.share learn.herdr-keybindings""".split()
path = root / "default/omarchy/omarchy-menu.jsonc"
menu = json.loads(re.sub(r",(\s*[}\]])", r"\1", re.sub(r"^\s*//.*$", "", path.read_text(), flags=re.M)))
for name in HIDE:
    gone = [k for k in menu if k == name or k.startswith(name + ".")]
    if not gone: print(f"menu: nothing to hide for {name}", file=sys.stderr)
    for k in gone: del menu[k]
menu["update.omarchy"]["label"] = "System"
path.write_text(json.dumps(menu, ensure_ascii=False, indent=2) + "\n")
for path in root.glob("default/i18n/*/menu.json"):          # drop the translated "Omarchy" label
    words = json.loads(path.read_text())
    if words.pop("update.omarchy", None): path.write_text(json.dumps(words, ensure_ascii=False, indent=2) + "\n")

# No screensaver; the lock timer stays. Pin only apps that stock Arch users may have.
path = root / "config/omarchy/shell.json"; shell = json.loads(path.read_text())
if "screensaver" not in shell["idle"]: sys.exit("shell.json: idle.screensaver is gone")
shell["idle"]["screensaver"] = 0
def pins(node):
    if isinstance(node, dict):
        for k, v in node.items():
            if isinstance(v, list) and "folio" in v: node[k] = [a for a in v if not a.startswith("oma") and a not in OURS]
            else: pins(v)
    elif isinstance(node, list): [pins(v) for v in node]
OURS = {"folio", "herdr", "cliamp", "aether"}
pins(shell); path.write_text(json.dumps(shell, ensure_ascii=False, indent=2) + "\n")
edit("shell/plugins/services/idle/Service.qml", ("defaultScreensaverSeconds: 150", "defaultScreensaverSeconds: 0"))

# Key bindings for Omarchy's preinstalled apps and DHH's web apps: off unless asked for.
edit("default/hypr/helpers.lua", (
    'return not file_exists((os.getenv("HOME") or "") .. "/.local/state/omarchy/preinstalls-removed")', "return false"))
edit("config/hypr/hyprland.lua", ("-- omarchy_preinstalled_bindings = false", "-- omarchy_preinstalled_bindings = true"))
edit("default/hypr/bindings/utilities.lua",
     ('o.bind("SUPER + CTRL + K", "Herdr keybindings", "omarchy-menu-herdr-keybindings")\n', ""),
     ('o.bind("SUPER + CTRL + S", "Share", { menu = "share" })\n', ""))

# Clipboard images open in satty instead of Omarchy's screenshot app.
edit("bin/omarchy-clipboard-open", ('exec omasnap --notify "$path"', 'exec satty --filename "$path" --copy-command wl-copy'))

# Record into ~/Videos even if nothing has created it yet.
edit("bin/omarchy-capture-screenrecording", ('if [[ ! -d $OUTPUT_DIR ]]; then\n', 'mkdir -p "$OUTPUT_DIR"\nif [[ ! -d $OUTPUT_DIR ]]; then\n'))

# Recolored app icons stay in Whelk's own data directory, not in ~/.local/share
# where every desktop would pick them up.
edit("bin/omarchy-theme-set-icons", (
    'LINKS="${XDG_DATA_HOME:-$HOME/.local/share}/icons/hicolor/scalable/apps"', 'LINKS="$CURRENT/share/icons/hicolor/scalable/apps"'))
env = root / "default/uwsm/env.d/10-omarchy"
env.write_text(env.read_text().rstrip("\n") + """

# whelk: icons in the theme's colors, for this session only
export XDG_DATA_DIRS="$HOME/.local/state/omarchy/current/share:${XDG_DATA_DIRS:-/usr/local/share:/usr/share}"
""")

# Every start and restart of the shell goes through this script.
edit("bin/omarchy-launch-shell", ("run_shell() {\n", r"""# Icons in the theme's colors, for this session only. uwsm sessions have this set.
data=$HOME/.local/state/omarchy/current/share
if [[ :${XDG_DATA_DIRS:-}: != *:$data:* ]]; then
  export XDG_DATA_DIRS="$data:${XDG_DATA_DIRS:-/usr/local/share:/usr/share}"
fi

# The shell draws with the system's monospace font, which can be anything. Prefer
# the one it is designed for, in the shell alone, unless the user has set fonts.
if [[ -z ${FONTCONFIG_FILE:-} && ! -e ${XDG_CONFIG_HOME:-$HOME/.config}/fontconfig ]]; then
  export FONTCONFIG_FILE="$OMARCHY_PATH/default/fonts/whelk-fonts.conf"
fi

run_shell() {
"""))

# These rewrite the user's own editor settings, note vaults and browser policy,
# which other desktops see too. Off unless asked for: omarchy-toggle theme-vscode
path = root / "bin/omarchy-theme-set"; text = path.read_text()
head, start, rest = text.partition("other_theme_commands=(\n"); body, end, tail = rest.partition("\n)\n")
apps = ["vscode", "obsidian", "browser"]
for app in apps:
    if body.count(f"  omarchy-theme-set-{app}\n") + body.endswith(f"  omarchy-theme-set-{app}") != 1: sys.exit(f"omarchy-theme-set: {app} moved")
    body = body.replace(f"  omarchy-theme-set-{app}\n", "")
path.write_text(head + start + body + end + f"""for app in {' '.join(apps)}; do
  if omarchy-toggle-enabled "theme-$app"; then other_theme_commands+=("omarchy-theme-set-$app"); fi
done
""" + tail)

# The boot splash colors belong to Omarchy's login screen.
(root / "bin/omarchy-theme-set-splash").write_text("#!/bin/bash\n\n# omarchy:hidden=true\n\n# whelk: no boot splash to color.\nexit 0\n")
