# Tabla de Símbolos

Para este mini-lenguaje, es suficiente una tabla de símbolos global.

## Estructura de cada entrada

```text
name   : string  # nombre del identificador
type   : string  # int, float, etc. (simplificado a 'int' en este ejemplo)
scope  : string  # 'global' en este mini-proyecto
address: int     # desplazamiento o dirección (opcional / simulado)
extra  : dict    # información adicional (inicializado, constante, etc.)
```

## Ejemplo de tabla de símbolos

Para el programa:

```c
a = b + c * d;
x = a - 3;
```

Una tabla de símbolos posible:

```text
name | type | scope  | address | extra
-----+------+--------+---------+------
a    | int  | global | 0       | -
b    | int  | global | 4       | -
c    | int  | global | 8       | -
d    | int  | global | 12      | -
x    | int  | global | 16      | -
```

En una implementación completa, la tabla se manejaría en la fase semántica junto con el parser.
