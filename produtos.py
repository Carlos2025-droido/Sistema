import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QFrame, QPushButton,
    QTableWidget, QHeaderView,QLineEdit
)
from PySide6.QtGui import QGuiApplication, QFont, QCursor
from PySide6.QtCore import Qt

app = QApplication(sys.argv)

# ---------------- JANELA ----------------
janela = QWidget()
janela.setWindowTitle("Ungoo")
janela.setFixedSize(800, 550)
janela.move(340, 20) 
#janela.setStyleSheet("background-color: #e5e5e5;")






# ---------------- Meu frame de cima cabeçalho----------------
header = QFrame(janela)
header.setGeometry(0, 0, 800, 50)
header.setStyleSheet("background-color: #2c3e50;")










#-----------------------------------------Os btn de opcoes-------------------------------------------------


btn_salvar = QPushButton("Adicionar", header)
btn_salvar.setGeometry(600, 10, 90, 30)
btn_salvar.setCursor(QCursor(Qt.PointingHandCursor))
btn_salvar.setStyleSheet("""
QPushButton {background-color: #27ae60;color: white; border-radius: 1px;}QPushButton:hover {background-color: #2ecc71;}""")



btn_sair = QPushButton("Remover", header)
btn_sair.setGeometry(700, 10, 80, 30)
btn_sair.setCursor(QCursor(Qt.PointingHandCursor))
btn_sair.setStyleSheet("""QPushButton {background-color: #c0392b;color: white;border-radius: 1px;}QPushButton:hover {background-color: #e74c3c;}""")














# ---------------- Meu frame de baixo onde esta a tabela ----------------
conteudo = QFrame(janela)
conteudo.setGeometry(10, 60, 780, 480)
conteudo.setStyleSheet("background-color: white; border-radius: 6px;")















# ------------------------- TABELA DOS PRODUTO ---------------------------------
tabela = QTableWidget(conteudo)
tabela.setGeometry(10, 120, 760, 460)
tabela.setRowCount(10)
tabela.setColumnCount(5)
tabela.setHorizontalHeaderLabels(
    ["Descrição", "Preço Custo", "Quantidade","Unidade","P. Unitário"]
)

tabela.verticalHeader().setVisible(False)
tabela.setEditTriggers(QTableWidget.NoEditTriggers)
tabela.setSelectionBehavior(QTableWidget.SelectRows)

# Largura das colunas
tabela.setColumnWidth(0, 340)
tabela.setColumnWidth(1, 130)
tabela.setColumnWidth(2, 100)
tabela.setColumnWidth(3, 120)
tabela.horizontalHeader().setSectionResizeMode(3, QHeaderView.Stretch)

# Cabeçalho
tabela.horizontalHeader().setFont(QFont("Arial", 11, QFont.Bold))
tabela.horizontalHeader().setDefaultAlignment(Qt.AlignCenter)

# Estilo da tabela
tabela.setStyleSheet("""
QHeaderView::section {
    background-color: #34495e;
    color: white;
    padding: 6px;
    border: none;
}
QTableWidget {
    gridline-color: #ddd;
    border: none;
}
QTableWidget::item:selected {
    background-color: #d6eaf8;
    color: black;
}
""")

# ---------------- MOSTRAR ----------------
janela.show()
app.exec()
