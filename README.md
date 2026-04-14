# 🛡️ FlaskGuard: Sistema de Autenticação Seguro

Olá! Eu sou o **Pablo**, estudante de **Tecnólogo em Cibersegurança**. 🛡️

Este projeto é o **FlaskGuard**, um sistema de login e cadastro desenvolvido com foco em práticas seguras de backend e proteção de dados. 

---

## 🚀 O Diferencial do Projeto: IA + Cibersegurança
Este projeto foi desenvolvido com o auxílio de **Inteligência Artificial (IA)** do início ao fim. Como estudante de Cibersegurança, utilizei a IA não apenas para acelerar o desenvolvimento do código, mas também para auditar as práticas de segurança, como a implementação de hashing de senhas e prevenção de SQL Injection. 

Acredito que o futuro da TI está na **parceria entre o conhecimento humano e a eficiência das IAs**.

---

## 🛡️ Foco em Segurança (Cybersecurity)
Como futuro profissional de cibersegurança, implementei as seguintes camadas de proteção:

- [x] **Password Hashing (Argon2/Werkzeug)**: As senhas nunca são salvas em texto puro. Elas passam por um processo de *Salt* e *Hash* antes de irem para o banco.
- [x] **Prevenção de SQL Injection**: Utilização de consultas parametrizadas com `sqlite3` para evitar ataques de injeção de comandos.
- [x] **Validação de Inputs**: Verificação rigorosa de todos os campos de formulário no backend.

---

## 🛠️ Tecnologias Utilizadas

| Tecnologia | Descrição |
| :--- | :--- |
| **Python / Flask** | Core do sistema e gerenciamento de rotas. |
| **SQLite3** | Banco de dados relacional para persistência de usuários. |
| **Werkzeug Security** | Criptografia avançada para proteção de credenciais. |
| **HTML5 & CSS3** | Interface moderna, responsiva e com foco em UX. |
| **IA Assistance** | Utilizada para otimização de código e auditoria de segurança. |

---

## 🎯 Motivação Estratégica
Este projeto representa um **passo estratégico** na minha jornada. Decidi reconstruir este sistema do zero para consolidar os fundamentos de integração entre software e segurança, criando uma base sólida para destravar projetos mais complexos no futuro.

---

## 📁 Estrutura do Projeto
```text
.
├── app.py              # Backend e Rotas (Flask)
├── database/
│   └── db.py           # Configuração do Banco de Dados
├── static/
│   ├── css/style.css   # Estilização Moderna
│   └── js/script.js    # Interações Frontend
└── templates/
    ├── login.html      # Tela de Acesso
    └── create_account.html # Tela de Registro
```

---

## 📈 Próximos Passos
- [ ] Implementar autenticação de dois fatores (2FA).
- [ ] Adicionar logs de tentativas de acesso para monitoramento.
- [ ] Criar um Dashboard de administração seguro.

---
*Desenvolvido com foco em segurança por **Pablo (SilentUnderflow)**.* 🚀🛡️
