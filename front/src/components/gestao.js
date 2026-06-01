import React from 'react';

export default function GestaoEstoque() {
  return (
    <div>
      <h2>Gestão de Estoque</h2>
      <button>Voltar</button>

      <div>
        <label>Selecionar Produto: </label>
        <select>
          <option>Produto A</option>
          <option>Produto B</option>
        </select>
        
        <br />
        <label>Tipo: </label>
        <select>
          <option>Entrada</option>
          <option>Saída</option>
        </select>

        <br />
        <input type="number" placeholder="Quantidade" />
        {/*Coloque a data aqui*/}
        
        <br />
        <button>Registrar Movimentação</button>
      </div>

      <div style={{ color: 'red', marginTop: '20px' }}>
        {/* Lógica de alerta: Estoque abaixo do mínimo */}
        <strong>Atenção:</strong> Existem produtos abaixo da quantidade mínima!
      </div>
    </div>
  );
}