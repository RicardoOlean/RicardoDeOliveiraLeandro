import { useEffect, useMemo, useState } from 'react';
import { useNavigate } from 'react-router-dom';

import { apiRequest } from '../services/api';

export default function GestaoEstoque() {
  const navigate = useNavigate();
  const [products, setProducts] = useState([]);
  const [movements, setMovements] = useState([]);
  const [alertMessage, setAlertMessage] = useState('');
  const [form, setForm] = useState({
    product: '',
    movement_type: 'entry',
    quantity: '',
    movement_date: new Date().toISOString().slice(0, 10),
    note: '',
  });

  const sortedProducts = useMemo(() => {
    return [...products].sort((a, b) => a.name.localeCompare(b.name, 'pt-BR'));
  }, [products]);

  useEffect(() => {
    if (!localStorage.getItem('access')) {
      navigate('/login');
      return;
    }

    Promise.all([apiRequest('/products/'), apiRequest('/movements/')])
      .then(([productsData, movementsData]) => {
        setProducts(productsData);
        setMovements(movementsData);
      })
      .catch((error) => setAlertMessage(error.message));
  }, [navigate]);

  function handleChange(event) {
    const { name, value } = event.target;
    setForm((current) => ({ ...current, [name]: value }));
  }

  async function handleSubmit(event) {
    event.preventDefault();
    setAlertMessage('');

    if (!form.product || !form.quantity || Number(form.quantity) <= 0) {
      setAlertMessage('Selecione um produto e informe uma quantidade válida.');
      return;
    }

    try {
      const response = await apiRequest('/movements/create/', {
        method: 'POST',
        body: JSON.stringify({
          product: Number(form.product),
          movement_type: form.movement_type,
          quantity: Number(form.quantity),
          movement_date: form.movement_date,
          note: form.note,
        }),
      });

      setAlertMessage(response.warning || 'Movimentação registrada com sucesso.');
      setForm((current) => ({ ...current, quantity: '', note: '' }));

      const [updatedProducts, updatedMovements] = await Promise.all([
        apiRequest('/products/'),
        apiRequest('/movements/'),
      ]);

      setProducts(updatedProducts);
      setMovements(updatedMovements);
    } catch (error) {
      setAlertMessage(error.message);
    }
  }

  return (
    <main className="app-shell">
      <section className="page-banner page-banner-cyan">
        <div>
          <p className="section-eyebrow">Gestão de Estoque</p>
          <h2>Movimentação de entradas e saídas</h2>
        </div>

        <button onClick={() => navigate('/principal')} className="secondary-button">
          Voltar para a principal
        </button>
      </section>

      {alertMessage && <div className="alert alert-cyan">{alertMessage}</div>}

      <section className="content-grid content-grid-gestion">
        <article className="form-card light-card">
          <h3>Nova movimentação</h3>
          <p className="card-subtitle">A saída dispara alerta automático quando o estoque fica abaixo do mínimo.</p>

          <form onSubmit={handleSubmit} className="movement-form">
            <label className="field field-full">
              <span>Produto</span>
              <select name="product" value={form.product} onChange={handleChange}>
                <option value="">Selecione um produto</option>
                {sortedProducts.map((product) => (
                  <option key={product.id} value={product.id}>
                    {product.name} - Atual: {product.quantity}
                  </option>
                ))}
              </select>
            </label>

            <div className="two-column-fields">
              <label className="field">
                <span>Tipo</span>
                <select name="movement_type" value={form.movement_type} onChange={handleChange}>
                  <option value="entry">Entrada</option>
                  <option value="exit">Saída</option>
                </select>
              </label>

              <label className="field">
                <span>Data</span>
                <input name="movement_date" type="date" value={form.movement_date} onChange={handleChange} />
              </label>
            </div>

            <label className="field field-full">
              <span>Quantidade</span>
              <input name="quantity" type="number" min="1" value={form.quantity} onChange={handleChange} />
            </label>

            <label className="field field-full">
              <span>Observação</span>
              <textarea name="note" value={form.note} onChange={handleChange} rows="4" />
            </label>

            <button className="primary-button form-submit">Registrar movimentação</button>
          </form>
        </article>

        <div className="stacked-panels">
          <article className="list-card dark-card">
            <div className="card-header card-header-column">
              <div>
                <h3>Produtos em estoque</h3>
                <p className="card-subtitle">Lista em ordem alfabética usando ordenação no front.</p>
              </div>
            </div>

            <div className="table-wrap">
              <table className="data-table data-table-dark">
                <thead>
                  <tr>
                    <th>Produto</th>
                    <th>Atual</th>
                    <th>Mín.</th>
                    <th>Status</th>
                  </tr>
                </thead>
                <tbody>
                  {sortedProducts.map((product) => {
                    const lowStock = product.quantity < product.minimum_stock;

                    return (
                      <tr key={product.id}>
                        <td>{product.name}</td>
                        <td>{product.quantity}</td>
                        <td>{product.minimum_stock}</td>
                        <td>
                          <span className={lowStock ? 'chip chip-danger' : 'chip chip-success'}>
                            {lowStock ? 'Abaixo do mínimo' : 'Estoque normal'}
                          </span>
                        </td>
                      </tr>
                    );
                  })}

                  {sortedProducts.length === 0 && (
                    <tr>
                      <td colSpan="4" className="empty-state empty-state-dark">
                        Nenhum produto cadastrado.
                      </td>
                    </tr>
                  )}
                </tbody>
              </table>
            </div>
          </article>

          <article className="list-card dark-card">
            <h3>Histórico recente</h3>
            <div className="history-list">
              {movements.slice(0, 5).map((movement) => (
                <div key={movement.id} className="history-item">
                  <strong>{movement.product_name}</strong>
                  <p>
                    {movement.movement_label} de {movement.quantity} em {movement.movement_date} por {movement.responsible_name}
                  </p>
                </div>
              ))}

              {movements.length === 0 && <p className="muted-text">Ainda não há movimentações registradas.</p>}
            </div>
          </article>
        </div>
      </section>
    </main>
  );
}