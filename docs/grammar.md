# Gramática del Lenguaje (GIC)

Símbolo inicial: `P`

```text
P  → L
L  → L S
L  → S
S  → id = E ;
E  → E + T
E  → E - T
E  → T
T  → T * F
T  → T / F
T  → F
F  → ( E )
F  → id
F  → num
```

El lenguaje soporta:

- Asignaciones simples: `id = expresión;`
- Expresiones aritméticas con `+`, `-`, `*`, `/`
- Paréntesis
- Identificadores (`id`) y números (`num`)
