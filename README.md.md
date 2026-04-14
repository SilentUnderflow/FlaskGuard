# 🔐 Sistema de Autenticação Flask

Olá! Eu sou o **Pablo**, e este projeto representa um marco importante na minha jornada de desenvolvimento. 🚀

## 👤 Quem sou eu?
Sou um desenvolvedor e estudante em ciber em constante evolução, focado em construir soluções robustas e funcionais. Acredito que, para avançar com maestria, às vezes é necessário revisitar as bases.

## 🎯 Objetivo do Projeto
Este projeto nasceu de uma decisão estratégica: **dar um passo atrás para saltar mais longe**. 
Ao encontrar desafios em um projeto anterior mais complexo, decidi refazer este painel de login e cadastro do zero. O objetivo foi consolidar conceitos fundamentais de integração entre backend e frontend, garantindo uma base sólida para destravar e evoluir meus projetos futuros.

---

## 🛠️ Tecnologias Utilizadas

O projeto foi construído com uma stack moderna e eficiente, focada em segurança e simplicidade:

| Tecnologia | Descrição |
| :--- | :--- |
| **Python 3** | Linguagem principal do backend. |
| **Flask** | Micro-framework web para gerenciamento de rotas e requisições. |
| **SQLite3** | Banco de dados relacional leve para armazenamento de usuários. |
| **Werkzeug** | Utilizado para criptografia de senhas (**Hash & Salt**). |
| **HTML5 & CSS3** | Estruturação e estilização moderna com foco em UX/UI. |
| **JavaScript** | Implementação inicial para interações no frontend. |

---

## 🚀 Funcionalidades

- [x] **Criação de Conta**: Cadastro de novos usuários com validação de campos (Nome, Email, Idade e Senha).
- [x] **Segurança Avançada**: Armazenamento de senhas utilizando `generate_password_hash` para garantir que dados sensíveis nunca fiquem expostos.
- [x] **Login Autenticado**: Verificação de credenciais comparando o hash do banco de dados com o input do usuário.
- [x] **Interface Responsiva**: Design moderno com gradientes e elementos visuais atraentes, focado na experiência do usuário.
- [x] **Banco de Dados Automatizado**: Script para criação automática da estrutura de tabelas.

---

## 📁 Estrutura do Projeto

```text
.
├── app.py              # Arquivo principal com as rotas Flask
├── database/
│   └── db.py           # Script de configuração do Banco de Dados
├── instance/
│   └── users.db        # Banco de dados SQLite (gerado automaticamente)
├── static/
│   ├── css/
│   │   └── style.css   # Estilização completa do sistema
│   └── js/
│       └── script.js  # Lógica de interação frontend
└── templates/
    ├── login.html      # Página de acesso
    └── create_account.html # Página de registro
```

---

## ⚙️ Como Executar

1. **Instale as dependências**:
   ```bash
   pip install flask
   ```

2. **Prepare o Banco de Dados**:
   Execute o script dentro da pasta `database`:
   ```bash
   python database/db.py
   ```

3. **Inicie o Servidor**:
   ```bash
   python app.py
   ```

4. **Acesse no Navegador**:
   Vá para `http://127.0.0.1:5000`

---

## 📈 Próximos Passos
- [ ] Implementar validações de formulário via JavaScript.
- [ ] Adicionar recuperação de senha.
- [ ] Criar um dashboard principal após o login.

---
*Desenvolvido com dedicação por **Pablo**.* 🚀
