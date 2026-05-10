# Nama: [Nama Anda]
# NIM: [NIM Anda]
# Kelas: [Kelas Anda]

import re

from PySide6.QtWidgets import (
    QDialog,
    QVBoxLayout,
    QFormLayout,
    QLineEdit,
    QTextEdit,
    QPushButton,
    QComboBox,
    QMessageBox
)


class PostForm(QDialog):

    def __init__(
        self,
        parent=None,
        data=None
    ):
        super().__init__(parent)

        self.setWindowTitle(
            "Post Form"
        )

        self.resize(450, 350)

        self.setup_ui()

        if data:
            self.load_data(data)

    # =========================
    # UI
    # =========================

    def setup_ui(self):

        layout = QVBoxLayout()

        form_layout = QFormLayout()

        # =========================
        # INPUTS
        # =========================

        self.title_input = QLineEdit()

        self.body_input = QTextEdit()

        self.author_input = QLineEdit()

        self.slug_input = QLineEdit()

        self.status_input = QComboBox()

        self.status_input.addItems([
            "published",
            "draft"
        ])

        # =========================
        # AUTO GENERATE SLUG
        # =========================

        self.title_input.textChanged.connect(
            self.generate_slug
        )

        # =========================
        # PLACEHOLDER
        # =========================

        self.title_input.setPlaceholderText(
            "Masukkan judul post"
        )

        self.body_input.setPlaceholderText(
            "Masukkan isi post"
        )

        self.author_input.setPlaceholderText(
            "Masukkan nama author"
        )

        self.slug_input.setPlaceholderText(
            "Slug otomatis dibuat dari title"
        )

        # =========================
        # FORM
        # =========================

        form_layout.addRow(
            "Title",
            self.title_input
        )

        form_layout.addRow(
            "Body",
            self.body_input
        )

        form_layout.addRow(
            "Author",
            self.author_input
        )

        form_layout.addRow(
            "Slug",
            self.slug_input
        )

        form_layout.addRow(
            "Status",
            self.status_input
        )

        layout.addLayout(
            form_layout
        )

        # =========================
        # SAVE BUTTON
        # =========================

        self.save_button = QPushButton(
            "Save Post"
        )

        self.save_button.clicked.connect(
            self.validate_form
        )

        layout.addWidget(
            self.save_button
        )

        self.setLayout(layout)

    # =========================
    # AUTO SLUG
    # =========================

    def generate_slug(self, text):

        slug = text.lower()

        # hapus karakter aneh
        slug = re.sub(
            r'[^a-z0-9\s-]',
            '',
            slug
        )

        # ganti spasi jadi -
        slug = re.sub(
            r'\s+',
            '-',
            slug
        )

        # hapus --
        slug = re.sub(
            r'-+',
            '-',
            slug
        )

        self.slug_input.setText(
            slug
        )

    # =========================
    # VALIDATION
    # =========================

    def validate_form(self):

        if not self.title_input.text().strip():

            QMessageBox.warning(
                self,
                "Warning",
                "Title wajib diisi!"
            )

            return

        if not self.body_input.toPlainText().strip():

            QMessageBox.warning(
                self,
                "Warning",
                "Body wajib diisi!"
            )

            return

        if not self.author_input.text().strip():

            QMessageBox.warning(
                self,
                "Warning",
                "Author wajib diisi!"
            )

            return

        if not self.slug_input.text().strip():

            QMessageBox.warning(
                self,
                "Warning",
                "Slug wajib diisi!"
            )

            return

        self.accept()

    # =========================
    # LOAD DATA
    # =========================

    def load_data(self, data):

        self.title_input.setText(
            data.get("title", "")
        )

        self.body_input.setPlainText(
            data.get("body", "")
        )

        self.author_input.setText(
            data.get("author", "")
        )

        self.slug_input.setText(
            data.get("slug", "")
        )

        status = data.get(
            "status",
            "draft"
        )

        index = self.status_input.findText(
            status
        )

        if index >= 0:

            self.status_input.setCurrentIndex(
                index
            )

    # =========================
    # GET DATA
    # =========================

    def get_data(self):

        return {
            "title": self.title_input.text(),
            "body": self.body_input.toPlainText(),
            "author": self.author_input.text(),
            "slug": self.slug_input.text(),
            "status": self.status_input.currentText()
        }