import { useState } from 'react';
import { useNavigate } from 'react-router-dom';

import { apiRequest } from '../services/api';

function Login() {
    const [username, setUsername] = useState('');
    const [password, setPassword] = useState('');
    const [erro, setErro] = useState('');
    const [loading, setLoading] = useState(false);

    const navigate = useNavigate();

    async function handleLogin(e) {
        e.preventDefault();
        setErro('');
        setLoading(true);

        try {
            const data = await apiRequest('/token/', {
                method: 'POST',
                body: JSON.stringify({ username, password }),
                headers: {
                    'Content-Type': 'application/json',
                },
            });

            localStorage.setItem('access', data.access);
            localStorage.setItem('refresh', data.refresh);

            const me = await apiRequest('/me/');
            localStorage.setItem('username', me.username);

            navigate('/principal');
        } catch (error) {
            setErro(error.message);
        } finally {
            setLoading(false);
        }
    }

    return (
        <main className="login-page">
            <section className="login-layout">
                <div className="login-brand-panel">
                    <div className="brand-badge">SAEP Prova</div>
                    <h1>Controle de almoxarifado com foco em rastreabilidade e estoque mínimo.</h1>
                    <p>
                        Entre para cadastrar produtos, registrar entradas e saídas e acompanhar alertas automáticos quando o estoque ficar abaixo do mínimo.
                    </p>

                    <div className="feature-grid">
                        <article>
                            <strong>Login</strong>
                            <span>JWT com integração ao Django.</span>
                        </article>
                        <article>
                            <strong>Cadastro</strong>
                            <span>CRUD completo de produtos.</span>
                        </article>
                        <article>
                            <strong>Gestão</strong>
                            <span>Movimentação e alertas.</span>
                        </article>
                    </div>
                </div>

                <div className="login-form-panel">
                    <form onSubmit={handleLogin} className="auth-card">
                        <div className="auth-header">
                            <p>Acesso</p>
                            <h2>Entrar no sistema</h2>
                            <span>Use suas credenciais para continuar.</span>
                        </div>

                        <label className="field">
                            <span>Usuário</span>
                            <input
                                type="text"
                                value={username}
                                onChange={(e) => setUsername(e.target.value)}
                                placeholder="Digite seu usuário"
                            />
                        </label>

                        <label className="field">
                            <span>Senha</span>
                            <input
                                type="password"
                                value={password}
                                onChange={(e) => setPassword(e.target.value)}
                                placeholder="Digite sua senha"
                            />
                        </label>

                        {erro && <div className="alert alert-error">{erro}</div>}

                        <button type="submit" disabled={loading} className="primary-button">
                            {loading ? 'Entrando...' : 'Entrar'}
                        </button>

                        <p className="helper-text">O sistema redireciona para a interface principal após autenticação.</p>
                    </form>
                </div>
            </section>
        </main>
    );
}

export default Login;