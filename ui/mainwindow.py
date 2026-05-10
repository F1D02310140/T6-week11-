# Nama: [Nama Anda]
# NIM: [NIM Anda]
# Kelas: [Kelas Anda]

from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QTextEdit,
    QMessageBox,
    QLabel,
    QHeaderView,
    QSplitter
)

from PySide6.QtCore import (
    Qt,
    QThread
)

from workers.apiworker import ApiWorker
from widgets.postform import PostForm
from ui.styles import APP_STYLE


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.selected_post_id = None
        self.selected_post_data = None

        self.setWindowTitle("Post Manager")

        self.resize(1200, 700)

        self.setStyleSheet(APP_STYLE)

        self.setup_ui()

        self.load_posts()

    # =========================
    # UI
    # =========================

    def setup_ui(self):

        main_widget = QWidget()

        main_layout = QVBoxLayout()

        main_layout.setContentsMargins(
            18,
            18,
            18,
            18
        )

        main_layout.setSpacing(12)

        # =========================
        # HEADER
        # =========================

        header_title = QLabel(
            "📌 Post Manager Dashboard"
        )

        header_title.setStyleSheet("""
            font-size: 28px;
            font-weight: bold;
            color: #0f172a;
        """)

        header_subtitle = QLabel(
            "Manage posts using REST API with PySide6 & QThread"
        )

        header_subtitle.setStyleSheet("""
            font-size: 13px;
            color: #64748b;
        """)

        # =========================
        # BUTTONS
        # =========================

        button_layout = QHBoxLayout()

        button_layout.setSpacing(10)

        self.load_button = QPushButton(
            "Load Posts"
        )

        self.add_button = QPushButton(
            "Add Post"
        )

        self.edit_button = QPushButton(
            "Edit Post"
        )

        self.delete_button = QPushButton(
            "Delete Post"
        )

        self.edit_button.setEnabled(False)

        self.delete_button.setEnabled(False)

        button_layout.addWidget(
            self.load_button
        )

        button_layout.addWidget(
            self.add_button
        )

        button_layout.addWidget(
            self.edit_button
        )

        button_layout.addWidget(
            self.delete_button
        )

        button_layout.addStretch()

        # =========================
        # LOADING LABEL
        # =========================

        self.loading_label = QLabel("")

        self.loading_label.setStyleSheet("""
            color: #2563eb;
            font-size: 13px;
            font-weight: bold;
        """)

        # =========================
        # TABLE
        # =========================

        self.table = QTableWidget()

        self.table.setColumnCount(4)

        self.table.setHorizontalHeaderLabels([
            "ID",
            "Title",
            "Author",
            "Status"
        ])

        self.table.setAlternatingRowColors(True)

        self.table.setShowGrid(False)

        self.table.verticalHeader().setVisible(False)

        self.table.horizontalHeader().setSectionResizeMode(
            QHeaderView.Stretch
        )

        self.table.setSelectionBehavior(
            QTableWidget.SelectRows
        )

        # =========================
        # DETAIL PANEL
        # =========================

        self.detail_panel = QTextEdit()

        self.detail_panel.setReadOnly(True)

        self.detail_panel.setPlaceholderText(
            "Detail post akan tampil di sini..."
        )

        # =========================
        # SPLITTER
        # =========================

        splitter = QSplitter(
            Qt.Horizontal
        )

        splitter.addWidget(
            self.table
        )

        splitter.addWidget(
            self.detail_panel
        )

        splitter.setSizes([
            750,
            450
        ])

        # =========================
        # ADD TO MAIN LAYOUT
        # =========================

        main_layout.addWidget(
            header_title
        )

        main_layout.addWidget(
            header_subtitle
        )

        main_layout.addLayout(
            button_layout
        )

        main_layout.addWidget(
            self.loading_label
        )

        # penting supaya isi penuh
        main_layout.addWidget(
            splitter,
            1
        )

        main_widget.setLayout(
            main_layout
        )

        self.setCentralWidget(
            main_widget
        )

        # =========================
        # SIGNALS
        # =========================

        self.load_button.clicked.connect(
            self.load_posts
        )

        self.add_button.clicked.connect(
            self.add_post
        )

        self.edit_button.clicked.connect(
            self.edit_post
        )

        self.delete_button.clicked.connect(
            self.delete_post
        )

        self.table.cellClicked.connect(
            self.select_post
        )

    # =========================
    # LOADING
    # =========================

    def set_loading(
        self,
        is_loading=True,
        text="Loading..."
    ):

        self.loading_label.setText(
            text if is_loading else ""
        )

        self.load_button.setEnabled(
            not is_loading
        )

        self.add_button.setEnabled(
            not is_loading
        )

        if self.selected_post_id:

            self.edit_button.setEnabled(
                not is_loading
            )

            self.delete_button.setEnabled(
                not is_loading
            )

    # =========================
    # THREAD
    # =========================

    def start_thread(
        self,
        action,
        post_id=None,
        data=None
    ):

        self.set_loading(True)

        self.thread = QThread()

        self.worker = ApiWorker(
            action,
            post_id,
            data
        )

        self.worker.moveToThread(
            self.thread
        )

        self.thread.started.connect(
            self.worker.run
        )

        self.worker.result.connect(
            self.handle_result
        )

        self.worker.error.connect(
            self.handle_error
        )

        self.worker.finished.connect(
            self.thread.quit
        )

        self.worker.finished.connect(
            self.worker.deleteLater
        )

        self.thread.finished.connect(
            self.thread.deleteLater
        )

        self.thread.start()

    # =========================
    # LOAD POSTS
    # =========================

    def load_posts(self):

        self.start_thread(
            "GET_ALL"
        )

    # =========================
    # SELECT POST
    # =========================

    def select_post(self, row):

        self.selected_post_id = int(
            self.table.item(row, 0).text()
        )

        self.edit_button.setEnabled(True)

        self.delete_button.setEnabled(True)

        self.start_thread(
            "GET_ONE",
            self.selected_post_id
        )

    # =========================
    # ADD POST
    # =========================

    def add_post(self):

        form = PostForm(self)

        if form.exec():

            data = form.get_data()

            self.start_thread(
                "CREATE",
                data=data
            )

    # =========================
    # EDIT POST
    # =========================

    def edit_post(self):

        if not self.selected_post_data:
            return

        form = PostForm(
            self,
            self.selected_post_data
        )

        if form.exec():

            data = form.get_data()

            self.start_thread(
                "UPDATE",
                self.selected_post_id,
                data
            )

    # =========================
    # DELETE POST
    # =========================

    def delete_post(self):

        if not self.selected_post_id:
            return

        confirm = QMessageBox.question(
            self,
            "Delete Confirmation",
            "Yakin ingin menghapus post ini?",
            QMessageBox.Yes | QMessageBox.No
        )

        if confirm == QMessageBox.Yes:

            self.start_thread(
                "DELETE",
                self.selected_post_id
            )

    # =========================
    # HANDLE RESULT
    # =========================

    def handle_result(
        self,
        action,
        result
    ):

        self.set_loading(False)

        if action == "GET_ALL":

            self.table.setRowCount(0)

            if isinstance(result, list):

                posts = result

            elif isinstance(result, dict):

                posts = result.get(
                    "data",
                    []
                )

            else:

                posts = []

            for post in posts:

                row = self.table.rowCount()

                self.table.insertRow(row)

                self.table.setItem(
                    row,
                    0,
                    QTableWidgetItem(
                        str(post.get("id", ""))
                    )
                )

                self.table.setItem(
                    row,
                    1,
                    QTableWidgetItem(
                        post.get("title", "")
                    )
                )

                self.table.setItem(
                    row,
                    2,
                    QTableWidgetItem(
                        post.get("author", "")
                    )
                )

                self.table.setItem(
                    row,
                    3,
                    QTableWidgetItem(
                        post.get("status", "")
                    )
                )

        elif action == "GET_ONE":

            if isinstance(result, dict):

                post_data = result.get(
                    "data",
                    result
                )

            else:

                post_data = {}

            self.selected_post_data = post_data

            comments = post_data.get(
                "comments",
                []
            )

            comments_text = "\n".join([
                f"- {comment.get('content', 'No Comment')}"
                for comment in comments
            ])

            detail_text = f"""
Title:
{post_data.get("title", "")}

Author:
{post_data.get("author", "")}

Slug:
{post_data.get("slug", "")}

Status:
{post_data.get("status", "")}

Body:
{post_data.get("body", "")}

Comments:
{comments_text if comments_text else "Tidak ada comments"}
"""

            self.detail_panel.setText(
                detail_text
            )

        elif action == "CREATE":

            QMessageBox.information(
                self,
                "Success",
                "Post berhasil dibuat"
            )

            self.load_posts()

        elif action == "UPDATE":

            QMessageBox.information(
                self,
                "Success",
                "Post berhasil diupdate"
            )

            self.load_posts()

        elif action == "DELETE":

            QMessageBox.information(
                self,
                "Success",
                "Post berhasil dihapus"
            )

            self.selected_post_id = None

            self.selected_post_data = None

            self.edit_button.setEnabled(False)

            self.delete_button.setEnabled(False)

            self.detail_panel.clear()

            self.load_posts()

    # =========================
    # HANDLE ERROR
    # =========================

    def handle_error(self, message):

        self.set_loading(False)

        QMessageBox.critical(
            self,
            "Error",
            message
        )