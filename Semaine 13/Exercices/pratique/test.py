import json
from PySide6.QtGui import QIcon, QAction, QKeySequence
from PySide6.QtWidgets import QApplication, QMainWindow, QMenuBar, QVBoxLayout, QWidget, QMenu, QFileDialog, QLabel, \
    QLineEdit, QToolBar, QPushButton, QStatusBar


class Fenetre(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Pratique Exam")
        self.setWindowIcon(QIcon("open-book.png"))
        self.widget_principal = QWidget()
        self.disposition = QVBoxLayout()

        self.barre_outils = QToolBar()
        self.addToolBar(self.barre_outils)
        self.bouton = QPushButton()
        self.bouton.setText("Fichier")
        self.bouton.clicked.connect(self.ouvrir)
        self.barre_outils.addWidget(self.bouton)

        self.action_outils = QAction(parent=self)
        self.action_outils.setText("Action")
        self.action_outils.triggered.connect(self.action_outils_triggered)
        self.barre_outils.addAction(self.action_outils)

        self.barre_status = QStatusBar()
        self.setStatusBar(self.barre_status)

        self.barre_menu = QMenuBar()
        self.setMenuBar(self.barre_menu)

        self.menu1 = QMenu()
        self.menu1.setTitle("Surprise")
        self.barre_menu.addMenu(self.menu1)

        self.menu2 = QMenu()
        self.menu2.setTitle("Fichier")
        self.menu1.addMenu(self.menu2)

        self.action = QAction(parent=self)
        self.action.setText("Choisir fichier")
        self.action.setIcon(QIcon("open-book.png"))
        self.action.setShortcut(QKeySequence("Ctrl+Q"))
        self.action.triggered.connect(self.ouvrir)
        self.menu2.addAction(self.action)

        self.titre = QLabel()
        self.titre.setText("Titre")
        self.disposition.addWidget(self.titre)

        self.texte = QLineEdit()
        self.disposition.addWidget(self.texte)

        self.texte.textChanged.connect(self.titre.setText)

        self.widget_principal.setLayout(self.disposition)
        self.setCentralWidget(self.widget_principal)

    def ouvrir(self):
        files_types = "Fichier CSV (*.csv);;Fichier JSON (*.json)"
        chemin, filtre = QFileDialog.getSaveFileName(filter=files_types)

        if filtre == "Fichier JSON (*.json)":
            with open(chemin, mode="r", encoding="utf8") as fichier:
                donnees = json.load(fichier)
                liste = []
                for tache in donnees["taches"]:
                    todo = (tache["id"], tache["description"], tache["completee"])
                    liste.append(todo)
                self.texte.setText(f"{liste}")
                return liste
        elif filtre == "Fichier CSV (*.csv)":
            self.texte.setText("C'est un fichier csv")
            return None
        elif not chemin:
            self.texte.setText("Pas de fichier1")
            return None
        else:
            self.texte.setText("Pas de fichier1")
            return None

    def action_outils_triggered(self):
        self.setStatusTip("Tu touches la barre d'outils")


if __name__ == "__main__":
    app = QApplication()
    with open("styles.qss") as fichier:
        config_qss = fichier.read()
        app.setStyleSheet(config_qss)
    fp = Fenetre()
    fp.show()
    app.exec()
