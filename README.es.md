# Design UI UX — AI Agent Skill for HTML + Tailwind Prototypes

[English](README.en.md) | [简体中文](README.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | Español | [Français](README.fr.md) | [Deutsch](README.de.md)

Una skill de diseño UI/UX para asistentes de programación. Elige una referencia y un estilo para convertir tus requisitos en un prototipo HTML + Tailwind que puedes abrir en el navegador.

[Tutoriales de Flutter de Cat](https://ducafecat.com/)

[Paquetes de Flutter](https://flutter.ducafecat.com/)

## Skills

| Skill | Descripción |
| --- | --- |
| design-ui-ux | Crear prototipos de interfaz |
| design-styles | Anotar diseños y documentar estilos y componentes |

## Instalación

Ejecuta este comando desde la carpeta del proyecto:

```bash
npx skills add ducafecat/design-ui-ux
```

## Cómo usarlo

### 1. Busca referencias de diseño

Describe qué quieres crear, quién lo usará y qué pantallas necesitas. Si tienes un documento de requisitos del producto (PRD), incluye su ruta.

```text
$design-ui-ux Diseña una interfaz móvil para la aplicación Xiaohongshu

Referencia
docs/prd.md
```

![Resultados de la búsqueda de referencias](images/1795618228981.png)

![Vista previa de las referencias](images/1796079323447.png)

### 2. Elige una dirección de diseño

Abre `design/preview.html`

![Selección de la dirección de diseño](images/1796079456735.png)

Elige una referencia que te guste. Si ninguna encaja, pide más opciones.

Instrucción

```text
1
```

### 3. Elige un estilo visual

![Estilos visuales](images/1796079615482.png)

En este ejemplo, pedí una pantalla de inicio para cada estilo para poder compararlas en paralelo.

Instrucción

```text
Crea una pantalla de inicio para cada opción del 1 al 15 y muéstralas en paralelo
```

![Comparación de las pantallas de inicio](images/1796079669170.png)

Abre `design/homepage-comparison.html`

![Comparación de estilos de la pantalla de inicio de Explorar](images/1796079761356.png)

Elige el estilo que prefieras.

Instrucción

```text
2
```

![Selección de la paleta de colores](images/1796080505795.png)

Instrucción

```text
5
```

### 4. Crea el prototipo

Elige las animaciones de interacción.

![Opciones de animación de interacción](images/1796080629993.png)

Instrucción

```text
Crea el prototipo directamente con los ajustes recomendados
```

![Creación del prototipo](images/1796080673142.png)

Abre `design/index.html`

![Prototipo](images/1796080739909.png)

### 5. Exporta la documentación de diseño

Instrucción

```text
$design-styles
```

Archivos generados

| Archivo | Descripción |
| --- | --- |
| `design/screen.html` | Vista conjunta de las pantallas con anotaciones |
| `design-styles/annotation-notes.md` | Notas de diseño |
| `design-styles/style-spec.html` | Colores, tipografías, radios de esquina, espaciados y bordes |
| `design-styles/component-spec.html` | Botones, textos, campos de entrada, formularios y tarjetas |

Vista conjunta de las pantallas

Abre `design/screen.html`

![Vista conjunta de las pantallas](images/1796081243506.png)

Guía de estilos

Abre `design-styles/style-spec.html`

![Guía de estilos](images/1796081277034.png)

Documentación de componentes

Abre `design-styles/component-spec.html`

![Documentación de componentes](images/1796081299324.png)

## Requisitos

- La instalación requiere Node.js 22.20 o posterior y npm / npx. Las páginas HTML generadas no requieren Node.js.
- La búsqueda local de datos requiere Python 3, sin paquetes de terceros. Sin Python puedes crear páginas siguiendo las pautas de diseño, pero no utilizar la búsqueda local.
- Para buscar referencias y revisar páginas necesitas un navegador con capturas de pantalla y vista previa de HTML local. Ego Lite es la opción predeterminada y requiere configurar por separado la habilidad `ego-browser`. También puedes usar otro navegador según las instrucciones de la habilidad.
- Tailwind debe compilarse durante el desarrollo. Compílalo antes de la entrega para que el HTML final pueda abrirse sin Node.js, CDN ni compilación en tiempo de ejecución.

## Comentarios y licencia

Lee [CONTRIBUTING.md](CONTRIBUTING.md) antes de proponer mejoras. Consulta [CHANGELOG.md](CHANGELOG.md) para el historial y [SECURITY.md](SECURITY.md) para problemas sensibles. Informa de errores reproducibles en [GitHub Issues](https://github.com/ducafecat/design-ui-ux/issues).

Este proyecto se distribuye bajo la [licencia MIT](LICENSE). El código, los datos, las fuentes, las imágenes y otros recursos de terceros conservan sus respectivas licencias. Consulta [NOTICE.md](NOTICE.md) para los créditos y las fuentes.
