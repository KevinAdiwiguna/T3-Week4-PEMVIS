



import sys
import re
from PySide6.QtWidgets import (QApplication, QWidget, QVBoxLayout, QHBoxLayout,
                               QLabel, QLineEdit, QDateEdit, QRadioButton,
                               QButtonGroup, QPushButton, QStackedWidget,
                               QTextEdit, QFrame, QFormLayout, QScrollArea)
from PySide6.QtCore import Signal, Qt, QDate
from PySide6.QtGui import QFont, QCursor

class RegistrationApp(QWidget):

    step_changed_signal = Signal(int)

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Form Registrasi - Notion Style")


        self.showMaximized()


        self.setStyleSheet("""
            QWidget {
                font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif;
                color: #37352f;
                font-size: 14px;
            }
            QLineEdit, QDateEdit, QTextEdit {
                border: 1px solid rgba(55, 53, 47, 0.16);
                border-radius: 4px;
                padding: 8px 12px;
                background-color: #ffffff;
            }
            QLineEdit:focus, QDateEdit:focus, QTextEdit:focus {
                border: 1px solid #2383e2; /* Biru Notion saat fokus */
            }
        """)

        self.current_step = 0
        self.init_ui()
        self.setup_connections()


        self.validate_step_1()

    def init_ui(self):

        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        self.showFullScreen()



        self.sidebar = QFrame()
        self.sidebar.setFixedWidth(280)
        self.sidebar.setStyleSheet("background-color: #f7f6f3; border-right: 1px solid #e9e9e8;")
        sidebar_layout = QVBoxLayout(self.sidebar)
        sidebar_layout.setContentsMargins(30, 50, 30, 30)
        sidebar_layout.setSpacing(20)

        title = QLabel("<b>Form Registrasi</b>")
        title.setStyleSheet("font-size: 18px; margin-bottom: 20px;")
        sidebar_layout.addWidget(title)


        self.step_labels_ui = []
        step_names = ["1. Data Pribadi", "2. Informasi Kontak", "3. Informasi Akun", "4. Review Data"]

        for name in step_names:
            lbl = QLabel(name)
            lbl.setStyleSheet("color: #9a9a97; font-weight: 500; padding: 5px 0px;")
            self.step_labels_ui.append(lbl)
            sidebar_layout.addWidget(lbl)

        sidebar_layout.addStretch()
        main_layout.addWidget(self.sidebar)

        self.content_area = QWidget()
        self.content_area.setStyleSheet("background-color: #ffffff;")
        content_layout = QVBoxLayout(self.content_area)

        content_layout.setContentsMargins(100, 50, 100, 50)


        self.stacked_widget = QStackedWidget()

        self.create_page_1()
        self.create_page_2()
        self.create_page_3()
        self.create_page_4_review()

        content_layout.addWidget(self.stacked_widget)


        line = QFrame()
        line.setFrameShape(QFrame.HLine)
        line.setStyleSheet("background-color: #e9e9e8; max-height: 1px;")
        content_layout.addWidget(line)


        nav_layout = QHBoxLayout()
        nav_layout.setContentsMargins(0, 20, 0, 0)

        self.btn_back = QPushButton("Kembali")
        self.btn_back.setFixedSize(100, 35)
        self.btn_back.setCursor(QCursor(Qt.PointingHandCursor))
        self.btn_back.setStyleSheet("""
            QPushButton {
                background-color: transparent; border: 1px solid #e9e9e8; border-radius: 4px; color: #37352f;
            }
            QPushButton:hover { background-color: #f7f6f3; }
        """)
        self.btn_back.hide()

        self.btn_next = QPushButton("Lanjut")
        self.btn_next.setFixedSize(120, 35)
        self.btn_next.setCursor(QCursor(Qt.PointingHandCursor))

        self.btn_next.setStyleSheet("""
            QPushButton {
                background-color: #2383e2; color: white; border-radius: 4px; font-weight: bold;
            }
            QPushButton:disabled {
                background-color: rgba(35, 131, 226, 0.4); color: rgba(255,255,255,0.7);
            }
        """)

        nav_layout.addWidget(self.btn_back)
        nav_layout.addStretch()
        nav_layout.addWidget(self.btn_next)

        content_layout.addLayout(nav_layout)
        main_layout.addWidget(self.content_area)


        self.update_sidebar_ui(0)

    def create_page_1(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setAlignment(Qt.AlignTop)

        layout.addWidget(QLabel("<h1 style='margin-bottom: 20px;'>Data Pribadi</h1>"))


        layout.addWidget(QLabel("Nama Lengkap"))
        self.input_nama = QLineEdit()
        self.input_nama.setPlaceholderText("Masukkan minimal 3 karakter...")
        layout.addWidget(self.input_nama)
        self.error_nama = QLabel("Nama harus minimal 3 karakter")
        self.error_nama.setStyleSheet("color: #eb5757; font-size: 12px;")
        self.error_nama.hide()
        layout.addWidget(self.error_nama)


        layout.addSpacing(15)
        layout.addWidget(QLabel("Tanggal Lahir"))
        self.input_tgl = QDateEdit()
        self.input_tgl.setCalendarPopup(True)
        self.input_tgl.setDate(QDate.currentDate())
        layout.addWidget(self.input_tgl)


        layout.addSpacing(15)
        layout.addWidget(QLabel("Jenis Kelamin"))
        radio_layout = QHBoxLayout()
        self.radio_pria = QRadioButton("Pria")
        self.radio_wanita = QRadioButton("Wanita")
        self.radio_group = QButtonGroup(self)
        self.radio_group.addButton(self.radio_pria)
        self.radio_group.addButton(self.radio_wanita)
        radio_layout.addWidget(self.radio_pria)
        radio_layout.addWidget(self.radio_wanita)
        radio_layout.addStretch()
        layout.addLayout(radio_layout)

        self.stacked_widget.addWidget(page)

    def create_page_2(self):
        page = QWidget()
        main_layout = QVBoxLayout(page)


        container = QWidget()
        container.setMaximumWidth(500)
        container_layout = QVBoxLayout(container)
        container_layout.setSpacing(12)


        title = QLabel("Informasi Kontak")
        title.setStyleSheet("font-size: 22px; font-weight: bold;")
        container_layout.addWidget(title)


        container_layout.addWidget(QLabel("Email"))
        self.input_email = QLineEdit()
        self.input_email.setPlaceholderText("contoh@email.com")
        container_layout.addWidget(self.input_email)

        self.error_email = QLabel("Format email tidak valid")
        self.error_email.setStyleSheet("color: #eb5757; font-size: 12px;")
        self.error_email.hide()
        container_layout.addWidget(self.error_email)


        container_layout.addWidget(QLabel("Nomor Telepon"))
        self.input_telepon = QLineEdit()
        self.input_telepon.setPlaceholderText("Minimal 10 digit angka...")
        container_layout.addWidget(self.input_telepon)

        self.error_telepon = QLabel("Hanya angka dan minimal 10 digit")
        self.error_telepon.setStyleSheet("color: #eb5757; font-size: 12px;")
        self.error_telepon.hide()
        container_layout.addWidget(self.error_telepon)


        container_layout.addWidget(QLabel("Alamat Lengkap"))
        self.input_alamat = QTextEdit()
        self.input_alamat.setFixedHeight(100)
        container_layout.addWidget(self.input_alamat)

        self.error_alamat = QLabel("Alamat wajib diisi (minimal 5 karakter)")
        self.error_alamat.setStyleSheet("color: #eb5757; font-size: 12px;")
        self.error_alamat.hide()
        container_layout.addWidget(self.error_alamat)


        main_layout.addStretch()
        main_layout.addWidget(container, alignment=Qt.AlignHCenter)
        main_layout.addStretch()

        self.stacked_widget.addWidget(page)

    def create_page_3(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setAlignment(Qt.AlignTop)

        layout.addWidget(QLabel("<h1 style='margin-bottom: 20px;'>Informasi Akun</h1>"))


        layout.addWidget(QLabel("Username"))
        self.input_username = QLineEdit()
        self.input_username.setPlaceholderText("Minimal 4 karakter...")
        layout.addWidget(self.input_username)
        self.error_username = QLabel("Username minimal 4 karakter")
        self.error_username.setStyleSheet("color: #eb5757; font-size: 12px;")
        self.error_username.hide()
        layout.addWidget(self.error_username)


        layout.addSpacing(15)
        layout.addWidget(QLabel("Password"))
        self.input_password = QLineEdit()
        self.input_password.setEchoMode(QLineEdit.Password)
        self.input_password.setPlaceholderText("Minimal 6 karakter...")
        layout.addWidget(self.input_password)
        self.error_password = QLabel("Password minimal 6 karakter")
        self.error_password.setStyleSheet("color: #eb5757; font-size: 12px;")
        self.error_password.hide()
        layout.addWidget(self.error_password)


        layout.addSpacing(15)
        layout.addWidget(QLabel("Konfirmasi Password"))
        self.input_confirm = QLineEdit()
        self.input_confirm.setEchoMode(QLineEdit.Password)
        layout.addWidget(self.input_confirm)
        self.error_confirm = QLabel("Password tidak sama")
        self.error_confirm.setStyleSheet("color: #eb5757; font-size: 12px;")
        self.error_confirm.hide()
        layout.addWidget(self.error_confirm)

        self.stacked_widget.addWidget(page)

    def create_page_4_review(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setAlignment(Qt.AlignTop)

        layout.addWidget(QLabel("<h1 style='margin-bottom: 20px;'>Review Data Anda</h1>"))


        self.review_container = QFrame()
        self.review_container.setStyleSheet("""
            QFrame { background-color: #f7f6f3; border-radius: 6px; padding: 20px; }
            QLabel { font-size: 14px; }
        """)
        self.form_layout = QFormLayout(self.review_container)
        self.form_layout.setHorizontalSpacing(30)
        self.form_layout.setVerticalSpacing(15)


        self.lbl_rev_nama = QLabel("-")
        self.lbl_rev_tgl = QLabel("-")
        self.lbl_rev_gender = QLabel("-")
        self.lbl_rev_email = QLabel("-")
        self.lbl_rev_telp = QLabel("-")
        self.lbl_rev_alamat = QLabel("-")
        self.lbl_rev_user = QLabel("-")


        self.form_layout.addRow("<b>Nama Lengkap:</b>", self.lbl_rev_nama)
        self.form_layout.addRow("<b>Tanggal Lahir:</b>", self.lbl_rev_tgl)
        self.form_layout.addRow("<b>Jenis Kelamin:</b>", self.lbl_rev_gender)
        self.form_layout.addRow(QLabel(" "), QLabel(" "))
        self.form_layout.addRow("<b>Email:</b>", self.lbl_rev_email)
        self.form_layout.addRow("<b>Telepon:</b>", self.lbl_rev_telp)
        self.form_layout.addRow("<b>Alamat:</b>", self.lbl_rev_alamat)
        self.form_layout.addRow(QLabel(" "), QLabel(" "))
        self.form_layout.addRow("<b>Username:</b>", self.lbl_rev_user)
        self.form_layout.addRow("<b>Password:</b>", QLabel("******** (Disembunyikan)"))

        layout.addWidget(self.review_container)
        self.stacked_widget.addWidget(page)





    def setup_connections(self):

        self.btn_next.clicked.connect(self.next_step)
        self.btn_back.clicked.connect(self.prev_step)


        self.step_changed_signal.connect(self.update_sidebar_ui)


        self.input_nama.textChanged.connect(self.validate_step_1)
        self.radio_group.buttonClicked.connect(self.validate_step_1)

        self.input_email.textChanged.connect(self.validate_step_2)
        self.input_telepon.textChanged.connect(self.validate_step_2)
        self.input_alamat.textChanged.connect(self.validate_step_2)

        self.input_username.textChanged.connect(self.validate_step_3)
        self.input_password.textChanged.connect(self.validate_step_3)
        self.input_confirm.textChanged.connect(self.validate_step_3)


    def validate_step_1(self):
        if self.current_step != 0: return

        nama = self.input_nama.text()
        nama_valid = len(nama) >= 3
        gender_valid = self.radio_group.checkedButton() is not None


        if len(nama) == 0:
            self.input_nama.setStyleSheet("border: 1px solid rgba(55, 53, 47, 0.16);")
            self.error_nama.hide()
        elif nama_valid:
            self.input_nama.setStyleSheet("border: 1px solid #0f7b6c; background-color: #f4fbf9;")
            self.error_nama.hide()
        else:
            self.input_nama.setStyleSheet("border: 1px solid #eb5757; background-color: #fdf3f4;")
            self.error_nama.show()


        self.btn_next.setEnabled(nama_valid and gender_valid)


    def validate_step_2(self):
        if self.current_step != 1: return

        email = self.input_email.text()
        email_pattern = r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$'
        email_valid = re.match(email_pattern, email) is not None

        telepon = self.input_telepon.text()
        telp_valid = telepon.isdigit() and len(telepon) >= 10

        alamat = self.input_alamat.toPlainText()
        alamat_valid = len(alamat) >= 5


        if not email: self.input_email.setStyleSheet(""); self.error_email.hide()
        elif email_valid: self.input_email.setStyleSheet("border: 1px solid #0f7b6c;"); self.error_email.hide()
        else: self.input_email.setStyleSheet("border: 1px solid #eb5757;"); self.error_email.show()


        if not telepon: self.input_telepon.setStyleSheet(""); self.error_telepon.hide()
        elif telp_valid: self.input_telepon.setStyleSheet("border: 1px solid #0f7b6c;"); self.error_telepon.hide()
        else: self.input_telepon.setStyleSheet("border: 1px solid #eb5757;"); self.error_telepon.show()


        self.btn_next.setEnabled(email_valid and telp_valid and alamat_valid)


    def validate_step_3(self):
        if self.current_step != 2: return

        user = self.input_username.text()
        user_valid = len(user) >= 4

        pwd = self.input_password.text()
        pwd_valid = len(pwd) >= 6

        conf = self.input_confirm.text()
        conf_valid = (pwd == conf) and len(conf) > 0


        if not user: self.input_username.setStyleSheet(""); self.error_username.hide()
        elif user_valid: self.input_username.setStyleSheet("border: 1px solid #0f7b6c;"); self.error_username.hide()
        else: self.input_username.setStyleSheet("border: 1px solid #eb5757;"); self.error_username.show()


        if not pwd: self.input_password.setStyleSheet(""); self.error_password.hide()
        elif pwd_valid: self.input_password.setStyleSheet("border: 1px solid #0f7b6c;"); self.error_password.hide()
        else: self.input_password.setStyleSheet("border: 1px solid #eb5757;"); self.error_password.show()


        if not conf: self.input_confirm.setStyleSheet(""); self.error_confirm.hide()
        elif conf_valid: self.input_confirm.setStyleSheet("border: 1px solid #0f7b6c;"); self.error_confirm.hide()
        else: self.input_confirm.setStyleSheet("border: 1px solid #eb5757;"); self.error_confirm.show()

        self.btn_next.setEnabled(user_valid and pwd_valid and conf_valid)





    def next_step(self):
        if self.current_step < 3:
            self.current_step += 1
            self.stacked_widget.setCurrentIndex(self.current_step)


            if self.current_step == 3:
                self.isi_halaman_review()
                self.btn_next.setText("Submit")
                self.btn_next.setStyleSheet("background-color: #0f7b6c; color: white; border-radius: 4px; font-weight: bold;")
                self.btn_next.setEnabled(True)


            self.step_changed_signal.emit(self.current_step)


            self.panggil_validasi_saat_ini()

    def prev_step(self):
        if self.current_step > 0:
            self.current_step -= 1
            self.stacked_widget.setCurrentIndex(self.current_step)

            self.btn_next.setText("Lanjut")
            self.btn_next.setStyleSheet("background-color: #2383e2; color: white; border-radius: 4px; font-weight: bold;")


            self.step_changed_signal.emit(self.current_step)
            self.panggil_validasi_saat_ini()

    def panggil_validasi_saat_ini(self):
        if self.current_step == 0: self.validate_step_1()
        elif self.current_step == 1: self.validate_step_2()
        elif self.current_step == 2: self.validate_step_3()

    def update_sidebar_ui(self, step):
        """Menerima Custom Signal dan mengubah warna teks di Sidebar Kiri"""
        self.btn_back.setVisible(step > 0)

        for i, lbl in enumerate(self.step_labels_ui):
            if i < step:

                lbl.setStyleSheet("color: #37352f; font-weight: normal; text-decoration: none;")
            elif i == step:

                lbl.setStyleSheet("color: #37352f; font-weight: bold; background-color: #e9e9e8; border-radius: 4px; padding: 5px;")
            else:

                lbl.setStyleSheet("color: #9a9a97; font-weight: 500; padding: 5px;")

    def isi_halaman_review(self):
        """Mengambil teks dari inputan dan memasukkannya ke Label (Tanpa HTML)"""
        self.lbl_rev_nama.setText(self.input_nama.text())
        self.lbl_rev_tgl.setText(self.input_tgl.date().toString("dd MMMM yyyy"))

        gender = "Belum Dipilih"
        if self.radio_pria.isChecked(): gender = "Pria"
        elif self.radio_wanita.isChecked(): gender = "Wanita"
        self.lbl_rev_gender.setText(gender)

        self.lbl_rev_email.setText(self.input_email.text())
        self.lbl_rev_telp.setText(self.input_telepon.text())
        self.lbl_rev_alamat.setText(self.input_alamat.toPlainText())
        self.lbl_rev_user.setText(self.input_username.text())


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = RegistrationApp()
    sys.exit(app.exec())
