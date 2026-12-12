"""Environment defaults for every python of this package's venv.

hermes.pth imports this module at interpreter start. So the values reach
/usr/bin/hermes, the gateway service unit and the command
`hermes --print-runtime-command` reports. A value already set wins, an empty
one included.
"""
import os

# Lazy installs would target the root-owned venv. The package ships the
# extras users need instead.
os.environ.setdefault("HERMES_DISABLE_LAZY_INSTALLS", "1")

# browser-harness would ask for its self-update, which cannot write to the
# root-owned venv.
os.environ.setdefault("BH_UPDATE_CHECK", "0")

# The webapp bundle this package ships (`hermes webapp`, served by the
# gateway): hermes serves it as it is instead of building one into the
# root-owned tree.
os.environ.setdefault("HERMES_WEBAPP_DIST", "/opt/hermes-agent/apps/desktop/dist-webapp")
