import sys
from PySide6.QtWidgets import QApplication, QWidget, QTabWidget, QLabel, QStyle, QHeaderView, QFrame, QTableWidget
from PySide6.QtGui import QFont
from PySide6.QtCore import Qt, QSize

app = QApplication(sys.argv)

# ---------------- JANELA ----------------
janela = QWidget()
janela.setWindowTitle("Sistema Para Conversões")
janela.setFixedSize(850, 550)
janela.setStyleSheet("background-color: #ecf0f1;")

# ---------------- TABWIDGET ----------------
tabs = QTabWidget(janela)
tabs.setGeometry(0, 0, 850, 550)
tabs.setTabPosition(QTabWidget.North)
tabs.setFont(QFont("Arial", 12, QFont.Bold))
tabs.setIconSize(QSize(36, 36))

# ---------------- ESTILO DAS ABAS ----------------
tabs.setStyleSheet("""
QTabWidget::pane { border: none; background: white; }
QTabBar::tab { height: 40px; width: 170px; background: #2c3e50; color: #ecf0f1; font-size: 15px; font-weight: bold; }
QTabBar::tab:selected { background: #16a085; }
QTabBar::tab:hover { background: #1abc9c; }
""")

# ---------------- ÍCONES ----------------
style = janela.style()
icon_dashboard = style.standardIcon(QStyle.SP_ComputerIcon)
icon_produtos  = style.standardIcon(QStyle.SP_DirIcon)
icon_insumos   = style.standardIcon(QStyle.SP_FileIcon)
icon_comp      = style.standardIcon(QStyle.SP_BrowserReload)
icon_custos    = style.standardIcon(QStyle.SP_DriveHDIcon)

# ---------------- FUNÇÃO PARA CRIAR ABAS COM FRAME INTERNO ----------------
def criar_aba(titulo_texto):
    frame = QFrame()
    frame.setStyleSheet("background-color: #ecf0f1;")
    label = QLabel(titulo_texto.upper(), frame)  # texto em MAIÚSCULAS
    label.setAlignment(Qt.AlignCenter)
    label.setFont(QFont("Arial", 20, QFont.Bold))  # negrito
    label.setGeometry(0, 20, 850, 40)  # título dentro da aba
    return frame

# ---------------- CRIAR ABAS ----------------
aba1 = criar_aba("Dashboard")
tabs.addTab(aba1, icon_dashboard, "DASHBOARD")

aba2 = criar_aba("Produtos")
tabs.addTab(aba2, icon_produtos, "PRODUTOS")

# ---------------- TABELA DE PRODUTOS ----------------
tabela = QTableWidget(aba2)
tabela.setGeometry(10, 140, 830, 350)
tabela.setRowCount(10)
tabela.setColumnCount(5)
tabela.setHorizontalHeaderLabels(
    ["Descrição", "Preço Custo", "Quantidade","Unidade","P. Unitário"]
)
tabela.verticalHeader().setVisible(False)
tabela.setEditTriggers(QTableWidget.NoEditTriggers)
tabela.setSelectionBehavior(QTableWidget.SelectRows)
tabela.setColumnWidth(0, 340)
tabela.setColumnWidth(1, 130)
tabela.setColumnWidth(2, 100)
tabela.setColumnWidth(3, 120)
tabela.horizontalHeader().setSectionResizeMode(3, QHeaderView.Stretch)
tabela.horizontalHeader().setFont(QFont("Arial", 11, QFont.Bold))
tabela.horizontalHeader().setDefaultAlignment(Qt.AlignCenter)
tabela.setStyleSheet("""
QHeaderView::section { background-color: #34495e; color: white; padding: 6px; border: none; }
QTableWidget { gridline-color: #ddd; border: none; }
QTableWidget::item:selected { background-color: #d6eaf8; color: black; }
""")


#...........................................................................................................................................................
aba3 = criar_aba("Insumos")
tabs.addTab(aba3, icon_insumos, "INSUMOS")
#..........................................................................................................................................

aba4 = criar_aba("Composição")
tabs.addTab(aba4, icon_comp, "COMPOSIÇÃO")

#..................................................................................................................................................

aba5 = criar_aba("Custos")
tabs.addTab(aba5, icon_custos, "CUSTOS")

# ---------------- MOSTRAR ----------------
janela.show()
app.exec()
