#include <core/rect.h>
#include <inputmethod.h>
#include <main.h>
#include <wayland_server.h>
#include <window.h>
#include <workspace.h>

#include <QFile>
#include <QQmlExtensionPlugin>
#include <QPointer>
#include <QSaveFile>
#include <QTextStream>
#include <QTimer>
#include <qqml.h>

class CaretProbe : public QObject
{
    Q_OBJECT
    Q_PROPERTY(QString resultFile MEMBER m_resultFile)

public:
    using QObject::QObject;

    ~CaretProbe() override
    {
        if (!m_resultFile.isEmpty()) {
            QFile::remove(m_resultFile);
            QFile::remove(m_resultFile + QStringLiteral(".ready"));
        }
    }

    Q_INVOKABLE void start()
    {
        if (m_input || m_resultFile.isEmpty()) {
            return;
        }
        const auto *app = qobject_cast<KWin::Application *>(QCoreApplication::instance());
        if (!app || !app->inputMethod() || !KWin::waylandServer() || !KWin::workspace()) {
            return;
        }

        m_input = app->inputMethod();
        m_app = app;
        connect(m_input, &KWin::InputMethod::cursorRectangleChanged, this, &CaretProbe::scheduleRefresh);
        connect(m_input, &KWin::InputMethod::activeChanged, this, &CaretProbe::contextChanged);
        connect(m_input, &KWin::InputMethod::activeWindowChanged, this, &CaretProbe::contextChanged);
        connect(m_input, &KWin::InputMethod::activeClientSupportsTextInputChanged, this, &CaretProbe::contextChanged);
        connect(app, &KWin::Application::xwaylandScaleChanged, this, &CaretProbe::scheduleRefresh);
        connect(KWin::workspace(), &KWin::Workspace::windowActivated, this, &CaretProbe::contextChanged);
        m_refresh.setSingleShot(true);
        connect(&m_refresh, &QTimer::timeout, this, &CaretProbe::publish);
        publish();

        QSaveFile ready(m_resultFile + QStringLiteral(".ready"));
        if (ready.open(QIODevice::WriteOnly)) {
            ready.write("ready\n");
            ready.commit();
        }
    }

private:
    void scheduleRefresh()
    {
        m_refresh.start(0);
    }

    void clearAnchor()
    {
        QFile::remove(m_resultFile);
        m_last = {};
    }

    void contextChanged()
    {
        clearAnchor();
        scheduleRefresh();
    }

    QRect currentAnchor() const
    {
        const auto *server = KWin::waylandServer();
        const auto *window = m_input ? m_input->activeWindow() : nullptr;
        if (!server || !window || window != KWin::workspace()->activeWindow() ||
            !m_input->isActive() || window->isInputMethod() || window->isLockScreen() ||
            window->isLockScreenOverlay() || server->isScreenLocked()) {
            return {};
        }
        // KWin's WaylandWindow metaobject is private, so use QObject's type query.
        if (!window->inherits("KWin::WaylandWindow")) {
            return {};
        }
        const auto scale = m_app->xwaylandScale();
        if (!(scale > 0 && scale < 16)) {
            return {};
        }
        const auto caret = m_input->cursorRectangle().scaled(scale);
        // Match the watcher's bounds before rounding any client-supplied coordinates.
        if (!(qAbs(caret.x()) <= 65535 && qAbs(caret.y()) <= 65535 &&
              caret.width() >= 0 && caret.width() <= 4095 &&
              caret.height() >= 0.5 && caret.height() <= 1023)) {
            return {};
        }
        return QRect(qRound(caret.x()), qRound(caret.y()),
                     qMax(1, qRound(caret.width())), qRound(caret.height()));
    }

    void publish()
    {
        const auto anchor = currentAnchor();
        if (!anchor.isValid()) {
            clearAnchor();
            return;
        }
        if (anchor == m_last) {
            return;
        }

        QSaveFile output(m_resultFile);
        if (!output.open(QIODevice::WriteOnly | QIODevice::Text)) {
            return;
        }
        QTextStream stream(&output);
        stream << anchor.x() << ' ' << anchor.y() << ' ' << anchor.width() << ' ' << anchor.height() << Qt::endl;
        if (output.commit()) {
            m_last = anchor;
        }
    }

    QString m_resultFile;
    QPointer<KWin::InputMethod> m_input;
    const KWin::Application *m_app = nullptr;
    QTimer m_refresh;
    QRect m_last;
};

class CaretProbePlugin : public QQmlExtensionPlugin
{
    Q_OBJECT
    Q_PLUGIN_METADATA(IID QQmlExtensionInterface_iid)
public:
    void registerTypes(const char *uri) override
    {
        qmlRegisterType<CaretProbe>(uri, 1, 0, "CaretProbe");
    }
};

#include "caretprobe.moc"
