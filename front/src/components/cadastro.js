import { useEffect, useMemo, useState } from 'react';
import { useNavigate } from 'react-router-dom';

import { apiRequest } from '../services/api';

export default function CadastroProdutos() {
  const navigate = useNavigate();
  const [products, setProducts] = useState([]);
  const [search, setSearch] = useState('');
  const [message, setMessage] = useState('');
  const [loading, setLoading] = useState(false);
  const [editingId, setEditingId] = useState(null);
  const [form, setForm] = useState({
    name: '',
    description: '',
    category: '',
    material: '',
    size: '',
    weight: '',
    minimum_stock: '',
    quantity: '',
  });

  const sortedProducts = useMemo(() => {
    return [...products].sort((a, b) => a.name.localeCompare(b.name, 'pt-BR'));
  }, [products]);

  async function loadProducts(term = '') {
    const query = term ? `?search=${encodeURIComponent(term)}` : '';
    const data = await apiRequest(`/products/${query}`);
    setProducts(data);
  }

  useEffect(() => {
    if (!localStorage.getItem('access')) {
      navigate('/login');
      return;
    }

    loadProducts().catch((error) => setMessage(error.message));
  }, [navigate]);

  function handleChange(event) {
    const { name, value } = event.target;
    setForm((current) => ({ ...current, [name]: value }));
  }

  function resetForm() {
    setForm({
      name: '',
      description: '',
      category: '',
      material: '',
      size: '',
      weight: '',
      minimum_stock: '',
      quantity: '',
    });
    setEditingId(null);
  }

  async function handleSearch(event) {
    event.preventDefault();
    setMessage('');

    try {
      await loadProducts(search);
      if (!search.trim()) {
        setMessage('Mostrando todos os produtos cadastrados.');
      }
    } catch (error) {
      setMessage(error.message);
    }
  }

  function validateForm() {
    if (!form.name.trim()) {
      return 'O nome do produto é obrigatório.';
    }

    if (Number(form.minimum_stock) < 0 || Number(form.quantity) < 0) {
      return 'Quantidade e estoque mínimo não podem ser negativos.';
    }

    return '';
  }

  async function handleSubmit(event) {
    event.preventDefault();
    setMessage('');

    const validationError = validateForm();
    if (validationError) {
      setMessage(validationError);
      return;
    }

    setLoading(true);
    try {
      const payload = {
        ...form,
        weight: form.weight === '' ? null : Number(form.weight),
        minimum_stock: Number(form.minimum_stock),
        quantity: Number(form.quantity),
      };

      if (editingId) {
        await apiRequest(`/products/${editingId}/`, {
          method: 'PUT',
          body: JSON.stringify(payload),
        });
        setMessage('Produto atualizado com sucesso.');
      } else {
        await apiRequest('/products/', {
          method: 'POST',
          body: JSON.stringify(payload),
        });
        setMessage('Produto cadastrado com sucesso.');
      }

      resetForm();
      await loadProducts(search);
    } catch (error) {
      setMessage(error.message);
    } finally {
      setLoading(false);
    }
  }

  function handleEdit(product) {
    setEditingId(product.id);
    setForm({
      name: product.name,
      description: product.description || '',
      category: product.category || '',
      material: product.material || '',
      size: product.size || '',
      weight: product.weight ?? '',
      minimum_stock: product.minimum_stock,
      quantity: product.quantity,
    });
    setMessage('Editando produto selecionado.');
  }

  async function handleDelete(id) {
    if (!window.confirm('Deseja excluir este produto?')) {
      return;
    }

    try {
      await apiRequest(`/products/${id}/`, { method: 'DELETE' });
      setMessage('Produto excluído com sucesso.');
      await loadProducts(search);
    } catch (error) {
      setMessage(error.message);
    }
  }

  return (
    <main className="app-shell">
      <section className="page-banner">
        <div>
          <p className="section-eyebrow">Cadastro de Produto</p>
          <h2>Produtos cadastrados no sistema</h2>
        </div>

        <button onClick={() => navigate('/principal')} className="secondary-button">
          Voltar para a principal
        </button>
      </section>

      {message && <div className="alert alert-info">{message}</div>}

      <section className="content-grid">
        <article className="form-card light-card">
          <div className="card-header">
            <div>
              <h3>Novo / editar produto</h3>
              <p className="card-subtitle">Preencha os dados obrigatórios e clique em salvar.</p>
            </div>

            {editingId && (
              <button onClick={resetForm} className="text-button">
                Cancelar edição
              </button>
            )}
          </div>

          <form onSubmit={handleSubmit} className="product-form">
            <label className="field field-full">
              <span>Nome do produto</span>
              <input name="name" value={form.name} onChange={handleChange} />
            </label>

            <label className="field field-full">
              <span>Descrição</span>
              <textarea name="description" value={form.description} onChange={handleChange} rows="4" />
            </label>

            <label className="field">
              <span>Categoria</span>
              <input name="category" value={form.category} onChange={handleChange} />
            </label>

            <label className="field">
              <span>Material</span>
              <input name="material" value={form.material} onChange={handleChange} />
            </label>

            <label className="field">
              <span>Tamanho</span>
              <input name="size" value={form.size} onChange={handleChange} />
            </label>

            <label className="field">
              <span>Peso</span>
              <input name="weight" type="number" step="0.01" value={form.weight} onChange={handleChange} />
            </label>

            <label className="field">
              <span>Estoque mínimo</span>
              <input name="minimum_stock" type="number" min="0" value={form.minimum_stock} onChange={handleChange} />
            </label>

            <label className="field">
              <span>Quantidade atual</span>
              <input name="quantity" type="number" min="0" value={form.quantity} onChange={handleChange} />
            </label>

            <button disabled={loading} className="primary-button form-submit">
              {editingId ? 'Atualizar produto' : 'Salvar produto'}
            </button>
          </form>
        </article>

        <article className="list-card dark-card">
          <div className="card-header card-header-column">
            <div>
              <h3>Lista de produtos</h3>
              <p className="card-subtitle">A busca atualiza a tabela automaticamente.</p>
            </div>

            <form onSubmit={handleSearch} className="search-row">
              <input value={search} onChange={(event) => setSearch(event.target.value)} placeholder="Buscar produto" />
              <button className="secondary-button">Buscar</button>
            </form>
          </div>

          <div className="table-wrap">
            <table className="data-table">
              <thead>
                <tr>
                  <th>Produto</th>
                  <th>Qtd</th>
                  <th>Mín.</th>
                  <th>Categoria</th>
                  <th>Ações</th>
                </tr>
              </thead>
              <tbody>
                {sortedProducts.map((product) => {
                  const isLow = product.quantity < product.minimum_stock;

                  return (
                    <tr key={product.id} className={isLow ? 'row-alert' : ''}>
                      <td>
                        <strong>{product.name}</strong>
                        <span>{product.material || 'Sem material informado'}</span>
                      </td>
                      <td>{product.quantity}</td>
                      <td>{product.minimum_stock}</td>
                      <td>{product.category || '-'}</td>
                      <td>
                        <div className="row-actions">
                          <button onClick={() => handleEdit(product)} className="chip chip-warm">Editar</button>
                          <button onClick={() => handleDelete(product.id)} className="chip chip-danger">Excluir</button>
                        </div>
                      </td>
                    </tr>
                  );
                })}

                {sortedProducts.length === 0 && (
                  <tr>
                    <td colSpan="5" className="empty-state empty-state-dark">
                      Nenhum produto encontrado.
                    </td>
                  </tr>
                )}
              </tbody>
            </table>
          </div>
        </article>
      </section>
    </main>
  );
}