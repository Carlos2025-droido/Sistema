import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QTabWidget,
    QStyle, QFrame, QTableWidget, QHeaderView
)
from PySide6.QtGui import QFont
from PySide6.QtCore import Qt, QSize

app = QApplication(sys.argv)

# ================= JANELA =================
janela = QWidget()
janela.setWindowTitle("Sistema de Gestão")
janela.setFixedSize(850, 550)
janela.setStyleSheet("background-color: #ecf0f1;")

# ================= TABWIDGET =================
tabs = QTabWidget(janela)
tabs.setGeometry(0, 0, 850, 550)
tabs.setTabPosition(QTabWidget.North)
tabs.setIconSize(QSize(18, 18))
tabs.setFont(QFont("Arial", 10, QFont.Bold))

# ================= ESTILO DAS ABAS (100% LARGURA) =================
tabs.setStyleSheet("""
QTabWidget::pane {
    border: none;
    background: white;
}

/* 850px / 5 abas = 170px */
QTabBar::tab {
    width: 170px;
    height: 40px;
    background: #2c3e50;
    color: #ecf0f1;
    font-size: 12px;
    font-weight: bold;
}

QTabBar::tab:selected {
    background: #16a085;
}

QTabBar::tab:hover {
    background: #1abc9c;
}
""")

# ================= ÍCONES =================
style = janela.style()
icon_dashboard = style.standardIcon(QStyle.SP_ComputerIcon)
icon_produtos  = style.standardIcon(QStyle.SP_DirIcon)
icon_insumos   = style.standardIcon(QStyle.SP_FileIcon)
icon_comp      = style.standardIcon(QStyle.SP_BrowserReload)
icon_custos    = style.standardIcon(QStyle.SP_DriveHDIcon)

# ================= FUNÇÃO CRIAR ABA (SEM LABEL) =================
def criar_aba():
    frame = QFrame()
    frame.setStyleSheet("background-color: #ecf0f1;")
    return frame

#ABA DASHBOARD-----------------------------------------------------------------------------------------------------------------
aba_dashboard = criar_aba()
tabs.addTab(aba_dashboard, icon_dashboard, "Dashboard")














#ABAS PRODUTOS---------------------------------------------------------------------------------------------------------------
aba_produtos = criar_aba()
tabs.addTab(aba_produtos, icon_produtos, "Produtos")

tabela_prod = QTableWidget(aba_produtos)
tabela_prod.setGeometry(1, 60, 847, 430)
tabela_prod.setRowCount(8)
tabela_prod.setColumnCount(5)
tabela_prod.setHorizontalHeaderLabels(
    ["Descrição", "Preço Custo", "Quantidade", "Unidade", "Preço Unitário"]
)

tabela_prod.verticalHeader().setVisible(False)
tabela_prod.setEditTriggers(QTableWidget.NoEditTriggers)
tabela_prod.setSelectionBehavior(QTableWidget.SelectRows)

tabela_prod.setColumnWidth(0, 330)
tabela_prod.setColumnWidth(1, 130)
tabela_prod.setColumnWidth(2, 100)
tabela_prod.setColumnWidth(3, 100)
tabela_prod.horizontalHeader().setSectionResizeMode(4, QHeaderView.Stretch)

tabela_prod.horizontalHeader().setFont(QFont("Arial", 10, QFont.Bold))
tabela_prod.horizontalHeader().setDefaultAlignment(Qt.AlignCenter)

tabela_prod.setStyleSheet("""
QHeaderView::section {
    background-color: #34495e;
    color: white;
    padding: 6px;
    border: none;
}
QTableWidget {
    border: none;
    gridline-color: #ddd;
}
QTableWidget::item:selected {
    background-color: #d6eaf8;
    color: black;
}
""")




# ABA INSUMOS..................................................................................................................................................
aba_insumos = criar_aba()
tabs.addTab(aba_insumos, icon_insumos, "Insumos")

tabela_ins = QTableWidget(aba_insumos)
tabela_ins.setGeometry(1, 60, 847, 430)
tabela_ins.setRowCount(8)
tabela_ins.setColumnCount(4)
tabela_ins.setHorizontalHeaderLabels(
    ["Insumo", "Quantidade", "Preço Unitário", "Custo Aplicado"]
)

tabela_ins.verticalHeader().setVisible(False)
tabela_ins.setEditTriggers(QTableWidget.NoEditTriggers)
tabela_ins.setSelectionBehavior(QTableWidget.SelectRows)

tabela_ins.setColumnWidth(0, 330)
tabela_ins.setColumnWidth(1, 177)
tabela_ins.setColumnWidth(2, 170)
tabela_ins.setColumnWidth(3, 170)

tabela_ins.horizontalHeader().setFont(QFont("Arial", 10, QFont.Bold))
tabela_ins.horizontalHeader().setDefaultAlignment(Qt.AlignCenter)

tabela_ins.setStyleSheet("""
QHeaderView::section {
    background-color: #34495e;
    color: black;
    padding: 6px;
    border: none;
}
QTableWidget {
    border: none;
    gridline-color: #ddd;
}
QTableWidget::item:selected {
    background-color: #d6eaf8;
    color: black;
}
""")


linha_abaixo = QFrame(aba_insumos)
linha_abaixo .setGeometry(2, 350, 847, 2)
linha_abaixo .setFrameShape(QFrame.StyledPanel)
linha_abaixo .setFrameShadow(QFrame.Raised)
linha_abaixo .setStyleSheet("""
    QFrame {
        background-color:  #11195e;
         solid #3498db;
        border-radius: 8px;
    }
""")

# ABA COMPOSIÇÃO-------------------------------------------------------------------------------------------------------------------------------------------------------
aba_composicao = criar_aba()
tabs.addTab(aba_composicao, icon_comp, "Composição")



# ABA CUSTOS---------------------------------------------------------------------------------------------------------------------------------------------
aba_custos = criar_aba()
tabs.addTab(aba_custos, icon_custos, "Custos")




janela.show()
app.exec()
