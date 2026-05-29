# GESTOR DE PEDIDOS (v3)

Proyecto final refactorizado para la asignatura de Entornos de Desarrollo. 
Se ha partido de un código base (v2) y se han aplicado buenas prácticas de ingeniería de software.

## FASE 1: Configuración
* **Control de versiones:** Git y GitHub.
* **Ramas utilizadas:** `main` (principal) y `refactor-descuentos` (rama de trabajo paralela).

## FASE 2: Refactorización
* **Lógica extraída:** Se ha extraído la lógica matemática del cálculo de descuentos a una función independiente pura llamada `calcular_descuento()`.
* **Beneficio:** Evita la duplicidad de código que existía en el menú de pedidos y centraliza la lógica de negocio para que sea testeable.

## FASE 3: Calidad del Código

### 1. Pruebas Automáticas (pytest)
* Se han eliminado los tests trampa orientados a objetos.
* Se ha implementado `test_pedidos.py` para verificar los límites matemáticos del descuento (>100, >50 y <50).
* Se ha implementado `test_clientes.py` como test de control.
* **Comando de ejecución:** `python -m pytest`

### 2. Documentación (Docstrings)
Se han añadido *docstrings* explicativos (parámetros y retornos) a las funciones principales de la aplicación:
* En `pedidos.py`: `calcular_descuento()` y `nuevo_pedido()`
* En `clientes.py`: `crear_cliente()` y `listar_clientes()`

### 3. Analizador Estático (Ruff)
Se ha configurado Ruff mediante el archivo `pyproject.toml` con las siguientes reglas:
* Longitud máxima de línea: 100 caracteres.
* Versión de Python objetivo: 3.12
* Reglas activas: E (Errores), F (Fallos), W (Warnings), I (Imports).

**Problemas detectados y corregidos:**
1. `I001`: Importaciones desordenadas.
2. `E712`: Mal uso de booleanos (comparaciones `== False` cambiadas a `not`).
3. `W292 / W293`: Falta de saltos de línea al final del archivo y espacios en blanco residuales.
4. `E741`: Uso de variables ambiguas (se cambió `l` por `linea` en los bucles `for`).

## FASE 4: Integración Continua (CI)
Se ha implementado un flujo de trabajo (Workflow) mediante GitHub Actions.
Cada vez que se realiza un *push* a la rama `main` o `refactor-descuentos`, un robot (Ubuntu-latest) realiza automáticamente las siguientes comprobaciones:
1. Instala Python 3.12.
2. Instala las dependencias (`pytest` y `ruff`).
3. Verifica el estilo del código con `ruff check .`
4. Ejecuta la batería de pruebas matemáticas con `python -m pytest`.