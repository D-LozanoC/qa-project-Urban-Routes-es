# Urban Routes – Pruebas automatizadas

## Descripción del proyecto

Proyecto de automatización de pruebas de interfaz para la aplicación web **Urban Routes**. Su objetivo es validar, mediante Selenium WebDriver, el flujo de solicitud de un taxi y las opciones disponibles durante el proceso.

Las pruebas verifican el ingreso de direcciones, la selección de la tarifa Comfort, la confirmación del número telefónico, el registro de una tarjeta, el mensaje para el conductor, los requisitos de entrega, la cantidad de helados y la visualización de los modales e información del conductor.

## Tecnologías y técnicas utilizadas

- **Python:** lenguaje utilizado para implementar las pruebas y organizar los datos.
- **Selenium WebDriver:** automatiza la interacción con la aplicación en el navegador Chrome.
- **pytest:** framework utilizado para descubrir y ejecutar los casos de prueba, así como para comprobar sus resultados mediante aserciones.
- **Page Object Model (POM):** la clase `UrbanRoutesPage` centraliza los localizadores y las acciones de interacción con la página.
- **Localizadores de Selenium:** se utilizan estrategias como `By.ID`, `By.CLASS_NAME` y `By.CSS_SELECTOR` para identificar elementos del DOM.
- **Esperas explícitas:** `WebDriverWait` y `expected_conditions` permiten esperar a que los elementos estén visibles antes de interactuar con ellos.
- **Validación de elementos:** se comprueban valores de campos, estados de checkbox y visibilidad de elementos con métodos como `is_selected()` e `is_displayed()`.
- **Registro de rendimiento de Chrome:** se habilita `goog:loggingPrefs` para consultar los registros de Chrome y recuperar el código de confirmación telefónica mediante `retrieve_phone_code()`.

## Estructura del proyecto

```text
.
├── main.py       # Page Object y casos de prueba automatizados
├── data.py       # URL y datos utilizados durante las pruebas
└── README.md     # Documentación del proyecto
```

### `main.py`

Contiene la función `retrieve_phone_code()`, la clase `UrbanRoutesPage` con los localizadores y métodos de interacción, y la clase `TestUrbanRoutes` con los casos de prueba. El navegador se inicializa una vez para la clase y se cierra al finalizar mediante `teardown_class()`.

### `data.py`

Centraliza la URL de Urban Routes y los datos de prueba, como las direcciones de origen y destino, el número telefónico, los datos de la tarjeta y el mensaje para el conductor. Esto permite modificar los datos sin tener que cambiar la lógica de las pruebas.

## Requisitos

- Python 3 instalado.
- Google Chrome instalado.
- Selenium y pytest instalados.
- Acceso a la URL de Urban Routes definida en `data.py`.

Selenium Manager, incluido en las versiones actuales de Selenium, puede gestionar automáticamente el controlador de Chrome. Si el entorno no permite esa gestión, será necesario contar con un ChromeDriver compatible con la versión instalada de Chrome.

## Instalación

Desde el directorio raíz del proyecto, instala las dependencias:

```bash
python -m pip install selenium pytest
```

## Ejecución de las pruebas

Desde el directorio raíz, ejecuta:

```bash
python -m pytest main.py -v
```

pytest ejecutará los métodos cuyo nombre comienza con `test_` dentro de `TestUrbanRoutes`. Al finalizar, mostrará el resultado de cada prueba y el resumen de la ejecución.

## Consideraciones

- Ejecuta la suite completa en una sesión normal, sin paralelizar los casos: las pruebas comparten una misma instancia de Chrome y el estado de la aplicación.
- La primera prueba abre la URL definida en `data.py`; las siguientes continúan trabajando sobre la misma sesión y el mismo flujo de la aplicación. Ejecutar un caso aislado puede requerir preparar previamente ese estado.
- El código de confirmación telefónica se recupera de los registros de rendimiento de Chrome. Por eso, no se debe quitar la configuración `goog:loggingPrefs` de `setup_class()`.
- La URL y los valores de `data.py` corresponden al entorno de pruebas. Actualízalos cuando cambie el entorno o los datos de prueba. No incluyas datos personales ni información de pago reales en el repositorio.
