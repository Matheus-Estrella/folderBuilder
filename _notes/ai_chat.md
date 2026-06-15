# Folder Builder

## Objetivo

Ferramenta desktop em Python para exportar e reconstruir arquiteturas de projetos.

O sistema possui dois modos:

### Exportar Blueprint

Escaneia uma pasta existente e gera um JSON contendo:

* Estrutura de diretórios
* Estrutura de arquivos
* Nomes dos arquivos
* Extensões dos arquivos

Não copia conteúdo dos arquivos.

Exemplo:

Projeto:

```text
src/
├── main.py
├── service.py
└── domain/
    └── entity.py
```

Blueprint:

```json
{
  "structure": {
    "name": "src",
    "type": "directory",
    "children": [
      {
        "name": "main.py",
        "type": "file"
      },
      {
        "name": "service.py",
        "type": "file"
      },
      {
        "name": "domain",
        "type": "directory",
        "children": [
          {
            "name": "entity.py",
            "type": "file"
          }
        ]
      }
    ]
  }
}
```

---

### Construir Blueprint

Recebe um JSON exportado anteriormente e recria:

* Pastas
* Arquivos vazios

Os arquivos são criados usando:

```python
Path(...).touch(exist_ok=True)
```

Nenhum conteúdo é copiado.

---

## Arquitetura

DDD simplificado.

### Domain

Responsável pelas regras centrais.

#### Entities

* StructureNode
* Blueprint

#### Repositories

* BlueprintRepository

#### Value Objects

* NodeType
* NodeName
* DirectoryPath

---

### Application

Responsável pelos casos de uso.

#### Use Cases

* ExportBlueprintUseCase
* BuildBlueprintUseCase

#### DTOs

* BlueprintDTO

---

### Infrastructure

Responsável pela comunicação externa.

#### Filesystem

* FileSystemScanner
* FileSystemBuilder

#### Persistence

* JsonBlueprintRepository

---

### Presentation

Interface gráfica Tkinter.

#### MainWindow

Possui dois fluxos:

* Exportar Blueprint
* Construir Blueprint

---

## Requisitos

### Exportação

Deve exportar:

* Diretórios
* Arquivos

### Importação

Deve criar:

* Diretórios
* Arquivos vazios

### Não deve

* Copiar conteúdo
* Clonar projetos
* Ler texto interno dos arquivos
* Gerar código automaticamente

---

## Tecnologias

* Python
* Tkinter
* pathlib
* json

---

## Estrutura Atual

```text
folder_builder/
│
├── application/
├── domain/
├── infrastructure/
├── presentation/
├── tests/
└── main.py
```

---

## Objetivo Futuro

Transformar o Folder Builder em uma ferramenta de blueprint arquitetural capaz de:

* Versionar arquiteturas
* Compartilhar arquiteturas
* Comparar arquiteturas
* Gerar esqueletos de projetos
* Servir como base para frameworks internos
