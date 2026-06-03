-- Banco de dados: saep_db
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

-- Credenciais de exemplo removidas por segurança. Substitua por contas reais quando necessário.
INSERT INTO usuarios (nome, username, senha) VALUES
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
