# Padaria Online - Pão & Prosa

Projeto acadêmico de desenvolvimento web com **Python + Django**. O site permite consultar o cardápio, pesquisar produtos, adicionar itens à sacola, escolher retirada ou entrega e enviar um pedido para a padaria. A equipe administra produtos e pedidos pelo Django Admin.

## Funcionalidades

- Página inicial com apresentação e produtos em destaque.
- Catálogo com filtro por categoria e busca por nome.
- Página de detalhes do produto.
- Sacola/carrinho com atualização e remoção de quantidades.
- Finalização com nome, telefone, forma de recebimento, endereço e observações.
- Registro do pedido no banco de dados com código de acompanhamento.
- Painel administrativo para cadastrar produtos e atualizar o status dos pedidos.
- Layout responsivo para computador e celular.

## Requisitos

- Python 3.10 ou superior (recomendado Python 3.12).
- Acesso à internet para instalar as dependências na primeira configuração.

## Execução no Windows

Abra o Prompt de Comando ou o terminal do VS Code na pasta do projeto e execute:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py seed_products
python manage.py runserver
```

Acesse no navegador: **http://127.0.0.1:8000/**

Também é possível iniciar pelo arquivo `executar_windows.bat`, que cria o ambiente virtual, instala as dependências, cria as tabelas, cadastra os produtos de exemplo e inicia o servidor.

### Painel administrativo

Com o ambiente virtual ativado, abra outro terminal na pasta do projeto e execute:

```powershell
python manage.py createsuperuser
```

Informe usuário e senha. Depois abra **http://127.0.0.1:8000/admin/** e entre com as credenciais criadas. Em Produtos e Pedidos, a equipe pode manter o catálogo e acompanhar as solicitações recebidas.

## Execução no Linux/macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py seed_products
python manage.py runserver
```

## Testes automatizados

Com o ambiente virtual ativo e as dependências instaladas:

```bash
python manage.py test
```

Os testes cobrem o carregamento da página inicial e do catálogo, a inclusão na sacola e a criação de pedido.

## Estrutura principal

```text
padaria_online/
|-- config/                  # configurações, URLs e WSGI
|-- loja/                    # modelos, views, rotas, admin e testes
|   |-- management/commands/ # comando para cadastrar produtos de exemplo
|   `-- migrations/          # estrutura inicial do banco de dados
|-- templates/               # páginas HTML renderizadas pelo Django
|-- static/css/              # estilos responsivos
|-- docs/screenshots/        # prévias visuais das telas
|-- manage.py                # comandos administrativos
|-- requirements.txt         # dependências Python
`-- README.md                # este guia
```

## Publicar o código no GitHub

1. Crie uma conta em https://github.com/ (caso ainda não tenha).
2. Crie um repositório vazio, por exemplo `padaria-online-django`.
3. Na pasta do projeto, execute os comandos abaixo, substituindo `SEU-USUARIO` pelo nome da sua conta:

```bash
git init
git add .
git commit -m "Projeto inicial Padaria Online com Django"
git branch -M main
git remote add origin https://github.com/SEU-USUARIO/padaria-online-django.git
git push -u origin main
```

4. Copie a URL do repositório publicado e coloque-a no campo indicado no relatório PDF.

## Hospedagem opcional do site

O enunciado pede o endereço de hospedagem do código (por exemplo, GitHub). Se também desejar colocar o site no ar, o projeto inclui `Procfile` e `render.yaml` como ponto de partida para Render. Configure as variáveis `SECRET_KEY`, `DEBUG=False` e `ALLOWED_HOSTS` no serviço. Para uso real, utilize banco PostgreSQL persistente; o SQLite local é adequado para desenvolvimento e demonstração, mas o disco de serviços gratuitos pode ser efêmero.

## Observações importantes

- O pagamento não é processado no site. A padaria combina o pagamento diretamente com o cliente.
- A opção de entrega registra o endereço; taxa, prazo e disponibilidade devem ser confirmados pela padaria.
- O projeto usa produtos de exemplo cadastrados pelo comando `seed_products`. Ajuste nomes, descrições e preços conforme a padaria fictícia ou real escolhida.
- Antes de publicar em produção, configure uma `SECRET_KEY` segura, revise `DEBUG`, domínios permitidos, banco persistente, HTTPS e política de privacidade.
- As imagens em `docs/screenshots/` são prévias visuais estáticas do layout. Depois de executar o Django, faça capturas reais do navegador para comprovar o funcionamento e substituí-las no relatório, se solicitado.

**Nota de preparação:** o ambiente usado para montar este pacote não tinha Django instalado e não permitiu baixar dependências. O código, a migração inicial, o comando de produtos e os testes estão incluídos, mas a execução real precisa ser confirmada no computador do estudante.
