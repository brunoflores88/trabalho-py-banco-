import sys
from PyQt5 import uic, QtWidgets
import pymysql.connections

# Conexão com banco de dados de nome diferente, usando variáveis diferentes
conexao_db = pymysql.connections.Connection(
    host="localhost",
    user="root",
    password="",
    database="autocenter_db"
)

# ==========================================
# GESTÃO DE CLIENTES
# ==========================================
def inserir_cliente():
    nome_input = tela.inp_nome.text()
    cpf_input = tela.inp_cpf.text()
    tel_input = tela.inp_tel.text()

    meu_cursor = conexao_db.cursor()
    comando = "INSERT INTO tb_cliente (nome_completo, documento_cpf, contato_tel) VALUES (%s, %s, %s)"
    meu_cursor.execute(comando, (nome_input, cpf_input, tel_input))
    conexao_db.commit()

    # Limpando as caixas de texto
    tela.inp_nome.clear()
    tela.inp_cpf.clear()
    tela.inp_tel.clear()
    
    carregar_clientes()

def carregar_clientes():
    meu_cursor = conexao_db.cursor()
    meu_cursor.execute("SELECT * FROM tb_cliente")
    registros = meu_cursor.fetchall()

    tela.grid_clientes.setRowCount(len(registros))
    tela.grid_clientes.setColumnCount(4)
    tela.grid_clientes.setHorizontalHeaderLabels(['ID Cliente', 'Nome Completo', 'Documento CPF', 'Contato'])

    for indice_linha, linha in enumerate(registros):
        for indice_coluna, valor in enumerate(linha):
            tela.grid_clientes.setItem(indice_linha, indice_coluna, QtWidgets.QTableWidgetItem(str(valor)))

def deletar_cliente():
    linha_ativa = tela.grid_clientes.currentRow()
    if linha_ativa >= 0:
        id_alvo = tela.grid_clientes.item(linha_ativa, 0).text()
        meu_cursor = conexao_db.cursor()
        meu_cursor.execute("DELETE FROM tb_cliente WHERE id_cliente = %s", (id_alvo,))
        conexao_db.commit()
        carregar_clientes()

# ==========================================
# GESTÃO DE VEÍCULOS
# ==========================================
def inserir_veiculo():
    marca_in = tela.inp_marca.text()
    modelo_in = tela.inp_modelo.text()
    placa_in = tela.inp_placa.text()
    dono_in = tela.inp_dono_id.text()

    meu_cursor = conexao_db.cursor()
    comando = "INSERT INTO tb_veiculo (fabrica_marca, nome_modelo, registro_placa, ref_cliente_id) VALUES (%s, %s, %s, %s)"
    meu_cursor.execute(comando, (marca_in, modelo_in, placa_in, dono_in))
    conexao_db.commit()

    tela.inp_marca.clear()
    tela.inp_modelo.clear()
    tela.inp_placa.clear()
    tela.inp_dono_id.clear()
    carregar_veiculos()

def carregar_veiculos():
    meu_cursor = conexao_db.cursor()
    meu_cursor.execute("SELECT * FROM tb_veiculo")
    registros = meu_cursor.fetchall()

    tela.grid_veiculos.setRowCount(len(registros))
    tela.grid_veiculos.setColumnCount(5)
    tela.grid_veiculos.setHorizontalHeaderLabels(['ID Carro', 'Fabricante', 'Modelo', 'Placa', 'ID Dono'])

    for i, linha in enumerate(registros):
        for j, valor in enumerate(linha):
            tela.grid_veiculos.setItem(i, j, QtWidgets.QTableWidgetItem(str(valor)))

def deletar_veiculo():
    linha_ativa = tela.grid_veiculos.currentRow()
    if linha_ativa >= 0:
        id_alvo = tela.grid_veiculos.item(linha_ativa, 0).text()
        meu_cursor = conexao_db.cursor()
        meu_cursor.execute("DELETE FROM tb_veiculo WHERE id_veiculo = %s", (id_alvo,))
        conexao_db.commit()
        carregar_veiculos()

# ==========================================
# GESTÃO DE SERVIÇOS
# ==========================================
def inserir_servico():
    titulo = tela.inp_serv_titulo.text()
    detalhes = tela.inp_serv_detalhe.text()
    preco = tela.inp_serv_preco.text()

    meu_cursor = conexao_db.cursor()
    comando = "INSERT INTO tb_servico (titulo_servico, detalhes, preco) VALUES (%s, %s, %s)"
    meu_cursor.execute(comando, (titulo, detalhes, preco))
    conexao_db.commit()

    tela.inp_serv_titulo.clear()
    tela.inp_serv_detalhe.clear()
    tela.inp_serv_preco.clear()
    carregar_servicos()

def carregar_servicos():
    meu_cursor = conexao_db.cursor()
    meu_cursor.execute("SELECT * FROM tb_servico")
    registros = meu_cursor.fetchall()

    tela.grid_servicos.setRowCount(len(registros))
    tela.grid_servicos.setColumnCount(4)
    tela.grid_servicos.setHorizontalHeaderLabels(['ID Serv', 'Título', 'Detalhes', 'Preço R$'])

    for i, linha in enumerate(registros):
        for j, valor in enumerate(linha):
            tela.grid_servicos.setItem(i, j, QtWidgets.QTableWidgetItem(str(valor)))

def deletar_servico():
    linha_ativa = tela.grid_servicos.currentRow()
    if linha_ativa >= 0:
        id_alvo = tela.grid_servicos.item(linha_ativa, 0).text()
        meu_cursor = conexao_db.cursor()
        meu_cursor.execute("DELETE FROM tb_servico WHERE id_servico = %s", (id_alvo,))
        conexao_db.commit()
        carregar_servicos()

# ==========================================
# GESTÃO DE O.S.
# ==========================================
def inserir_os():
    data_reg = tela.inp_os_data.text()
    situacao = tela.inp_os_situacao.text()
    id_cli = tela.inp_os_cli.text()
    id_vei = tela.inp_os_vei.text()
    custo = tela.inp_os_custo.text()

    meu_cursor = conexao_db.cursor()
    comando = "INSERT INTO tb_os (data_registro, situacao, custo_total, ref_cliente_id, ref_veiculo_id) VALUES (%s, %s, %s, %s, %s)"
    meu_cursor.execute(comando, (data_reg, situacao, custo, id_cli, id_vei))
    conexao_db.commit()

    tela.inp_os_data.clear()
    tela.inp_os_situacao.clear()
    tela.inp_os_cli.clear()
    tela.inp_os_vei.clear()
    tela.inp_os_custo.clear()
    carregar_os()

def carregar_os():
    meu_cursor = conexao_db.cursor()
    meu_cursor.execute("SELECT * FROM tb_os")
    registros = meu_cursor.fetchall()

    tela.grid_os.setRowCount(len(registros))
    tela.grid_os.setColumnCount(6)
    tela.grid_os.setHorizontalHeaderLabels(['ID OS', 'Data Reg.', 'Situação', 'Custo Final', 'ID Cli', 'ID Veic'])

    for i, linha in enumerate(registros):
        for j, valor in enumerate(linha):
            tela.grid_os.setItem(i, j, QtWidgets.QTableWidgetItem(str(valor)))

def deletar_os():
    linha_ativa = tela.grid_os.currentRow()
    if linha_ativa >= 0:
        id_alvo = tela.grid_os.item(linha_ativa, 0).text()
        meu_cursor = conexao_db.cursor()
        meu_cursor.execute("DELETE FROM tb_os WHERE id_os = %s", (id_alvo,))
        conexao_db.commit()
        carregar_os()

# ==========================================
# INICIALIZAÇÃO DO APP
# ==========================================
app = QtWidgets.QApplication(sys.argv)
tela = uic.loadUi("app_autocenter.ui")

# Links - Clientes
tela.btn_add_cli.clicked.connect(inserir_cliente)
tela.btn_ver_cli.clicked.connect(carregar_clientes)
tela.btn_del_cli.clicked.connect(deletar_cliente)

# Links - Veículos
tela.btn_add_vei.clicked.connect(inserir_veiculo)
tela.btn_ver_vei.clicked.connect(carregar_veiculos)
tela.btn_del_vei.clicked.connect(deletar_veiculo)

# Links - Serviços
tela.btn_add_serv.clicked.connect(inserir_servico)
tela.btn_ver_serv.clicked.connect(carregar_servicos)
tela.btn_del_serv.clicked.connect(deletar_servico)

# Links - OS
tela.btn_add_os.clicked.connect(inserir_os)
tela.btn_ver_os.clicked.connect(carregar_os)
tela.btn_del_os.clicked.connect(deletar_os)

tela.show()
sys.exit(app.exec_())
