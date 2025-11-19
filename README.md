Este repositorio implementa un **mini-compilador** en Python que:

- Usa una **gramática tipo C/Java** reducida (asignaciones y expresiones aritméticas).
- Construye un **AST (Árbol de Sintaxis Abstracta)**.
- Genera **código en tres direcciones (TAC)** a partir del AST.
- Documenta la **gramática**, el **ETDS** y la **tabla de símbolos**.

## Estructura del proyecto

```text
.
├── README.md
├── docs
│   ├── grammar.md
│   ├── etds.md
│   └── symbol_table.md
├── src
│   ├── __init__.py
│   ├── ast_nodes.py
│   ├── codegen.py
│   └── main.py
├── examples
│   └── example1.txt
└── tests
    └── test_codegen.py
```

## Requisitos

- Python 3.9 o superior.

## Cómo ejecutar

```bash
# Clonar el repositorio (GitHub)
git clone <TU_REPO_URL>.git
cd <TU_REPO_FOLDER>

# Ejecutar el ejemplo
python src/main.py
```

La salida esperada (TAC) para el ejemplo `a = b + c * d;` es:

```text
t1 = c * d
t2 = b + t1
a = t2
```

## Contenido principal

- `docs/grammar.md`: Gramática GIC del lenguaje.
- `docs/etds.md`: Esquema de Traducción Dirigido por la Sintaxis (ETDS).
- `docs/symbol_table.md`: Diseño de la tabla de símbolos.
- `src/ast_nodes.py`: Definición de nodos del AST.
- `src/codegen.py`: Generador de código en tres direcciones a partir del AST.
- `src/main.py`: Punto de entrada; crea un AST de ejemplo y genera TAC.
- `tests/test_codegen.py`: Prueba unitaria básica para validar el generador de TAC.

