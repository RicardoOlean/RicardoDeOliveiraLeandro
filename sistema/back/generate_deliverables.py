from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from docx import Document
from docx.shared import Inches


ROOT = Path(__file__).resolve().parent.parent
BACK = ROOT / 'back'
DOC_PATH = ROOT / 'ANEXO III - documentacao.docx'
DER_PATH = BACK / 'docs' / 'der.png'
SQL_PATH = BACK / 'database' / 'saep_db.sql'


FUNCTIONAL_REQUIREMENTS = [
    ('RF01', 'Permitir autenticação de usuários por meio de login e senha. Cada falha deve exibir o motivo e manter o usuário na tela de autenticação.'),
    ('RF02', 'Exibir o nome do usuário logado na interface principal e disponibilizar as opções de logout, cadastro de produto e gestão de estoque.'),
    ('RF03', 'Listar automaticamente os produtos cadastrados em tabela na tela de cadastro de produtos.'),
    ('RF04', 'Permitir busca de produtos pelo termo informado pelo usuário, atualizando a listagem conforme o filtro.'),
    ('RF05', 'Permitir criação, edição e exclusão de produtos com validação dos campos obrigatórios e dados numéricos.'),
    ('RF06', 'Permitir retorno da tela de cadastro de produto para a interface principal.'),
    ('RF07', 'Listar os produtos em ordem alfabética na gestão de estoque.'),
    ('RF08', 'Permitir selecionar produto, tipo de movimentação, data e quantidade para registrar entrada ou saída.'),
    ('RF09', 'Gerar alerta automático sempre que uma saída deixar o estoque abaixo do mínimo configurado.'),
    ('RF10', 'Registrar histórico completo das movimentações, identificando produto, responsável, data e saldo resultante.'),
]


TEST_CASES = [
    ('TC01', 'Autenticação válida', 'Entrar com usuário e senha corretos.', 'Redirecionamento para a tela principal e armazenamento do token JWT.'),
    ('TC02', 'Autenticação inválida', 'Entrar com senha incorreta.', 'Mensagem de erro e permanência na tela de login.'),
    ('TC03', 'Exibição do usuário logado', 'Acessar a interface principal após login.', 'Nome do usuário é exibido corretamente.'),
    ('TC04', 'Logout', 'Clicar no botão sair.', 'Tokens removidos e retorno para login.'),
    ('TC05', 'Listagem de produtos', 'Abrir cadastro de produto.', 'Tabela carrega automaticamente os registros cadastrados.'),
    ('TC06', 'Busca de produto', 'Pesquisar pelo nome de um produto.', 'Tabela mostra apenas os registros correspondentes.'),
    ('TC07', 'Criação de produto', 'Salvar um novo produto com dados válidos.', 'Produto gravado e exibido na listagem.'),
    ('TC08', 'Edição de produto', 'Alterar um produto existente.', 'Dados atualizados no banco e na tabela.'),
    ('TC09', 'Exclusão de produto', 'Excluir um produto existente.', 'Produto removido da listagem e do banco.'),
    ('TC10', 'Movimentação de estoque', 'Registrar entrada e saída com data informada.', 'Estoque é atualizado e o histórico é gravado.'),
    ('TC11', 'Alerta de estoque mínimo', 'Executar saída que deixe o saldo abaixo do mínimo.', 'Mensagem de alerta é exibida automaticamente.'),
    ('TC12', 'Ordenação alfabética', 'Abrir gestão de estoque.', 'Produtos exibidos em ordem alfabética.'),
]


INFRASTRUCTURE = [
    ('SGBD', 'SQLite 3.50.4'),
    ('Backend', 'Python 3.14.3 + Django 6.0.5 + Django REST Framework 3.17.1'),
    ('Frontend', 'React 19.2.6 + Tailwind CSS 3.4.19'),
    ('Sistema operacional', 'Windows 11'),
]


SQL_SCRIPT = """-- Banco de dados: saep_db
-- SGBD alvo: SQLite 3

PRAGMA foreign_keys = ON;

DROP TABLE IF EXISTS movimentacoes;
DROP TABLE IF EXISTS produtos;
DROP TABLE IF EXISTS usuarios;

CREATE TABLE usuarios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    username TEXT NOT NULL UNIQUE,
    senha TEXT NOT NULL
);

CREATE TABLE produtos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL UNIQUE,
    descricao TEXT,
    categoria TEXT,
    material TEXT,
    tamanho TEXT,
    peso REAL,
    estoque_minimo INTEGER NOT NULL,
    quantidade INTEGER NOT NULL
);

CREATE TABLE movimentacoes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    produto_id INTEGER NOT NULL,
    usuario_id INTEGER NOT NULL,
    tipo TEXT NOT NULL CHECK (tipo IN ('entrada', 'saida')),
    quantidade INTEGER NOT NULL,
    data_movimentacao TEXT NOT NULL,
    observacao TEXT,
    saldo_resultante INTEGER NOT NULL,
    FOREIGN KEY (produto_id) REFERENCES produtos(id),
    FOREIGN KEY (usuario_id) REFERENCES usuarios(id)
);

INSERT INTO usuarios (nome, username, senha) VALUES
-- Credenciais de exemplo removidas por segurança. Substitua por contas reais quando necessário.
('Administrador', 'admin', '<REDACTED>'),
('Ana Almoxarife', 'almoxarife', '<REDACTED>'),
('Carlos Supervisor', 'supervisor', '<REDACTED>');

INSERT INTO produtos (nome, descricao, categoria, material, tamanho, peso, estoque_minimo, quantidade) VALUES
('Alicate Universal 8"', 'Alicate para corte, dobra e fixação.', 'Alicates', 'Aço carbono', '8 polegadas', 0.32, 6, 9),
('Chave de Fenda Isolada 3/16', 'Chave de fenda com revestimento isolante e ponta imantada.', 'Chaves de Fenda', 'Aço cromo vanádio', '3/16', 0.18, 8, 12),
('Martelo de Unha 500g', 'Martelo com cabo de fibra e cabeça de aço.', 'Martelos', 'Aço e fibra', '500g', 0.50, 5, 18);

INSERT INTO movimentacoes (produto_id, usuario_id, tipo, quantidade, data_movimentacao, observacao, saldo_resultante) VALUES
(1, 1, 'entrada', 3, '2026-06-01', 'Reforço de estoque inicial', 12),
(2, 2, 'saida', 2, '2026-06-02', 'Saída para manutenção', 10),
(3, 3, 'entrada', 4, '2026-06-03', 'Reposição de almoxarifado', 22);
"""


def draw_der(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)

    fig, ax = plt.subplots(figsize=(14, 8))
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 8)
    ax.axis('off')
    fig.patch.set_facecolor('#0f172a')
    ax.set_facecolor('#0f172a')

    def box(x, y, w, h, title, lines, color):
        patch = FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.03,rounding_size=0.12', linewidth=1.8, edgecolor=color, facecolor='#111827')
        ax.add_patch(patch)
        ax.text(x + 0.2, y + h - 0.35, title, fontsize=15, fontweight='bold', color='white', va='top')
        for index, line in enumerate(lines):
            ax.text(x + 0.2, y + h - 0.8 - (index * 0.32), line, fontsize=10.2, color='#cbd5e1', va='top')

    def arrow(start, end):
        ax.annotate('', xy=end, xytext=start, arrowprops=dict(arrowstyle='-|>', lw=2, color='#e2e8f0'))

    box(0.6, 4.7, 4.2, 2.4, 'Produto', [
        'PK id',
        'nome',
        'descricao',
        'categoria',
        'material',
        'tamanho',
        'peso',
        'estoque_minimo',
        'quantidade',
    ], '#f59e0b')

    box(5.1, 4.7, 3.7, 2.4, 'Movimentacao_estoque', [
        'PK id',
        'FK produto_id',
        'FK usuario_id',
        'tipo',
        'quantidade',
        'data_movimentacao',
        'observacao',
        'saldo_resultante',
    ], '#38bdf8')

    box(9.2, 4.7, 4.0, 2.4, 'Usuario', [
        'PK id',
        'nome',
        'username',
        'senha',
    ], '#34d399')

    arrow((4.8, 5.8), (5.1, 5.8))
    arrow((8.8, 5.8), (9.2, 5.8))

    ax.text(0.7, 3.2, 'Relacionamentos:', fontsize=14, fontweight='bold', color='white')
    ax.text(0.7, 2.75, 'Produto 1:N Movimentacao_estoque', fontsize=11.5, color='#cbd5e1')
    ax.text(0.7, 2.4, 'Usuario 1:N Movimentacao_estoque', fontsize=11.5, color='#cbd5e1')
    ax.text(0.7, 1.85, 'Cada movimentacao registra o responsavel, a data e o saldo final.', fontsize=11.5, color='#cbd5e1')

    path.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(path, dpi=220, bbox_inches='tight', facecolor=fig.get_facecolor())
    plt.close(fig)


def write_sql(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(SQL_SCRIPT, encoding='utf-8')


def build_document(doc_path: Path, der_path: Path) -> None:
    document = Document()

    document.add_heading('ANEXO III - DOCUMENTAÇÃO', level=0)
    document.add_paragraph('Sistema web de almoxarifado para controle de produtos, entrada e saída de estoque, com alertas automáticos de mínimo e histórico de movimentações.')

    document.add_heading('Entrega 1 - Requisitos Funcionais', level=1)
    table = document.add_table(rows=1, cols=2)
    table.style = 'Table Grid'
    header = table.rows[0].cells
    header[0].text = 'Requisito'
    header[1].text = 'Descrição'
    for code, description in FUNCTIONAL_REQUIREMENTS:
        row = table.add_row().cells
        row[0].text = code
        row[1].text = description

    document.add_heading('Entrega 2 - Diagrama Entidade Relacionamento', level=1)
    document.add_paragraph('O diagrama abaixo representa as entidades principais do sistema e seus relacionamentos.' )
    document.add_picture(str(der_path), width=Inches(6.8))

    document.add_heading('Entrega 3 - Script de Criação e População do Banco de Dados', level=1)
    document.add_paragraph('O script SQL foi disponibilizado no arquivo back/database/saep_db.sql. Ele cria as tabelas usuarios, produtos e movimentacoes, além de inserir ao menos 3 registros em cada tabela.')

    document.add_heading('Entrega 8 - Casos de Teste de Software', level=1)
    table = document.add_table(rows=1, cols=4)
    table.style = 'Table Grid'
    header = table.rows[0].cells
    header[0].text = 'Caso'
    header[1].text = 'Cenário'
    header[2].text = 'Entrada'
    header[3].text = 'Resultado esperado'
    for case_id, scenario, input_data, expected in TEST_CASES:
        row = table.add_row().cells
        row[0].text = case_id
        row[1].text = scenario
        row[2].text = input_data
        row[3].text = expected

    document.add_heading('Entrega 8.2 - Ferramentas e Ambientes de Teste', level=2)
    document.add_paragraph('Ferramentas utilizadas: navegador web moderno, React build local e API Django local.')
    document.add_paragraph('Ambiente: Windows 11, backend executado em Django 6.0.5 com SQLite 3.50.4 e frontend React 19.2.6 com Tailwind CSS 3.4.19.')

    document.add_heading('Entrega 9 - Requisitos de Infraestrutura', level=1)
    table = document.add_table(rows=1, cols=2)
    table.style = 'Table Grid'
    header = table.rows[0].cells
    header[0].text = 'Item'
    header[1].text = 'Especificação'
    for item, value in INFRASTRUCTURE:
        row = table.add_row().cells
        row[0].text = item
        row[1].text = value

    document.add_paragraph('Observação: o sistema utiliza autenticação via JWT e expõe a API em Django REST Framework para consumo pelo front em React.')
    document.save(doc_path)


def main() -> None:
    draw_der(DER_PATH)
    write_sql(SQL_PATH)
    build_document(DOC_PATH, DER_PATH)


if __name__ == '__main__':
    main()