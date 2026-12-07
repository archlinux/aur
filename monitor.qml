import QtQml
import "probe" as Position

Position.CaretProbe {
    id: monitor
    resultFile: @ANCHOR_FILE@
    Component.onCompleted: monitor.start()
}
