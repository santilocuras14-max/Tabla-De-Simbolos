# ETDS – Esquema de Traducción Dirigido por la Sintaxis

Definimos atributos:

- Para no terminales:
  - `E.place`, `T.place`, `F.place` → nombre del temporal o variable donde queda el resultado.
  - `E.code`, `T.code`, `F.code`, `S.code` → lista de instrucciones de tres direcciones.
- Para terminales:
  - `id.lex` → lexema del identificador.
  - `num.lex` → lexema del número.

Suponemos funciones auxiliares:

- `newtemp()` → genera temporales `t1, t2, t3, ...`
- `emit(op, arg1, arg2, result)` → genera una instrucción TAC.

## Reglas del ETDS (resumen)

```text
S → id = E ;
    S.code = E.code || emit("=", E.place, "", id.lex)

E → E1 + T
    E.place = newtemp()
    E.code  = E1.code || T.code || emit("+", E1.place, T.place, E.place)

E → E1 - T
    E.place = newtemp()
    E.code  = E1.code || T.code || emit("-", E1.place, T.place, E.place)

E → T
    E.place = T.place
    E.code  = T.code

T → T1 * F
    T.place = newtemp()
    T.code  = T1.code || F.code || emit("*", T1.place, F.place, T.place)

T → T1 / F
    T.place = newtemp()
    T.code  = T1.code || F.code || emit("/", T1.place, F.place, T.place)

T → F
    T.place = F.place
    T.code  = F.code

F → ( E )
    F.place = E.place
    F.code  = E.code

F → id
    F.place = id.lex
    F.code  = ∅

F → num
    F.place = num.lex
    F.code  = ∅
```

Al final, `P.code` representa el código de tres direcciones completo del programa.
