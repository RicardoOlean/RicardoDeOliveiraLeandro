import React from 'react';

export default function CadastroProdutos() {
  return (
    <div>
      <h2>Cadastro de Produtos</h2>
      <button>Voltar</button>
      
      <div>
        <h3>Novo / Editar Produto</h3>
        <input type="text" placeholder="Nome do Produto" />
        <input type="text" placeholder="Descrição" />
        <input type="number" placeholder="Quantidade Mínima" />
        <button>Salvar</button>
      </div>

      <hr />
      
      <div>
        
        <h3>Lista de Produtos</h3>
         {/*Atenção Aluno: Coloque o campo de busca e botão aqui */}
        
       
        <ul>
          {/*Mapeie aqui a lista de produtos*/}
          <li>
            Exemplo: Papel A4 - 
            <button>Editar</button>
            <button>Excluir</button>
          </li>
        </ul>
      </div>
    </div>
  );
}