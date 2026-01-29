# 🔐 OAuth 2.0 com Django e GitHub

Este projeto faz parte do **curso atual sobre OAuth 2.0**, onde aprendemos na prática como implementar **autenticação social usando GitHub** em uma aplicação Django.

O foco é entender **como funciona o fluxo OAuth 2.0**, como integrar provedores externos e como proteger rotas utilizando autenticação real de mercado.

---

## 🚀 O que é OAuth 2.0?

OAuth 2.0 é um **protocolo de autorização** que permite que aplicações terceiras autentiquem usuários **sem precisar da senha** deles.

Neste projeto:
- O **GitHub** é o provedor de autenticação
- O **Django** é o cliente OAuth
- O usuário faz login com sua conta GitHub
- O Django recebe os dados de forma segura

---

## 🧠 O que você vai aprender neste projeto

- Conceito e funcionamento do OAuth 2.0
- Login social com GitHub
- Configuração do `django-allauth`
- Uso de variáveis de ambiente para proteger credenciais
- Criação de área de membros protegida
- Logout seguro
- Boas práticas de segurança (sem secrets no Git)

---

## 🛠️ Tecnologias utilizadas

- Python 3
- Django
- Django Allauth
- OAuth 2.0
- GitHub OAuth
- HTML + CSS
- Variáveis de ambiente (`.env`)

---

## 📂 Estrutura do projeto (simplificada)

.
├── core/
├── templates/
│ ├── index.html # Tela de login com GitHub
│ └── members.html # Área protegida (logado)
├── static/
├── .env.example
├── .gitignore
├── manage.py
└── README.md


---

## 🔑 Autenticação com GitHub

A autenticação é feita via **OAuth 2.0**, utilizando o GitHub como provedor.

### Fluxo resumido:
1. Usuário clica em "Login com GitHub"
2. GitHub solicita autorização
3. GitHub retorna os dados do usuário
4. Django cria/autentica o usuário automaticamente
5. Usuário acessa a área de membros

---

## 🔐 Segurança (muito importante)

Nenhuma credencial sensível é versionada no Git.

As chaves ficam em variáveis de ambiente:

```env
DJANGO_SECRET_KEY=
GITHUB_CLIENT_ID=
GITHUB_CLIENT_SECRET=