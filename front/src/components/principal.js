import { useEffect, useState } from 'react';
import { useNavigate } from 'react-router-dom';

import { apiRequest, clearAuth, getUserName } from '../services/api';

export default function Principal() {
  const [user, setUser] = useState(getUserName());
  const navigate = useNavigate();

  useEffect(() => {
    if (!localStorage.getItem('access')) {
      navigate('/login');
      return;
    }

    apiRequest('/me/')
      .then((data) => {
        setUser(data.username);
        localStorage.setItem('username', data.username);
      })
      .catch(() => navigate('/login'));
  }, [navigate]);

  function handleLogout() {
    clearAuth();
    navigate('/login');
  }

  return (
    <main className="app-shell">
      <section className="dashboard-card">
        <header className="dashboard-header">
          <div>
            <p className="section-eyebrow">Tela principal</p>
            <h2>Bem-vindo, {user || 'usuário'}</h2>
            <p className="section-description">
              Use os atalhos abaixo para cadastrar produtos, controlar movimentações e acompanhar o status do estoque.
            </p>
          </div>

          <button onClick={handleLogout} className="secondary-button">
            Sair
          </button>
        </header>

        <div className="action-grid">
          <button onClick={() => navigate('/cadastro')} className="action-card action-card-warm">
            <span>Cadastro de Produto</span>
            <strong>Gerenciar itens do almoxarifado</strong>
            <p>Crie, edite, busque e exclua produtos com validação de dados.</p>
          </button>

          <button onClick={() => navigate('/gestao')} className="action-card action-card-cold">
            <span>Gestão de Estoque</span>
            <strong>Registrar entradas e saídas</strong>
            <p>Lance movimentações com data, responsável e alerta quando o estoque ficar abaixo do mínimo.</p>
          </button>
        </div>
      </section>
    </main>
  );
}