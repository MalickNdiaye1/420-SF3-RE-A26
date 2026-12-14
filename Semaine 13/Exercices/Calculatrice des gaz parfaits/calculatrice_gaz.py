from PySide6.QtWidgets import QMainWindow, QGridLayout, QRadioButton, QButtonGroup, QLineEdit, QLabel, QComboBox, \
    QApplication, QWidget


class CalculatriceGaz(QMainWindow):
    def __init__(self, /):
        super().__init__()
        self.widget = QWidget()
        self.disposition = QGridLayout()

        self.bouton_pression = QRadioButton()
        self.bouton_volume = QRadioButton()
        self.bouton_temperature = QRadioButton()
        self.bouton_moles = QRadioButton()

        self.groupe_boutton = QButtonGroup()
        self.groupe_boutton.addButton(self.bouton_pression,0)
        self.groupe_boutton.addButton(self.bouton_volume, 1)
        self.groupe_boutton.addButton(self.bouton_temperature, 2)
        self.groupe_boutton.addButton(self.bouton_moles, 3)

        self.valeur_pression = QLineEdit()
        self.valeur_volume = QLineEdit()
        self.valeur_temperature = QLineEdit()
        self.valeur_moles = QLineEdit()

        self.libelle_pression = QLabel("kPa")
        self.libelle_volume = QLabel("L")
        self.libelle_temperature = QComboBox()
        self.libelle_temperature.addItems(["K", "°C", "°F"])
        self.libelle_moles = QLabel("mol")

        self.disposition.addWidget(self.bouton_pression, 0, 0)
        self.disposition.addWidget(self.valeur_pression, 0, 1)
        self.disposition.addWidget(self.libelle_pression, 0, 2)

        self.disposition.addWidget(self.bouton_volume, 1, 0)
        self.disposition.addWidget(self.valeur_volume, 1, 1)
        self.disposition.addWidget(self.libelle_volume, 1, 2)

        self.disposition.addWidget(self.bouton_temperature, 2, 0)
        self.disposition.addWidget(self.valeur_temperature, 2, 1)
        self.disposition.addWidget(self.libelle_temperature, 2, 2)

        self.disposition.addWidget(self.bouton_moles, 3, 0)
        self.disposition.addWidget(self.valeur_moles, 3, 1)
        self.disposition.addWidget(self.libelle_moles, 3, 2)

        self.widget.setLayout(self.disposition)
        self.setCentralWidget(self.widget)


if __name__ == "__main__":
    app = QApplication()
    cal = CalculatriceGaz()
    cal.show()
    app.exec()
