#!/usr/bin/python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Read-only desktop viewer for Legion SQLite projects."""
import argparse
from contextlib import closing
from pathlib import Path
import sqlite3
import sys

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QIcon
from PyQt6.QtWidgets import (
    QAbstractItemView, QApplication, QFileDialog, QHeaderView, QMainWindow,
    QMessageBox, QSplitter, QTabWidget, QTableWidget, QTableWidgetItem,
)


HOSTS = "SELECT id, ip, hostname, status, osMatch FROM hostObj ORDER BY ip, id"
PORTS = """
    SELECT p.portId, p.protocol, p.state, s.name, s.product, s.version
    FROM portObj AS p
    LEFT JOIN serviceObj AS s ON p.serviceId = s.id
    WHERE p.hostId = ?
    ORDER BY CAST(p.portId AS INTEGER), p.protocol
"""
NOTES = "SELECT text FROM note WHERE hostId = ? ORDER BY id"


class Project:
    def __init__(self, path):
        self.path = path.resolve(strict=True)

    def query(self, statement, params=()):
        with closing(sqlite3.connect(self.path.as_uri() + "?mode=ro", uri=True, timeout=1)) as db:
            db.execute("PRAGMA query_only=ON")
            db.execute("PRAGMA trusted_schema=OFF")
            return db.execute(statement, params).fetchall()

    def hosts(self):
        return self.query(HOSTS)

    def details(self, host_id):
        return self.query(PORTS, (host_id,)), self.query(NOTES, (host_id,))


def table(headers):
    result = QTableWidget(0, len(headers))
    result.setHorizontalHeaderLabels(headers)
    result.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
    result.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
    result.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
    result.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
    return result


def fill(widget, rows):
    widget.clearContents()
    widget.setRowCount(len(rows))
    for row_index, row in enumerate(rows):
        for column, value in enumerate(row):
            widget.setItem(row_index, column, QTableWidgetItem("" if value is None else str(value)))


class Window(QMainWindow):
    def __init__(self):
        super().__init__()
        self.project = None
        self.host_ids = []
        self.setWindowTitle("Legion")
        self.setWindowIcon(QIcon(str(Path(__file__).resolve().with_name("legion-gui.svg"))))
        self.resize(1040, 620)

        file_menu = self.menuBar().addMenu("&Datei")
        file_menu.addAction("&Projekt öffnen…", "Ctrl+O", self.choose_project)
        file_menu.addAction("&Beenden", "Ctrl+Q", self.close)

        self.hosts = table(("IP-Adresse", "Hostname", "Status", "Betriebssystem"))
        self.ports = table(("Port", "Protokoll", "Status", "Dienst", "Produkt", "Version"))
        self.notes = table(("Notiz",))
        self.notes.setWordWrap(True)
        tabs = QTabWidget()
        tabs.addTab(self.ports, "Ports und Dienste")
        tabs.addTab(self.notes, "Notizen")
        layout = QSplitter(Qt.Orientation.Vertical)
        layout.addWidget(self.hosts)
        layout.addWidget(tabs)
        layout.setSizes([280, 300])
        self.setCentralWidget(layout)
        self.hosts.currentCellChanged.connect(self.select_host)
        self.statusBar().showMessage("Öffne eine Legion-Projektdatei mit Strg+O.")

    def choose_project(self):
        name, _ = QFileDialog.getOpenFileName(
            self, "Legion-Projekt öffnen", "", "Legion-Projekte (*.legion *.sqlite *.db);;Alle Dateien (*)"
        )
        if name:
            self.open_project(Path(name))

    def open_project(self, path):
        try:
            project = Project(path)
            rows = project.hosts()
            project.details(None)
        except (OSError, sqlite3.Error) as exc:
            QMessageBox.warning(self, "Projekt konnte nicht geöffnet werden", str(exc))
            return False

        self.project = project
        self.host_ids = [row[0] for row in rows]
        blocked = self.hosts.blockSignals(True)
        try:
            fill(self.hosts, [row[1:] for row in rows])
            self.hosts.clearSelection()
            self.hosts.setCurrentCell(-1, -1)
        finally:
            self.hosts.blockSignals(blocked)
        self.setWindowTitle(f"{project.path.name} — Legion")
        self.statusBar().showMessage(f"{len(rows)} Hosts · Schreibgeschützt")
        fill(self.ports, [])
        fill(self.notes, [])
        if rows:
            self.hosts.setCurrentCell(0, 0)
        return True

    def select_host(self, row, *_):
        if self.project is None or not 0 <= row < len(self.host_ids):
            return
        try:
            ports, notes = self.project.details(self.host_ids[row])
        except sqlite3.Error as exc:
            fill(self.ports, [])
            fill(self.notes, [])
            self.statusBar().showMessage(f"Hostdaten konnten nicht gelesen werden: {exc}")
            return
        fill(self.ports, ports)
        fill(self.notes, notes)
        self.notes.resizeRowsToContents()


def main():
    parser = argparse.ArgumentParser(description="Legion-Projekte schreibgeschützt anzeigen")
    parser.add_argument("project", nargs="?", type=Path, help="Local Legion SQLite project file")
    args = parser.parse_args()
    app = QApplication([sys.argv[0]])
    window = Window()
    window.show()
    if args.project and not window.open_project(args.project):
        return 2
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
