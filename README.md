# Horas trabajadas y jornada laboral

Fundamentos de Programación (213022), Fase 5, Problema 5.

## Descripción del problema

Una matriz registra las horas que trabajaron 4 personas de lunes a viernes. El programa calcula el total semanal de cada una y clasifica su jornada:

- Más de 40 horas: **Sobretiempo**
- 40 horas o menos: **Horario estándar**

## Funciones

- `calcular_total_horas(fila)`: suma las horas de lunes a viernes de una persona.
- `clasificar_jornada(total_horas)`: indica si el total es sobretiempo u horario estándar.
- `mostrar_informe(matriz)`: muestra el nombre, el total y la jornada de cada persona.

## Cómo ejecutarlo

```bash
python3 jornada_laboral.py
```

## Resultado esperado

```text
INFORME SEMANAL DE HORAS TRABAJADAS
--------------------------------------------------
Nombre            Total horas   Jornada
--------------------------------------------------
Laura Gómez       44            Sobretiempo
Andrés Pérez      40            Horario estándar
Camila Rojas      36            Horario estándar
Julián Torres     41            Sobretiempo
--------------------------------------------------
```
