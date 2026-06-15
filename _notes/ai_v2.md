# Folder Builder V2 - Roadmap

## Objetivo

Transformar o Folder Builder de um exportador/importador de estruturas em uma ferramenta de gerenciamento de blueprints arquiteturais.

---

# Fase 1 — UX e Integração Windows

## V2.1 — Menu de Contexto do Windows

Adicionar opções ao botão direito:

### Sobre pastas

* Exportar Blueprint

### Sobre arquivos .json do Folder Builder

* Construir Blueprint

Fluxo:

Botão direito em uma pasta

→ Folder Builder
→ Exportar Blueprint

Botão direito em um blueprint.json

→ Folder Builder
→ Construir Blueprint

---

## V2.2 — Ícone na Bandeja (System Tray)

Executar em background.

Menu:

* Abrir Folder Builder
* Exportar Blueprint
* Construir Blueprint
* Limpar Cache
* Sair

Biblioteca:

pystray

---

## V2.3 — Interface Moderna

Migrar de Tkinter padrão para CustomTkinter.

Objetivos:

* Dark Mode
* Botões modernos
* Cards
* Layout responsivo
* TreeView estilizada

Sem trocar a arquitetura DDD.

---

# Fase 2 — Blueprint Explorer

## V2.4 — Preview da Estrutura

Antes de exportar:

Mostrar árvore navegável.

Exemplo:

Projeto
├── main.py
├── src
│   └── service.py

Recursos:

* Expandir
* Recolher
* Pesquisar

---

## V2.5 — Copiar TreeView

Botão:

[ Copiar TreeView ]

Resultado:

Projeto
├── main.py
├── src
│   └── service.py

Copiado para clipboard.

Objetivo:

Trocar arquiteturas rapidamente com IA.

---

## V2.6 — Importar TreeView

Aceitar:

Projeto
├── main.py
├── src
│   └── service.py

Converter automaticamente para:

Blueprint JSON

Depois permitir:

Construir Estrutura

Fluxo:

TreeView
→ JSON
→ Estrutura

---

## V2.7 — Preview JSON

Exibir:

Estrutura | JSON

lado a lado.

Exemplo:

[TreeView] [JSON]

Botões:

* Copiar TreeView
* Copiar JSON

---

# Fase 3 — Ignorados

## V2.8 — Perfil de Ignorados

Perfis prontos:

### Python

* **pycache**
* .venv
* venv
* .pytest_cache
* build
* dist
* *.pyc

### Node

* node_modules
* dist
* build
* coverage

### Java

* target
* .gradle

### Flutter

* build
* .dart_tool

---

## V2.9 — Switch Global

Toggle:

[ Ignorar arquivos descartáveis ]

ON

Utiliza perfis.

OFF

Escaneia tudo.

---

## V2.10 — Ignorados Personalizados

Usuário pode adicionar:

* Arquivos
* Pastas
* Extensões

Exemplos:

*.map
*.env
*.log
cache

---

# Fase 4 — Cache Cleaner

## V2.11 — Itens Excluíveis

Novo conceito.

Não é igual aos ignorados.

Ignorados:
→ não entram no blueprint.

Excluíveis:
→ podem ser apagados.

---

## V2.12 — Perfis de Limpeza

Python

* **pycache**
* *.pyc
* .pytest_cache

Node

* node_modules
* coverage

Java

* target

Flutter

* build
* .dart_tool

---

## V2.13 — Scan de Limpeza

Exibir:

Encontrados:

✔ 53 **pycache**
✔ 412 *.pyc

Espaço recuperável:

123 MB

---

## V2.14 — Executar Limpeza

Botão:

[ Limpar ]

Com confirmação.

---

# Fase 5 — Segurança

## V2.15 — Arquivos Sensíveis

Detectar:

.env
.env.local
*.pem
*.key
*.pfx
*.crt
id_rsa

Aviso:

"Arquivos sensíveis encontrados."

Opções:

* Ignorar
* Adicionar ao perfil de ignorados

---

# Fase 6 — Distribuição

## V2.16 — Build Automatizado

Script:

build.bat

Executa:

* limpar build anterior
* gerar exe
* copiar configs
* copiar ícones

---

## V2.17 — Instalador

Inno Setup

Instala:

* Folder Builder
* Menu de Contexto
* Ícone da Bandeja
* Atalhos

---

# Fora do Escopo

Não implementar agora:

* Histórico
* Comparação de arquiteturas
* Templates de projetos
* Geração automática de código
* Sincronização com Git
