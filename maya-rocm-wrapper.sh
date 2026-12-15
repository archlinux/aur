#!/bin/sh
# Launch Project Maya from the packaged tree. The dashboard/API server itself
# is pure Python and needs no GPU; an actual model run needs a supported AMD
# GPU and model files set up separately.
exec python /opt/project-maya/maya.py "$@"
