APP_STYLE = """
QMainWindow {
    background-color: #f4f7fb;
}

QLabel {
    color: #2c3e50;
    font-size: 13px;
    font-weight: 500;
}

QTableWidget {
    background-color: white;
    border: 2px solid #dbe4f0;
    border-radius: 14px;
    gridline-color: #ecf0f1;
    font-size: 13px;
    selection-background-color: #3498db;
    selection-color: white;
    padding: 5px;
}

QTableWidget::item {
    padding: 8px;
}

QTableWidget::item:selected {
    background-color: #3498db;
    color: white;
}

QHeaderView::section {
    background-color: #2563eb;
    color: white;
    padding: 10px;
    border: none;
    font-size: 13px;
    font-weight: bold;
}

QPushButton {
    background-color: #2563eb;
    color: white;
    border: none;
    border-radius: 10px;
    padding: 8px 14px;
    font-size: 13px;
    font-weight: bold;
    min-height: 18px;
    max-width: 180px;
}

QPushButton:hover {
    background-color: #1d4ed8;
}

QPushButton:pressed {
    background-color: #1e40af;
}

QPushButton:disabled {
    background-color: #b0b7c3;
    color: #eeeeee;
}

QLineEdit,
QTextEdit,
QComboBox {
    background-color: white;
    border: 1px solid #cfd8e3;
    border-radius: 10px;
    padding: 8px;
    font-size: 13px;
    color: #2c3e50;
}

QLineEdit:focus,
QTextEdit:focus,
QComboBox:focus {
    border: 2px solid #2563eb;
}

QTextEdit {
    background-color: white;
    border: 2px solid #dbe4f0;
    border-radius: 14px;
    padding: 14px;
}

QScrollBar:vertical {
    border: none;
    background: #ecf0f1;
    width: 10px;
    margin: 0px;
    border-radius: 5px;
}

QScrollBar::handle:vertical {
    background: #c0c6cf;
    border-radius: 5px;
    min-height: 20px;
}

QScrollBar::handle:vertical:hover {
    background: #95a5a6;
}

QMessageBox {
    background-color: white;
}

QSplitter::handle {
    background-color: #dfe6ee;
    width: 2px;
}
"""