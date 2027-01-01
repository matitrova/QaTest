# QaTest — Portfolio de QA Automation

[![Tests](https://github.com/matitrova/QaTest/actions/workflows/tests.yml/badge.svg)](https://github.com/matitrova/QaTest/actions/workflows/tests.yml)

Automatización de pruebas con **Python, Pytest y Playwright**, sobre interfaces web y
APIs REST. **864 casos de prueba** organizados con el patrón **Page Object Model**, que
corren en integración continua con **GitHub Actions** en cada push.

Incluye automatización sobre **ISPBoss**, un sistema real de gestión y facturación para
proveedores de internet en el que trabajé cuatro años como responsable de calidad.

## Qué cubre

| Suite | Sobre qué | Tests | Tipo |
|---|---|---|---|
| [`IspbossTest`](IspbossTest) | ISPBoss, sistema real (entorno beta) | 3 | UI · E2E |
| [`DesafiosPlaywright`](DesafiosPlaywright) | the-internet.herokuapp.com | 474 | UI |
| [`UiTestingPlaygroundTest`](UiTestingPlaygroundTest) | uitestingplayground.com | 155 | UI |
| [`TestX`](TestX) | SauceDemo (e-commerce) | 45 | UI |
| [`ReqResTest`](ReqResTest) | API de ReqRes | 36 | API |
| [`RestfulBookerTest`](RestfulBookerTest) | API de Restful Booker, con autenticación | 32 | API |
| [`ApiTest`](ApiTest) | API de JSONPlaceholder | 87 | API |
| [`postman/`](postman) | API de Restful Booker, en Postman + Newman | 22 | API |
| [`practica/`](practica) | Ejercicios de Python y repaso de Playwright | 10 | Práctica |

## Tecnologías

- **Python 3.12+**
- **Playwright** — automatización de navegador
- **Pytest** — framework de testing, con fixtures en `conftest.py` y `parametrize`
- **Requests** — testing de APIs REST
- **Postman + Newman** — colecciones de API corriendo en integración continua
- **GitHub Actions** — integración continua

---

## ISPBoss — Alta de Abonado (E2E)

Automatización del flujo completo de alta de un abonado en un sistema real de gestión
de ISPs (ASP.NET WebForms). Los datos de prueba viven en JSON aparte y las
credenciales se leen de variables de entorno: no hay ninguna escrita en el código.

**Cubre:**
- Login con credenciales reales
- Navegación por menú con submenús anidados
- Paso 1: Domicilio de Instalación (Select2, autocompletado de Zona)
- Paso 2: Datos Personales (validaciones de DNI, Cód. Área, email)
- Paso 3: Datos de Facturación (Forma de Pago)
- Paso 4: Confirmación

**Desafíos técnicos resueltos:**
- Select2 (desplegables avanzados) con manejo de ambigüedad
- Autocompletado con evento blur (ISPBoss calcula la Zona cuando el campo pierde el foco)
- Race conditions en modo headless → solución con `wait_for()` y `expect()`
- IDs largos de ASP.NET y selectores con atributo `name`

Esta suite **no corre en la integración continua**: necesita credenciales del entorno
beta de ISPBoss, que no pertenecen a este repositorio.

```bash
export ISPBOSS_USER=...  ISPBOSS_PASS=...
python3 -m pytest IspbossTest -v
```

---

## Desafíos de Playwright — carga dinámica, upload, diálogos JS, checkboxes, dropdown, ventanas, hovers, slider, drag and drop, add/remove elements, basic auth, tablas, inputs numéricos, teclas, menú contextual, mensajes de notificación, códigos de status HTTP, elementos que aparecen y desaparecen, contenido que cambia de posición, recuperar contraseña, anuncio de entrada, imágenes rotas, intención de salida, menú flotante, scroll infinito, un link cuya URL relativa redirige a otra página, un DOM enorme anidado 50 niveles de profundidad, un formulario de login con sesión real de servidor y controles que se habilitan o eliminan de forma asíncrona, y una página con tres botones cuyo id y texto se regeneran al azar en cada carga, una tabla sin ningún atributo para ubicar filas o columnas y un canvas que, a diferencia de todo lo demás en esa página, sí tiene un id fijo, un párrafo donde el sitio introduce un típo al azar en cada carga, una página que promete contenido "estático" bajo un parámetro de URL pero sólo cumple esa promesa a medias, y una página que pide la ubicación del navegador y la muestra tal cual la entrega el contexto, y un chat en tiempo real por WebSocket con salas separadas por parámetro de URL donde unirse y mandar mensajes quedan bloqueados hasta que el socket conecta y hasta que se puso un nombre, y una página con dos campos que no se pueden editar por dos mecanismos HTML distintos más un tercero que alterna entre los dos estados, y una página que ofrece una lista pública de archivos para descargar que cualquier visitante puede alterar subiendo los suyos, y una página con dos framesets anidados en dos niveles donde encadenar mal el `frame_locator` no encuentra nada, y una página que tira a la basura y vuelve a armar su lista cada vez que se aprieta un botón, para demostrar cuándo una referencia a un elemento queda obsoleta y cuándo no, y una página con dos grupos de radio buttons donde uno arranca con una opción ya marcada por el propio servidor, una opción del segundo grupo viene deshabilitada de antemano y un script sincroniza a mano el atributo HTML `checked` de todo el grupo cada vez que se tilda una opción distinta, y un login en dos pasos donde el segundo paso pide un código de un solo uso que el propio sitio expone en el HTML en vez de mandarlo por SMS, y un dropdown que no es un `<select>` sino `div`s con roles ARIA, con una opción marcada `aria-disabled` que Playwright respeta igual que a un control disabled nativo, y un menú de jQuery UI con un item marcado como deshabilitado cuyo submenú nunca se abre al pasarle el mouse, a diferencia de su gemelo habilitado, que además anida un tercer nivel con links reales a archivos para descargar, y un diálogo nativo `<dialog>` con una versión modal que deja inerte al resto de la página y otra no modal que no, y una página de A/B testing que depende de un experimento de Optimizely discontinuado hace años pero cuyo script sigue corriendo y dividiendo visitantes de verdad, y un `<select multiple>` cuyo atributo HTML `selected` no se actualiza solo: lo sincroniza a mano el propio listener de "change" de la página, un paso por detrás de la propiedad real del DOM, un gráfico SVG con barras y un círculo clickeables donde seleccionar una barra desmarca a las otras y el círculo alterna de color de forma independiente, y dos custom elements con shadow root abierto donde el `<p>` que envuelve el `<slot>` no contiene, en el árbol liviano, el texto que el navegador termina pintando ahí, y una página de autenticación HTTP Digest que muestra el mismo mensaje y usa las mismas credenciales que la de Basic Auth pero falla de dos formas distintas según falte la credencial o esté mal, y un campo de autocompletado que espera 300ms después de que el usuario deja de tipear antes de pedirle sugerencias a un servidor que además se toma su propio tiempo en responder, y cuya función de resaltado por teclado da la vuelta distinto según la dirección en la que se la recorra, y un formulario de alta de cuenta donde el navegador aplica sus propias reglas de validación antes de mandar nada y el servidor repite solo una parte de ellas, con un único usuario ya tomado que el backend rechaza sin importar mayúsculas aunque el propio formulario nunca deje probarlo con una variante real, y tres botones que apilan mensajes flotantes en la esquina superior derecha con un contador global compartido entre los tres tipos, que solo se cierran solos si la duración configurada es mayor a cero, y una página con cinco inputs nativos de fecha y hora cuyo resumen en texto respeta siempre el orden del DOM y no el orden en que se los llenó, más un calendario propio hecho en JavaScript sobre un campo de solo lectura que arranca la semana en lunes y vuelve a marcar el día elegido cada vez que se dibuja de nuevo la grilla, incluso después de navegar a otro mes y volver, y una página con dos fuentes de idioma independientes entre sí: un saludo que el servidor elige mirando el header `Accept-Language` del navegador (o un parámetro de URL que lo pisa aparte) y una fecha, un número y un precio fijos que el propio navegador formatea con `Intl` según su locale y su zona horaria, sin ningún viaje al servidor, y una página con ocho problemas de accesibilidad puestos a propósito -- una imagen sin `alt`, un input y un `select` sin label asociado, un botón y un link que solo tienen un ícono y ningún nombre accesible, un texto gris claro de bajo contraste, un rol ARIA mal escrito y un heading que se saltea dos niveles -- documentados en una tabla por su propio `axe rule`, con una versión `?fixed=true` que los resuelve a todos uno por uno, y una página con una tabla de cinco permisos del navegador donde otorgarle el contexto de Playwright uno solo no deja al resto en el estado neutral de "todavía no se decidió" sino que los niega a todos explícitamente, y donde copiar al portapapeles funciona sin el permiso de lectura mientras que pegar sin él falla y deja ese mismo permiso en denegado como efecto colateral, y una página de ruteo en el cliente con tres vistas que cambian sin ninguna navegación real de por medio, con un link que no hace nada si ya está activo, con atrás y adelante del navegador reconstruyendo la vista a través de ese mismo mecanismo, y con una barra final opcional en el regex que decide la vista que el servidor jamás llega a ejercitar porque devuelve 404 antes de que corra ningún script, y una lista virtualizada de 10.000 items donde en cualquier momento el DOM solo tiene renderizadas las filas visibles más un pequeño margen, así que buscar un item lejano no encuentra nada hasta scrollear cerca de él, y una página con cinco botones pensados para generarle al test señales que solo se detectan desde afuera del DOM -- un `fetch()` real, una respuesta 500 que la página logea igual porque `fetch()` nunca rechaza su promesa por un status de error, logs de consola, un error asíncrono que ningún try/catch alrededor del click llega a atrapar, y una violación de `Content-Security-Policy` que por venir en modo Report-Only solo se reporta sin bloquear nada, y una página con una lista arrastrable, un área de swipe y un botón de mantener presionado que no usan mouse events ni HTML5 drag and drop sino los eventos `pointerdown`/`pointermove`/`pointerup` unificados (el mismo mecanismo para mouse, lápiz y touch), donde el swipe descarta cualquier desplazamiento de menos de 50px sin importar la dirección y el botón distingue una presión corta de una sostenida 800ms con un `setTimeout` que el propio `pointerup` cancela si llega antes de tiempo, y una página cuyo propio `<body onload>` lanza una excepción real apenas termina de cargar, antes de que ningún test llegue a hacer nada con ella, para demostrar que un listener de errores puesto después de navegar llega sistemáticamente tarde, y una página con tres rutas que se linkean en anillo entre sí pero nunca a sí mismas, donde el HTML fuente anida la miga de pan dentro de un `<p>` que el propio navegador separa en hermanos por las reglas de parseo de HTML5, y donde pedirle una barra final o un subdirectorio que no existe devuelve siempre el mismo 404 de 18 bytes, sin ningún rastro del layout real del sitio, y un canvas HTML donde todo lo dibujado vive fuera del DOM -- clickear reporta una coordenada corrida un píxel por el borde del propio elemento, tipear no deja ningún rastro visible hasta que se presiona Enter, un click intermedio no borra el texto pendiente, y las teclas sin nombre de un solo caracter (Shift, flechas, Escape) se ignoran por completo mientras que la barra espaciadora sí cuenta como texto, y una versión de la descarga de archivos protegida con el mismo HTTP Basic Auth que la página de autenticación básica, donde entrar sin credenciales o con una incorrecta devuelve 401 pero una vez adentro la descarga en sí no vuelve a pedir nada porque reusa las credenciales ya puestas en el contexto del navegador, y una página que manda actualizaciones por Server-Sent Events con un `EventSource` real, donde pedir una cantidad fuera del rango 1-10 por la URL no se rechaza sino que el servidor la recorta al límite más cercano, y un valor no numérico en esos mismos parámetros ni siquiera llega a pedírsele al servidor porque el propio script del cliente lo filtra antes de abrir la conexión, así que el resultado visible es el default del servidor (5 actualizaciones) y no el que da pegarle directo al endpoint con ese mismo valor roto (1 actualización), y una página que habla con el servidor por un WebSocket real donde el mensaje de bienvenida comparte la misma clase CSS que el eco de cualquier mensaje propio, un mensaje de más de mil caracteres cierra la conexión con un código distinto al de llegar a cien mensajes en la misma conexión, y reconectar después de cualquiera de los dos cierres borra por completo el historial de la conexión anterior, y una página con tres formas de descargar un archivo armadas en el propio navegador -- un Blob local, un fetch que arma el nombre a mano desde el header `Content-Disposition` de la respuesta y un link con un `data:` URL fijo en el HTML -- más otra que depende de cómo el servidor manda ese mismo header: `inline` en vez de `attachment` no dispara ninguna descarga sino que navega y abre el archivo en la pestaña, un nombre `filename*` con acentos gana por sobre su propio fallback ASCII en `filename`, los espacios de un nombre llegan intactos, y una respuesta sin ningún nombre hace que el navegador invente uno con el último segmento de la URL más la extensión que infiere del `Content-Type`, y una tarjeta que el servidor dibuja siempre igual para la misma URL donde cinco parámetros de la propia página activan cada uno un cambio visual distinto -- posición y color de un botón, tamaño de letra, un logo oculto y un título con un típo --, verificados leyendo el `style` real de cada elemento en vez de comparar capturas de pantalla, y donde pedir un valor fuera de rango no se rechaza sino que se recorta al límite más cercano, y una página que llama a una API configurable en delay, cantidad de fallos y status de error, donde los reintentos los hace el propio cliente -- hasta 3, 1 segundo real aparte cada uno -- así que agotarlos o tener éxito a mitad de camino depende de pedirle más fallos que reintentos disponibles o menos, y donde destildar el checkbox de reintentos hace que un solo fallo alcance para rendirse, y una página con shadow roots anidados dos niveles de profundidad que un único locator CSS atraviesa sin nombrar ningún host intermedio, un shadow root cerrado que para los selectores de Playwright queda tan afuera de alcance como para cualquier script de la propia página, slots con dos nodos proyectados desde el DOM liviano y un tercero sin nada asignado que se queda con su contenido por default, y un custom element form-associated que valida su propio estado vía `ElementInternals` dentro de un formulario real con `novalidate`, y una página que dispara al cargar un `$.get()` suelto hacia un endpoint que promete tardar 30 segundos en responder, sin que nadie espere esa promesa ni la página tenga ningún elemento que dependa de su resultado, y una página con tres iframes que no se automatizan igual que uno común: uno sandboxeado sin `allow-same-origin` donde el propio sitio confirma que no puede leer su `contentDocument` pero sí se comunica con él por `postMessage` en los dos sentidos, uno `srcdoc` sin ninguna URL propia porque todo su HTML vive en ese atributo, y un tercero que ni siquiera es hijo de `<body>` sino que lo inyecta en JavaScript el shadow root abierto de un custom element, al que Playwright llega con un `frame_locator` apuntado directo a su id -- sin nombrar el host ni su shadow root en el camino -- porque su motor de selectores atraviesa shadow roots abiertos solo, algo que `querySelector()` del propio navegador no hace, con los tres mandando al mismo `#message-log` compartido, donde el mensaje que llega después pisa por completo al anterior en vez de acumularse, y una página puramente de navegación con dos links hacia Nested Frames y el editor WYSIWYG, donde el segundo apunta a una URL distinta de la de su página gemela que sirve el mismo contenido

Suite sobre the-internet.herokuapp.com enfocada en problemas clásicos de automatización de UI.

**Cubre:**
- Carga dinámica con elemento oculto (`display:none`) vs. elemento que directamente no existe en el DOM hasta terminar la carga — dos formas distintas de la misma espera, cada una necesita su propio manejo
- Espera explícita con `expect().to_be_visible(timeout=...)` en vez de un `sleep()` a ciegas
- Upload de archivos con `set_input_files()` y verificación del nombre subido
- Diálogos nativos del navegador (`alert`, `confirm`, `prompt`) aceptados, cancelados y con texto ingresado
- Checkboxes sin `id` propio, ubicados por posición dentro de su contenedor con `.nth()`, y toggle con `.check()` / `.uncheck()`
- Dropdown (`<select>`) con `.select_option(value=...)`, incluyendo que la opción inicial es un placeholder disabled, no una opción real
- Apertura de pestañas nuevas (`target="_blank"`) y verificación de que la pestaña original no se ve afectada
- Hover sobre una de tres figuras iguales, verificando que solo se muestra la información de la que tiene el mouse encima, no las otras dos
- Slider horizontal (`<input type="range">`) movido con flechas del teclado, verificando que respeta el `step` de 0.5 y no se pasa de los límites `min`/`max`
- Drag and drop entre dos columnas que intercambian su contenido, verificando el resultado del intercambio y que arrastrar dos veces vuelve al estado original
- Agregar y quitar elementos dinámicamente, verificando que el contador de botones sube y baja de a uno y que la lista puede volver a quedar vacía
- HTTP Basic Auth: acceso con credenciales correctas por navegador, y verificación por API de que sin credenciales o con credenciales incorrectas la respuesta es 401
- Tablas ordenables: dos tablas con los mismos datos, una sin ningún atributo para
  agrupar filas o columnas y otra con clases en cada celda, ordenadas por columna de
  texto (apellido) y por columna numérica con formato de moneda (`$100.00`), en ambos
  sentidos
- Input numérico (`<input type="number">`) sin ningún atributo `min`/`max`/`step`:
  qué caracteres acepta y cuáles descarta el propio navegador al tipear, y cómo
  responde a las flechas del teclado sin ningún piso ni techo que lo frene
- Teclas presionadas sobre un input, verificando el nombre que devuelve cada una
  (letra, dígito, espacio, Escape, Backspace, flecha) y que Enter no se comporta
  como las demás
- Menú contextual: clic derecho sobre un cuadro dispara un `window.alert` nativo,
  verificando el mensaje exacto y que un clic izquierdo sobre el mismo cuadro no
  dispara nada
- Mensajes de notificación: cada visita a la página elige al azar uno de dos mensajes
  ("éxito" o "error"), verificando que el mensaje mostrado sea uno de los dos conocidos,
  que ambos usen exactamente la misma clase CSS (no hay forma de distinguirlos por
  estilo) y que el botón de cierre oculte el mensaje
- Códigos de status HTTP (200, 301, 404, 500): que el status real de la respuesta
  coincida con el texto que la propia página imprime en su body, que la página
  principal linkee a los cuatro, y un caso aparte para el 301 que confirma que la
  navegación no termina en ninguna otra URL
- Elementos que aparecen y desaparecen: un menú de navegación donde cuatro items
  están siempre presentes y en el mismo orden, y un quinto ("Gallery") que el
  servidor decide al azar si incluir o no en cada carga, verificando ambos
  estados y que, cuando aparece, siempre queda último
- Contenido que cambia de posición: una lista de cinco líneas de texto donde
  una de ellas ("Important Information You're Looking For") aparece en una
  posición distinta en cada carga de la página, verificando que las cinco
  líneas siguen siendo las mismas (sin importar el orden), que la posición de
  esa línea varía entre recargas y que no existe ningún elemento individual
  para ubicarla por locator, solo texto plano dentro de un contenedor común
- Recuperar contraseña: el formulario de `/forgot_password` responde
  **200** y redirige a `/email_sent` con cualquier input -- un email con
  formato válido, un campo vacío y un texto sin forma de email dan
  exactamente el mismo resultado, lo que confirma que el servidor nunca
  valida el contenido del campo (ver nota en "Mejoras sobre lo existente":
  este formulario devolvía 500 con cualquier input hasta que el sitio lo
  arregló)
- Anuncio de entrada (`/entry_ad`): un modal que aparece 500ms después de
  cargar la página, se cierra al tocar el fondo o el botón "Close" pero no al
  tocar su propio contenido, y queda cerrado para el resto de la sesión --
  una nueva visita a la página ni siquiera recibe el script que lo muestra.
  El sitio promete "to re-enable it, click here", pero ese link nunca
  reactiva nada
- Imágenes rotas (`/broken_images`): de tres `<img>` en la página, dos
  apuntan a rutas que no existen (404) y una carga bien, verificando cada
  una por separado con el status real de la respuesta y con
  `naturalWidth`/`naturalHeight` del elemento
- Intención de salida (`/exit_intent`): un modal que aparece cuando el mouse
  sale del viewport por el borde superior (y no por moverse dentro de la
  página, ni por salir por abajo o los costados), que un click dentro del
  modal no lo cierra pero un click en su botón "Close" sí, y que una vez
  mostrado no vuelve a dispararse dentro de la misma carga de página aunque
  el mouse vuelva a salir por arriba
- Scroll infinito (`/infinite_scroll`): la página carga al menos un párrafo
  sin que haga falta scrollear, y cada scroll hasta el fondo del documento
  agrega exactamente un párrafo más, mientras que un scroll que no llega al
  fondo no agrega nada
- Menú flotante (`/floating_menu`): un menú que arranca en una posición fija
  dentro del documento y, al hacer scroll, se recalcula para quedar pegado
  cerca del borde superior del viewport en vez de desplazarse fuera de
  vista, verificando tanto la posición resultante tras un scroll largo como
  que vuelve exactamente a su posición original al volver arriba, y que los
  links del menú siguen siendo clickeables mientras está "flotando"
- Redirector (`/redirector`): un link cuyo `href` es la URL relativa
  `redirect`, sin barra inicial -- verificando contra la API real que esa
  URL relativa resuelve contra la raíz del sitio (`/redirect`, un 302 con
  header `Location` hacia `/status_codes`) y no contra la carpeta que
  sugiere el nombre de la página (`/redirector/redirect`, que da 404), y
  que un click en el navegador efectivamente termina en `/status_codes`
- Formulario de login (`/login`): credenciales correctas redirigen a
  `/secure` con un mensaje de éxito y el botón de logout visible; usuario
  inválido y contraseña inválida muestran cada uno su propio mensaje de
  error puntual sin redirigir, y cuando los dos están mal el servidor
  informa solo el del usuario, nunca los dos juntos; logout termina la
  sesión y vuelve a `/login`; y entrar directo a `/secure` sin haber
  iniciado sesión en ese mismo browser context redirige a `/login` en vez
  de mostrar la página
- Controles dinámicos (`/dynamic_controls`): un checkbox que un botón
  elimina del DOM y luego reinserta, y un input que otro botón habilita y
  deshabilita, ambos con un delay real de 3 segundos simulado con
  `setTimeout`, verificando que el checkbox desaparece y reaparece del todo
  (no se oculta con CSS), que el input pasa de no poder tipearse a poder
  hacerlo y viceversa, que el botón queda deshabilitado mientras dura el
  delay -- bloqueando un segundo click en vez de ignorarlo en silencio -- y
  que cada mensaje de resultado ("It's gone!", "It's back!", "It's
  enabled!", "It's disabled!") reemplaza al anterior en vez de acumularse
- Típos (`/typos`): un párrafo cuyo texto incluye, al azar en cada carga,
  un error de tipeo real (un apóstrofo reemplazado por una coma en
  "won't" → "won,t"), verificando que el párrafo fijo de arriba y el
  título nunca cambian, que el texto variable es siempre una de las dos
  variantes conocidas, que ambas aparecen de verdad en varias recargas (no
  solo que "no falla" con una sola), que ninguna otra variante aparece, y
  que la diferencia entre las dos es exactamente un carácter en una
  posición fija, no una palabra distinta
- Contenido dinámico (`/dynamic_content`): tres filas de imagen + texto que
  se eligen al azar en cada carga, verificando que al menos una fila
  cambia entre dos recargas consecutivas sin el parámetro `?with_content=static`,
  que la página siempre muestra exactamente tres filas (con o sin ese
  parámetro) y, agregando el parámetro, que las dos primeras filas quedan
  fijas mientras la tercera sigue siendo aleatoria -- la propia página
  promete hacer estático "some of the content", no todo
- Geolocalización (`/geolocation`): un botón dispara
  `navigator.geolocation.getCurrentPosition()` y la página muestra la
  latitud, la longitud y un link a Google Maps con esas mismas
  coordenadas, probado con dos ubicaciones simuladas distintas
  (parametrizado) para confirmar que lo que se muestra es la posición que
  el contexto del navegador entrega, no un valor fijo
- Inputs de solo lectura (`/readonly`): un campo editable por default, uno
  siempre de solo lectura (`readonly`) y uno deshabilitado (`disabled`) --
  el propio label de la página aclara que no son lo mismo --, verificando
  que ninguno de los dos últimos acepta texto pero que solo el `disabled`
  queda además inhabilitado para recibir foco. Un checkbox agrega y quita
  el atributo `readonly` del primer campo de forma dinámica, pisando su
  valor con un texto fijo cada vez que lo vuelve de solo lectura, sin
  afectar a los otros dos
- Radio Buttons (`/radio_buttons`): dos grupos de radio buttons (color y
  deporte) donde, a diferencia de la mayoría de los ejemplos del género, el
  color "Blue" ya viene marcado desde el HTML que sirve el backend y el
  párrafo de resultado lo refleja desde la primera carga -- nada arranca
  "sin nada seleccionado". El deporte "Hockey" trae el atributo `disabled`
  de antemano, y "Tennis" es el único radio del grupo sin `id` propio ni
  `<label>` que lo envuelva, así que se ubica por su atributo `value`. El
  test verifica el estado inicial exacto, que tildar un color nuevo
  desmarca al anterior (y viceversa para deporte, de forma independiente),
  que un click sobre Hockey falla con timeout de actionability en vez de
  no hacer nada en silencio, y que ese click fallido no altera ningún otro
  estado ya elegido.
- Menú de jQuery UI (`/jqueryui/menu`): un widget con dos items de primer
  nivel, "Disabled" y "Enabled", visualmente parecidos pero con
  comportamiento opuesto al pasar el mouse — el primero tiene
  `aria-disabled="true"` y su submenú nunca se abre, mientras que el
  segundo sí revela el suyo, que a su vez contiene un tercer nivel
  anidado ("Downloads") que se abre sin cerrar a su padre. Dentro de
  "Downloads" hay tres links a archivos reales en formatos distintos
  (PDF, CSV, Excel), verificados tanto por su `Content-Type` y
  `Content-Disposition: attachment` reales vía API como con una descarga
  de verdad disparada desde el navegador. El otro item del mismo nivel,
  "Back to JQuery UI", no abre nada: es un link real que navega a
  `/jqueryui`, a diferencia de "Downloads" que solo despliega un submenú
  — el test distingue ambos comportamientos en vez de asumir que todo
  item de ese nivel se comporta igual.
- Diálogo nativo (`/dialog`): un `<dialog>` abierto con `showModal()` deja
  inerte al resto del documento mientras está abierto -- un click real sobre
  un campo de la página de atrás (`#page-input`) choca con un timeout de
  actionability en vez de llegar a destino -- mientras que el mismo diálogo
  abierto con `show()` (no modal) deja ese campo perfectamente usable. Dentro
  del modal, confirmar o cancelar vía `<form method="dialog">` cierra el
  diálogo con el valor del botón que se clickeó (`modal.returnValue`) más el
  nombre tipeado si lo hay, mientras que Escape lo cierra con un resultado
  fijo que pisa a los dos, sin importar qué se haya escrito antes. Ese mismo
  Escape no tiene ningún efecto sobre el diálogo no modal: solo cierra el que
  se abrió con `showModal()`.
- Autocomplete (`/autocomplete`): un `<input role="combobox">` que dispara una
  búsqueda al servidor 300ms después de dejar de tipear, que a su vez tarda
  otro medio segundo (configurable por URL) en responder, verificando que las
  sugerencias respetan prefijo sin importar mayúsculas o minúsculas, que
  vaciar el campo cierra la lista en el mismo tick sin pasar por ninguna de
  las dos esperas, que click, flechas y Enter seleccionan igual, que Escape
  cierra sin tocar ni el texto ni la selección previa, y un caso de la
  función de resaltado por teclado que da la vuelta distinto según la
  dirección: flecha abajo desde la última opción vuelve limpio a la primera,
  pero flecha arriba sin ninguna selección previa salta a la anteúltima, no a
  la última.
- Form Validation (`/form_validation`): un formulario de alta de cuenta donde
  el navegador corre su propia validación HTML5 (`required`, `minlength`,
  `pattern`, `type=email`, `type=url`, `min`/`max`) antes de disparar el
  evento de envío, y recién si todo eso pasa manda un `fetch()` a un
  servidor que repite solo una parte de esas reglas. Se verifica que un
  campo inválido (username con mayúsculas o muy corto, email sin forma de
  tal, contraseña corta, URL sin forma de tal, edad fuera de rango, el
  checkbox de términos sin tildar) bloquea el envío por completo -- ningún
  pedido sale hacia el servidor --, y por contraste, que pegándole directo
  al endpoint sin pasar por el formulario, el servidor acepta sin problema
  un username con mayúsculas y de dos caracteres, una edad fuera de rango y
  una URL sin forma de tal, porque nunca las revisa. Los únicos dos
  usuarios que el backend rechaza por "ya tomado" (`tomsmith` y `admin`) lo
  hacen sin importar mayúsculas, un chequeo que el propio formulario nunca
  deja probar con una variante real porque el `pattern` del campo ya la
  bloquea antes de llegar a intentarlo. Mientras la respuesta está en
  vuelo, el botón de envío queda deshabilitado y el resultado muestra
  "Checking...".
- Toasts (`/toasts`): tres botones agregan un mensaje flotante distinto cada
  uno ("Saved successfully", "Something went wrong", "Here is some
  information") a un contenedor fijo en la esquina superior derecha,
  verificando el texto exacto de cada tipo y que el de error usa
  `role="alert"` mientras que éxito e información usan `role="status"` --
  una distinción de accesibilidad real, no solo de color. El contador
  "Toasts shown" es un único acumulador compartido entre los tres tipos, no
  uno por botón: pedir un toast de éxito y después uno de error numera al
  segundo como el #2, no como el primero de su propio tipo, y el test lo
  confirma mezclando dos tipos distintos en la misma secuencia. El campo de
  duración (en milisegundos) se puede precargar desde la URL
  (`?duration=1000`), pero el script que lo lee exige que el valor sea
  puramente numérico antes de pisar el default de 3000 -- un valor roto en
  la URL deja el campo intacto, verificado aparte del caso válido. Con
  duración 0 el toast queda para siempre, porque el script nunca programa su
  propio `setTimeout` cuando la duración no es mayor a cero: solo el botón
  de cierre lo sacan de encima. Con una duración corta (500ms) el mismo
  toast se cierra solo, verificado con `expect().to_be_hidden(timeout=...)`
  en vez de un `wait_for_timeout()` a ciegas que podría quedar corto. Y el
  botón de cierre funciona igual sin importar la duración configurada --
  probado con una duración de un minuto para descartar que el cierre
  "manual" dependa en el fondo del mismo temporizador.
- Date & Time Pickers (`/date_pickers`): cinco inputs nativos (`date`, `time`,
  `datetime-local`, `month`, `week`) que un único párrafo resume en un texto
  del tipo `date: 2026-04-15, time: 14:30`, reconstruido desde cero en cada
  evento `input` recorriendo el `<form>` con `querySelectorAll` -- el orden
  del texto es siempre el orden de los inputs en el DOM, nunca el orden en
  que se los llenó, verificado llenando `time` antes que `date` y
  confirmando que el resultado igual dice `date` primero. El input de fecha
  declara `min`/`max` en su HTML pero no tiene ningún botón de submit que
  los haga cumplir, así que un valor fuera de ese rango se acepta igual. Un
  segundo widget, un calendario armado a mano en JavaScript sobre un campo
  de solo lectura, abre en el mes fijado por `?month=YYYY-MM` en la URL (o
  en el mes real si el parámetro es inválido o falta), arranca la semana en
  lunes en vez de domingo, cierra el calendario y escribe la fecha elegida
  en el campo al clickear un día, y vuelve a marcar ese mismo día con la
  clase `selected` cada vez que se dibuja de nuevo la grilla -- incluso
  después de navegar a otro mes y volver, sin haber clickeado el día una
  segunda vez.
- Large Form (`/large_form`): un formulario largo que mezcla campos con buen
  `id` y `<label for>`, campos ubicables solo por `name` y un input de edad
  sin ninguno de los dos (solo un `<span>` de texto al lado). El `<select>`
  de país arranca en un placeholder vacío igual que el de `/dropdown`, pero
  sin `disabled` en el HTML: nada le impide al usuario volver a elegirlo a
  mano. El slider de experiencia sincroniza un `<span>` con su valor en cada
  `oninput`, pero el botón `type="reset"` no dispara ese evento al revertir
  el control a su valor original -- el slider vuelve a 5, el `<span>` queda
  mostrando el último valor tipeado a mano, dos fuentes que deberían
  coincidir y no coinciden después de resetear. Un envío válido (pasando la
  validación nativa de `type="email"` y de `min`/`max` en el input de edad)
  responde con una tabla de confirmación que repite cada valor mandado, y
  ahí aparecen dos inconsistencias más: los dos campos de selección múltiple
  (`languages[]`, `interests[]`) no agregan ninguna fila cuando no se elige
  ninguna opción -- a diferencia de un campo escalar vacío como `last_name`
  o `country`, que sí aparece en la tabla con el valor vacío --, y cuando sí
  hay opciones elegidas, el servidor las junta siempre en el orden en que
  aparecen en el propio `<select>`/grupo de checkboxes, nunca en el orden en
  que el usuario las fue tildando.
- SPA Routing (`/spa`): tres vistas (Home, About, Contact) que la propia
  página dibuja con JavaScript usando la History API (`pushState` en cada
  click, `popstate` en atrás/adelante), sin ninguna navegación real de por
  medio -- la URL cambia pero el documento nunca se recarga. Un contador
  compartido (`navigations`) suma tanto los clicks como los eventos
  `popstate`, y el handler de click tiene una guarda explícita que compara
  el `href` del link contra `location.pathname` antes de hacer nada: clickear
  el link que ya está activo (por ejemplo Home, recién cargada la página) no
  dispara ningún `pushState` ni suma al contador. Abrir cualquiera de las
  tres URLs directo (`/spa/about`, `/spa/contact`) ya muestra esa vista desde
  la primera carga, sin pasar por Home, porque la misma función que lee la
  URL para el ruteo del cliente corre también al cargar la página.
- Lista virtualizada (`/virtual_list`): un contenedor con scroll donde el
  `<div>` que reserva el espacio mide `10.000 × 30px` de alto (300.000px en
  total, el tamaño de los 10.000 items si existieran todos), pero el propio
  script solo crea las filas dentro del rango visible más un margen de 5
  filas de cada lado, y las borra todas para volver a crear ese mismo rango
  en cada evento de scroll -- buscar el texto de un item lejano da
  `count() == 0` hasta que se scrollea lo bastante cerca, momento en el que
  el nodo pasa a existir con ese mismo texto. El test verifica el estado
  inicial (filas 1 a la que entre en el viewport más el margen), que
  scrollear saca del DOM las filas que quedaron lejos, y que scrollear hasta
  el fondo nunca pasa del item 10.000 aunque la cuenta cruda del margen final
  lo pida.
- Pointer Events (`/pointer_events`): una lista de cuatro items, un área de
  swipe y un botón de mantener presionado, los tres implementados a mano con
  `pointerdown`/`pointermove`/`pointerup` en vez de mouse events clásicos o
  HTML5 drag and drop. La lista reordena sus `<li>` en tiempo real en cada
  `pointermove` comparando la posición del puntero contra el punto medio de
  cada item vecino, así que arrastrar el primero hasta la altura del tercero
  los deja en un orden distinto al que tenían al cargar la página. El área de
  swipe mide la distancia horizontal entre el `pointerdown` y el `pointerup`
  y descarta cualquier desplazamiento menor a 50px como swipe fallido, sin
  importar si fue hacia la izquierda o la derecha, y el mensaje que muestra
  incluye el `pointerType` real del evento (`"mouse"` en este caso, sería
  `"touch"` en un dispositivo táctil). El botón de long press arranca un
  `setTimeout` de 800ms en el `pointerdown`: si el `pointerup` llega antes,
  lo cancela y queda en "short press"; si no, dispara "long press" -- el test
  cubre los dos caminos con la misma acción (mantener el click presionado) y
  solo cambia cuánto tiempo pasa antes de soltar.
- Error de JavaScript en el onload (`/javascript_error`): un
  `<body onload="loadError()">` que lanza una excepción real --
  `document.propertyThatDoesNotExist.xyz` -- apenas termina de cargar la
  página, antes de que ningún test llegue a hacer nada con ella. Se
  verifica que un listener de `page.on("pageerror")` registrado *antes*
  del `goto()` sí la atrapa, con el mensaje exacto; que el mismo listener
  registrado *después* del `goto()` no ve nada, porque el error ya se
  disparó y terminó dentro del propio evento `load` que `goto()` espera
  por default; que la excepción nunca llega como mensaje de
  `page.on("console")` porque no es un `console.error()` sino una
  excepción no atrapada, dos canales distintos de Playwright para dos
  cosas distintas; y que el contenido de la página se ve perfectamente
  bien pese al error, porque el `<body>` ya estaba armado por el HTML
  antes de que el navegador dispare `onload`.
- Recursos lentos (`/slow`): la página en sí no tiene ningún elemento
  interactivo, solo un título y un párrafo que se ven de inmediato, pero
  dispara al cargar un `$.get('/slow_external')` suelto que nadie espera
  -- ni un `await`, ni nada que bloquee el renderizado. El test confirma
  que el contenido real aparece en milisegundos (con un timeout corto, no
  el default de 5s) y que ese GET se dispara de verdad capturando el
  evento `request` de Playwright apenas se navega. Un tercer caso espera
  la respuesta real con un timeout de 35 segundos y confirma que, lejos
  de completar con 200 como da a entender el propio texto de la página,
  el pedido vence siempre con **503**.
- TinyMCE (`/tinymce`): un editor WYSIWYG real (TinyMCE 5) montado dentro
  de un `<iframe title="Rich Text Area">`, con una barra reducida a Undo,
  Redo, Bold, Italic, alineación e indentación. Undo y Redo nacen
  deshabilitados (`aria-disabled="true"`) porque el editor arranca sin
  ningún historial; recién después de la primera edición Undo se habilita
  y revierte al contenido con el que cargó la página (no a texto vacío),
  dejando a su vez habilitado Redo para reaplicar ese mismo cambio.
  Negrita y cursiva no tocan el texto visible: envuelven la selección en
  `<strong>`/`<em>` dentro del HTML real del documento del iframe,
  verificado con `inner_html()` porque `inner_text()` no distinguiría el
  resultado del texto sin formato -- y Bold es un toggle que vuelve al
  HTML original la segunda vez, reflejado en `aria-pressed`, no en una
  clase CSS. Los tres botones de alineación pisan un único `style`
  inline de `text-align` en el `<p>` contenedor en vez de acumularse, y
  aumentar sangría suma `padding-left: 40px` por click mientras que
  disminuirla sin ninguna sangría previa queda deshabilitado -- no es un
  botón que "no haga nada" en silencio.

**Desafíos técnicos resueltos:**
- El timeout default de `expect()` (5000ms) quedaba corto contra la demora simulada del sitio (~5s) y hacía flaky el test — ajustado explícitamente en vez de agrandarlo a ciegas, confirmado corriendo la suite varias veces seguidas.
- Playwright descarta los diálogos JS automáticamente si no hay un listener registrado antes de que aparezcan (a diferencia de Selenium, que permite engancharlos después con `switch_to.alert`) — el handler se registra con `page.once("dialog", ...)` justo antes del click que dispara el diálogo, y con `once` en vez de `on` para no dejarlo pegado y afectar otros tests.
- Los checkboxes de esta página no tienen `id` individual, solo el `<form>` que los contiene — hubo que ubicarlos por posición (`.nth(0)`, `.nth(1)`) en vez de por atributo, y verificar que tildar uno no afecte al otro (son independientes).
- El `<option>` inicial del dropdown tiene `disabled` en el HTML: es un placeholder, no una tercera opción real. El test lo verifica explícitamente (valor `""`) en vez de asumirlo.
- `target="_blank"` no navega la página actual: hay que engancharse a `context.expect_page()` **antes** del click para capturar la pestaña nueva, si el listener se registra después ya es tarde y se pierde la referencia. El `<a>` de esa página además tiene HTML mal formado (una coma suelta entre atributos), así que el link se ubica por rol y texto visible en vez de por `href`.
- El layout de este sitio carga un script de analítica de un dominio externo (Optimizely) ajeno a lo que se prueba; si esa red está lenta o inaccesible, el evento `load` puede colgarse esperándolo. Se aborta ese pedido puntual con `page.route()` para que el test de ventanas dependa solo del sitio bajo prueba.
- Las tres figuras de `/hovers` son visualmente idénticas en el HTML (misma clase `.figure`), así que hubo que ubicarlas por posición con `.nth()` y confirmar, al pasar el mouse por la del medio, que las otras dos siguen ocultas — no alcanza con probar que "una" caption aparece, hay que probar que aparece la correcta y ninguna otra.
- Clickear el slider no lo mueve de a un paso: salta directo al valor que corresponde a la posición del click (clickear cerca del borde derecho lo manda directo al máximo), a diferencia de las flechas del teclado que sí respetan el `step`. El test lo usa a favor: clickear el extremo izquierdo del track deja el valor en el mínimo conocido (0) para arrancar cada caso.
- `page.keyboard.press()` depende del foco global de la página, que en modo headless no siempre queda asentado justo después de un `click()` — a veces la tecla no tenía ningún efecto. Se reemplazó por `locator.press()`, que reenfoca el elemento puntual antes de cada tecla, y quedó estable en corridas repetidas.
- La página de drag and drop no usa una librería como jQuery UI, sino los eventos nativos de HTML5 Drag and Drop (`dragstart`, `dragover`, `drop`) implementados a mano en JavaScript, que además intercambian el `innerHTML` de las columnas en vez de mover los nodos. Un `dispatchEvent` manual de esos eventos suele quedar incompleto (falta simular `dataTransfer` correctamente) y es la razón por la que este caso es históricamente flaky con Selenium; `locator.drag_to()` de Playwright dispara la secuencia completa vía CDP, así que el test verifica el intercambio de contenido en vez de asumir que "no tira error" es suficiente.
- Los botones "Delete" que agrega `/add_remove_elements` son todos idénticos: mismo texto, misma clase, sin `id` ni ningún atributo que los distinga entre sí. No hay forma de verificar "cuál" se eliminó puntualmente, así que el test se apoya en un invariante que sí es verificable: la cantidad total de botones sube y baja de a uno por click. Además, el propio JS de la página elimina siempre `button:first-child` (el primero agregado), no el último — un comportamiento FIFO que contradice la intuición de "deshacer lo último", y que quedó documentado en el código en vez de asumido.
- HTTP Basic Auth es un diálogo nativo del navegador, no un `dialog` de JavaScript como los de `/javascript_alerts`: no hay ningún `page.on("dialog")` que lo capture, y si `page.goto()` navega sin credenciales ya puestas, el test se queda colgado esperando una interacción que Playwright no puede dar. Tampoco alcanza con pasarlas embebidas en la URL (`https://usuario:clave@...`), porque Chromium las ignora en navegación de primer nivel. La solución es extender el fixture `browser_context_args` de `pytest-playwright` para fijar `http_credentials` en el contexto **antes** de crear la página. Para probar el camino negativo (sin credenciales, o con credenciales incorrectas) sin arriesgarse a colgar el navegador, esos dos casos se verifican con `requests` en vez de con `page`, contra el mismo endpoint.
- La tabla ordenable usa el plugin jQuery `tablesorter`, que ordena `$100.00` como texto por default: alfabéticamente, `"$100.00"` queda antes que `"$51.00"` porque compara carácter a carácter (`"1" < "5"`). El test no confía en que el plugin haya interpretado el monto como número: parsea cada celda a `float` y compara ese resultado contra `sorted()`, que es la única forma de confirmar que el orden es numérico y no textual.
- El CSS de la propia página sugiere que el plugin marca la columna ordenada con las clases `tablesorter-headerAsc` / `tablesorter-headerDesc`, pero la versión que corre en producción usa otras: `headerSortDown` para ascendente y `headerSortUp` para descendente. Guiarse por el CSS en vez de inspeccionar el DOM real hubiera hecho fallar el test silenciosamente ni bien se esperara la clase.
- Ni el evento `load` ni `networkidle` garantizan que `tablesorter` ya haya enganchado sus listeners de click: bajo latencia de red, un click podía llegar justo antes de que el plugin terminara de inicializarse y no tenía ningún efecto, sin lanzar ningún error que lo delatara. La solución es esperar explícitamente a que cada `<th>` tenga la clase `header` que el plugin agrega al terminar de inicializarse, antes de clickear.
- El input de `/inputs` no tiene ningún atributo `min`, `max`, `step` ni `pattern`: toda la validación es del propio navegador, por ser `type="number"`. Escribir letras no deja rastro (el valor queda vacío), un `+` suelto sin exponente de por medio se descarta igual que una letra, y un segundo punto decimal se descarta solo pero deja pasar el resto de los caracteres (`"5.5.5"` termina en `"5.55"`, no en un valor vacío). La notación científica (`"1e3"`) y los ceros a la izquierda (`"007"`) quedan tal cual se tipearon: el navegador no los normaliza a menos que algo — un submit, por ejemplo — los interprete como número. Y sin `min`, las flechas de teclado no tienen piso: bajar desde 0 sigue restando y entra en negativos.
- `/key_presses` traduce el `keyCode` de cada tecla con una tabla propia (`keyboardMap`) que no siempre coincide con lo intuitivo: Backspace se muestra como `BACK_SPACE` (con guión bajo) y una flecha se muestra solo como `LEFT`, `RIGHT`, etc., sin la palabra "ARROW". Nada de eso se puede asumir por el nombre de la tecla en Playwright — hubo que confirmar cada texto contra el sitio real antes de escribirlo en una aserción. El caso más interesante fue Enter: el `<input>` vive solo dentro de un `<form>` sin botón de submit, así que el propio navegador dispara ahí el submit implícito del formulario (el comportamiento estándar cuando hay un único campo de texto). Como el form no tiene `action` ni el input tiene `name`, el submit sólo recarga la misma URL sin enviar nada — Enter nunca llega a mostrar "You entered: ENTER" como cualquier otra tecla, sino que recarga la página entera y borra lo que había escrito. El test lo verifica con `page.expect_navigation()` en vez de asumir que Enter es una tecla más.
- `/context_menu` engancha su diálogo al evento `oncontextmenu` del elemento, no a un `onclick`: el disparador es específicamente el botón derecho del mouse. El test no se conforma con probar que el clic derecho abre el diálogo — también verifica que un clic izquierdo sobre el mismo cuadro no dispara nada, para no confundir "cualquier clic" con "el botón derecho puntualmente". Es el mismo mecanismo de `page.once("dialog", ...)` que `javascript_alerts`, pero disparado con `locator.click(button="right")` en vez de un `onclick` común.
- `/notification_message` no tiene forma de pedir "el mensaje de éxito" o "el de error" a demanda: cada visita a la página redirige con uno de los dos elegido al azar por el servidor. Un test no puede afirmar cuál va a aparecer, así que primero verifica solamente que sea uno de los dos conocidos, y para los casos que necesitan un mensaje puntual (el del error, y juntar ambas variantes para comparar su clase) visita la página en un loop hasta encontrarlo, en vez de asumir que aparece a la primera. El mensaje de error además tiene un typo publicado en el sitio real ("unsuccesful", sin la segunda "s"), que el test verifica tal cual está y no con la ortografía correcta. El bug más interesante es que los dos mensajes comparten exactamente la misma clase CSS (`flash notice`), sin ningún atributo que distinga éxito de error — un test que confiara en la clase para saber el resultado de la acción siempre daría el mismo veredicto, sin importar cuál de los dos mensajes se haya mostrado en realidad. El cierre del mensaje tampoco es instantáneo (Foundation le aplica un `fadeOut` de 300ms antes de sacarlo del DOM), así que se verifica con `expect().to_be_hidden()` en vez de comprobar la visibilidad apenas se hace clic.
- `/status_codes/301` responde con el status HTTP 301 de verdad (`response.status`
  lo confirma), pero no trae ningún header `Location` -- se puede confirmar
  inspeccionando la respuesta cruda de la navegación. Un 301 real de un servidor
  siempre viene acompañado de a dónde redirigir; este es un 301 "de mentira" que
  sirve su propio contenido en vez de redirigir a ningún lado. El test no se
  conforma con el status code: confirma también que `page.url` después de la
  navegación sigue siendo la misma URL pedida, porque un navegador real sí
  seguiría un 301 legítimo y terminaría en otra parte. Esto obliga a distinguir
  dos fuentes de verdad independientes para el mismo dato: el status code de la
  respuesta HTTP (`response.status`, lo que ve el navegador) y el texto que el
  body imprime ("This page returned a 301 status code", lo que el servidor dice
  de sí mismo) -- las dos tienen que coincidir, pero son cosas distintas y el
  test las verifica por separado.
- `/disappearing_elements` no oculta "Gallery" con CSS: el servidor decide en
  cada pedido si lo incluye en el HTML, así que cuando no aparece no hay
  ningún `<li>` oculto esperando en el DOM -- no existe. Un test que buscara
  el elemento con `is_hidden()` nunca encontraría nada que afirmar, porque no
  hay nada que mirar. La única forma de probar las dos ramas es recargar en un
  loop hasta verlas ambas, igual que con `/notification_message`, pero acá la
  variable es la *cantidad* de items (4 o 5), no su contenido. Los primeros
  cuatro items (Home, About, Contact Us, Portfolio) están siempre presentes y
  en el mismo orden -- el test lo confirma por separado del quinto, para no
  mezclar "qué es estable" con "qué es aleatorio" en la misma aserción.
- `/shifting_content/list` no tiene ningún `<li>` ni elemento individual por
  línea: las cinco líneas son texto plano separado por `<br><br>` dentro de un
  único `<div>`. Por eso `get_by_text(exact=True)` -- que sí funciona en casos
  parecidos de este mismo sitio, como `/disappearing_elements` -- no encuentra
  nada acá: no existe ningún elemento cuyo texto completo sea exactamente esa
  línea, porque el único elemento que la contiene es el `<div>` entero con las
  cinco líneas juntas (`get_by_text()` sin `exact` sí "encuentra" algo, pero
  devuelve ese mismo `<div>` completo, no la línea puntual). La única forma de
  ubicar la línea es parsear el texto completo del contenedor con
  `inner_text()` y partirlo por salto de línea, que es lo que hace
  `ShiftingContentListPage.lineas()`. El test lo verifica explícitamente
  comprobando que ese locator exacto da `count() == 0`, en vez de asumir que
  "no funciona" sin probarlo.
- `/forgot_password` ya no tiene el bug de servidor que tenía: enviar el
  formulario respondía **500 Internal Server Error** sin importar qué se
  escribiera en el campo de email, y desde algún momento entre esta entrada
  y la anterior el sitio lo arregló -- ahora responde **200** y redirige a
  `/email_sent` con el mismo mensaje fijo para cualquier input (ver la nota
  de esta misma investigación en "Mejoras sobre lo existente"). El propio
  HTML sigue sin ayudar a sospecharlo de entrada: el input es `type="text"`,
  no `type="email"`, así que el navegador no aplica ninguna validación de
  formato antes de mandar el POST -- cualquier string llega igual al
  servidor. Para confirmar que el servidor sigue sin validar nada, el test
  prueba tres casos (`usuario@example.com`, campo vacío y un texto sin forma
  de email) y verifica que los tres dan la misma respuesta: si el servidor
  mirara el contenido del campo, el campo vacío o el texto sin arroba
  deberían fallar antes o distinto que un email con formato válido, y no es
  así.
- `/entry_ad` promete "to re-enable it, click here" en un link que llama a
  `$.post('/entry-ad')` -- con GUION. El único endpoint que el servidor usa
  de verdad para marcar la sesión como "ya cerrado" es `/entry_ad`, con GUION
  BAJO (el mismo que dispara el botón "Close"). El típo hace que el POST de
  "reiniciar" pegue a una ruta que no existe (**404**) y la sesión nunca se
  actualiza: el anuncio queda cerrado para siempre, sin ningún error visible
  para quien hace click. El propio `<a href="">` del link, sin
  `preventDefault()`, dispara además una navegación real del navegador que
  en una corrida real puede cancelar ese POST a mitad de camino -- probar el
  404 clickeando el link es inherentemente flaky, así que ese chequeo se
  hace con `page.request.post()` directo al endpoint, y por separado se
  confirma el síntoma (clickear "reiniciar" y revisitar la página sigue sin
  mostrar el anuncio). Además, el click del body que cierra el anuncio en
  cualquier parte de la página (`$('body').on('click', dismissedAd)`) se
  corta con `e.stopPropagation()` únicamente dentro de la caja del modal, así
  que clickear el texto del anuncio no lo cierra pero clickear su fondo sí.
- `/broken_images` no deja ningún rastro en el DOM de qué imagen rompió y
  cuál no: las tres etiquetas `<img>` son indistinguibles por HTML, y la
  propiedad `complete` del elemento da `True` en las tres apenas el
  navegador termina de intentar cargarlas, se hayan roto o no -- no sirve
  para distinguir una imagen rota de una que cargó bien. La única señal
  confiable es `naturalWidth`/`naturalHeight`: quedan en `0` cuando la
  respuesta no trajo una imagen válida, y reflejan el tamaño real del
  archivo en cualquier otro caso. El test cruza esa señal contra el
  status HTTP real de cada request (dos 404 y un 200) para confirmar que
  ambas fuentes coinciden, en vez de confiar en una sola.
- `/exit_intent` usa la librería `ouibounce`, inicializada con
  `aggressive: true` y `sensitivity` en su valor por default (20px): solo
  cuenta como "salida" un `mouseleave` del `documentElement` con
  `clientY <= 20`, el borde superior puntualmente -- moverse dentro de la
  página, incluso hasta el borde inferior, no dispara ese evento. En
  Playwright no hay forma de que el mouse "salga de verdad" de un
  navegador headless, pero `page.mouse.move()` sí puede posicionarlo en
  coordenadas negativas, y eso alcanza para que Chromium dispare el
  `mouseleave` real con el `clientY` que la librería necesita -- no hizo
  falta simular el evento a mano con `dispatchEvent`. La hipótesis inicial
  sobre `aggressive: true` era que permitía que el modal se repitiera cada
  vez que el mouse volviera a salir por arriba, pero probándolo quedó claro
  que no: esa opción solo hace que la librería ignore la cookie que evitaría
  mostrarlo de nuevo en una **visita futura** a la página. Dentro de la
  misma carga, el propio callback interno que muestra el modal desconecta
  los listeners de `mouseleave`/`mouseenter`/`keydown` apenas se dispara una
  vez, sin excepción -- una segunda salida por arriba en la misma carga no
  reabre nada, y el test que lo asume quedó escrito después de confirmarlo
  contra el sitio real, no antes.
- `/floating_menu` usa la librería `stickyfloat`, que **no** cambia el menú a
  `position: fixed` (lo que el navegador resolvería solo, sin ningún
  JavaScript en cada scroll): el elemento se queda `position: absolute`
  todo el tiempo, y es la propia librería la que, en cada evento de scroll,
  recalcula a mano el `top` inline para que la caja siga pareciendo clavada
  cerca del borde superior. Por eso el test no afirma nada sobre el valor de
  `top` en sí (que crece sin límite junto con el scroll) sino sobre la
  posición resultante en pantalla (`bounding_box()`): sin esta librería, un
  elemento `position: absolute` ubicado a ~99px del tope del documento (la
  posición real hoy; ver la entrada de "Mejoras sobre lo existente" sobre
  por qué no son los 32px que suponía una versión anterior de este test)
  terminaría en `y = 99 - 2000 = -1901` (bien afuera del viewport) después
  de un scroll de 2000px, y que siga apareciendo pegado cerca del borde
  superior -- de forma repetible, siempre a `y≈70px`, cualquiera sea la
  cantidad scrolleada -- es la prueba de que algo lo está reposicionando
  activamente en cada frame.
- `/infinite_scroll` usa la librería `jscroll`, que no agrega contenido ante
  "cualquier" scroll sino solo cuando el scroll deja el final del documento
  lo bastante cerca del borde inferior del viewport -- por eso el contenido
  nuevo no aparece envuelto en `<p>` (no hay ningún `<p>` en toda la página,
  el texto se agrega como texto plano dentro de un `<div class="jscroll-added">`)
  y el test lo ubica por esa clase en vez de por una etiqueta semántica que
  no existe. El primer párrafo se carga solo, sin ningún scroll de por
  medio, y cuánto más contenido aparece así depende de la altura del
  viewport: con uno chico alcanza y sobra un solo párrafo para llenarlo, con
  uno más alto (como el default de 1280x720 de este repo) ya entran dos
  antes de tocar nada. Afirmar un número fijo de párrafos "al cargar" sería
  asumir un viewport puntual que nada garantiza -- el test solo pide que
  haya como mínimo uno, y mide todo lo demás por la diferencia entre el
  conteo de antes y de después de cada scroll, no por un valor absoluto.
  Para confirmar que el umbral importa de verdad, un scroll corto que no
  llega al fondo (`window.scrollTo(0, 50)`) se prueba por separado contra
  uno que sí llega (`document.body.scrollHeight`): solo el segundo agrega
  contenido.
- `/redirector` linkea con `href='redirect'`, una URL relativa sin barra
  inicial. La regla de resolución de URLs relativas no toma el nombre de
  la página actual como si fuera una carpeta: como `/redirector` no
  termina en `/`, su "directorio" es la raíz del sitio, así que el link
  resuelve a `{BASE_URL}/redirect`, no a `{BASE_URL}/redirector/redirect`
  como sugeriría intuitivamente el nombre de la página (esa URL ni
  siquiera existe, devuelve 404). El test lo verifica con `requests`
  contra las dos URLs antes de tocar el navegador, para separar la
  resolución de la URL del comportamiento del click, y después confirma
  con `page.expect_navigation()` que clickear el link real termina en
  `/status_codes`.
- DOM enorme y anidado (`/large`): un elemento sin hermanos envuelto en 50
  `<div>` sin class ni id, uno dentro del otro, que se ubica por id tan
  directo como si estuviera en la raíz del documento. La sección "Siblings"
  resulta no ser tan plana como su nombre sugiere: item-2 e item-3 de cada
  tier sí son hermanos reales entre sí, pero item-1 no es su hermano sino su
  padre, y ese mismo `<div>` se queda abierto hasta contener completo al
  tier siguiente -- el item-1 del tier 1 termina siendo ancestro de los 49
  tiers restantes. Por último, la tabla de la página es una grilla completa
  de 50 filas por 50 columnas (2500 celdas) con un `<thead>` propio, no las
  6 columnas visibles sin hacer scroll horizontal -- contar `tr` sin
  filtrar por `tbody` da 51 filas en vez de 50.
- `/login` mantiene sesión real del lado del servidor (una cookie
  `rack.session`, no un token en `localStorage` ni un router de puro
  cliente): la prueba de que `/secure` está protegida de verdad no es
  afirmar un `expect()` sobre un mensaje en pantalla, sino navegar
  directo a `/secure` en un `page` nuevo, sin haber llamado a `login()`
  antes, y confirmar que el propio servidor redirige a `/login` --
  reproduciendo con curl el mismo POST a `/authenticate` confirmó antes de
  escribir el test que el error de usuario inválido y el de contraseña
  inválida son mensajes de texto distintos (`"Your username is invalid!"`
  vs. `"Your password is invalid!"`), y que mandar los dos mal a la vez
  prioriza siempre el de usuario, sin mezclar ambos mensajes en una sola
  aserción genérica de "hubo un error".
- `/dynamic_controls` no deshabilita el botón con un atributo CSS ni con
  una clase: `disableButton()` hace `$(locator).attr("disabled", true)`
  de forma sincrónica, dentro del mismo handler de click, antes de arrancar
  el `setTimeout` de 3 segundos. Eso significa que un segundo click
  disparado mientras el primero todavía está en el delay nunca llega a
  ejecutar nada -- Playwright rechaza clickear un botón disabled y tira
  timeout de "actionability" en vez de silenciosamente no hacer nada, y el
  test usa ese mismo timeout como la prueba de que el bloqueo es real.
- El checkbox que `toggleCheckboxControls()` reinserta no es el mismo HTML
  que el original: la página arranca con `<div id="checkbox"><input></div>`
  (el id vive en el div contenedor, el input no tiene ninguno), pero al
  agregarlo de nuevo el script inserta
  `<div><input id='checkbox'></div>` -- el id se mudó del div al input. Un
  locator que dependiera de "el input dentro de `#checkbox`" encontraría el
  checkbox inicial pero no el que vuelve tras un ciclo de quitar/agregar.
  La solución es ubicarlo por `#checkbox-example input[type='checkbox']`,
  que no le importa en qué elemento quedó el id en cada estado.
- Los 29 Page Objects de esta suite heredaban de `BasePage` tipado, pero sus
  propios métodos no: parámetros como `indice`, `valor` o `ruta_archivo` sin
  anotar, y métodos que devuelven un `Locator`, un booleano o directamente
  nada sin declararlo. Se tipan los 58 métodos que faltaban en los 25
  archivos que los tenían sin anotar, sin tocar ningún locator ni ninguna
  aserción -- verificado corriendo los 118 tests que no dependen de
  comportamiento ya roto en el sitio real dos veces seguidas antes de
  commitear.
- Challenging DOM (`/challenging_dom`): el id y el texto de sus tres
  botones (`<a>`) se regeneran al azar en cada carga de la página -- ni uno
  ni el otro sirven como locator estable. Lo único que no cambia es el
  orden y la clase CSS de cada botón (plano, `alert`, `success`), que es
  por donde se los ubica, junto con una verificación explícita de que sus
  tres ids cambian al recargar la página (si no cambiaran, el test no
  probaría nada). La tabla no tiene ningún atributo en filas ni celdas
  para agruparlas -- se verifican sus diez filas por posición, con un
  patrón de texto por columna (`parametrize` sobre las seis columnas) en
  vez del contenido literal, que también es aleatorio. El canvas, en
  cambio, sí tiene un id fijo (`#canvas`): un contraste útil con los
  botones y la tabla, que demuestra que no toda la página es dinámica.
- Las cuatro fuentes del pool de casos nuevos (the-internet, UI Testing
  Playground, SauceDemo, ReqRes/Restful Booker) ya están cubiertas por
  completo, así que el refactor del día fue sobre la suite existente: 15
  archivos de test tenían copiada y pegada la misma fixture autouse
  (`bloquear_analitica_externa`, que aborta el script externo de
  Optimizely para que ningún test dependa de esa red) -- varios de sus
  propios comentarios decían literalmente "mismo problema que en
  test_windows.py y otros". Se extrajo una sola vez a un `conftest.py`
  nuevo en la raíz de la suite, que pytest aplica automáticamente a los
  130 tests sin que cada archivo tenga que declararla, y se borró el
  `import pytest` que había quedado sin uso en los 12 archivos donde esa
  fixture era el único lugar que lo usaba. Verificado corriendo los 130
  tests (menos 4 que ya fallaban igual en el código sin tocar, por un
  cambio de comportamiento del sitio real) dos veces seguidas antes de
  commitear.
- El pool original de the-internet.herokuapp.com que vengo siguiendo
  quedó agotado hace unos días, pero el sitio real tiene más páginas de
  las que ese pool listaba (51 contra las ~30 relevadas originalmente) --
  releer el menú completo del sitio en vez de confiar en una lista vieja
  encontró `/typos`, sin cubrir todavía. El HTML real de esa página nunca
  cierra ninguno de sus dos `<p>` ("`<p>...carga.<p>\n  Sometimes...won't.\n</div>`"),
  así que a primera vista el texto variable podría quedar como un nodo de
  texto suelto fuera de cualquier párrafo -- el parser HTML5 del
  navegador autocierra el primer `<p>` apenas encuentra el segundo, y
  autocierra también a este con el `</div>` final, dejando dos párrafos
  reales. El test lo confirma contando los `<p>` del DOM en vez de
  confiar en cómo se ve el HTML fuente, y como la variante con error no
  se puede pedir a demanda, se recolecta recargando en un loop (el mismo
  patrón que `/notification_message`), confirmando ambas variantes por
  separado para no asumir que una es "la normal" y la otra "la
  excepción".
- `/dynamic_content?with_content=static` no congela las tres filas por
  igual: confirmado con varias recargas repetidas contra el sitio real,
  las dos primeras filas (imagen y texto juntos) quedan exactamente
  fijas, pero la tercera sigue devolviendo una combinación al azar en
  cada carga -- el propio enunciado de la página ("make SOME of the
  content static") ya avisa que no es todo, pero no dice cuántas filas
  quedan afuera. Como esa tercera fila es aleatoria, una sola recarga no
  alcanza para probarlo (podría repetirse por casualidad): se recarga en
  un loop hasta encontrar dos valores distintos, el mismo patrón que ya
  usa esta suite en `/shifting_content` para probar aleatoriedad real.
- `navigator.geolocation.getCurrentPosition()` depende de un permiso del navegador y, sin mockearlo, de la ubicación real de la máquina que corre el test -- en headless, sin ese permiso otorgado de antemano, la llamada se queda esperando una respuesta que nunca llega. Extendiendo el fixture `browser_context_args` con `geolocation` y `permissions: ["geolocation"]` **antes** de crear el contexto (el mismo patrón que ya usa esta suite para `http_credentials` en Basic Auth), el resultado queda determinístico: el test corre parametrizado con dos coordenadas distintas para confirmar que la página refleja la posición simulada, no que "da algún número" por casualidad.
- `expect(locator).to_be_editable()` resultó la forma correcta de verificar `/readonly`:
  Playwright considera "editable" solo a un input sin `readonly` ni `disabled`, así que
  intentar `fill()` sobre cualquiera de los otros dos directamente tira timeout de
  actionability en vez de completarse en silencio -- el mismo patrón de "la excepción
  es la prueba" que ya usa esta suite para el botón bloqueado de `/dynamic_controls`. El
  campo `readonly` sí queda habilitado y seleccionable (`to_be_enabled()` pasa igual),
  a diferencia del `disabled`, que además rechaza el foco -- la distinción que el
  propio label de la página adelanta ("not the same as read-only") es real y medible,
  no solo un matiz de redacción.
- El pool original (the-internet, UI Testing Playground, SauceDemo, ReqRes/Restful
  Booker) seguía dando casos nuevos: la lista que vengo siguiendo hace meses no incluía
  todas las páginas reales de the-internet.herokuapp.com (`/readonly` entre ellas, además
  de otras como `/radio_buttons`, `/large_form` o `/subdirectories`) -- recorrer el menú
  de la página en vivo en vez de confiar solo en la lista guardada encontró más terreno
  del que parecía quedar. Los 32 Page Objects de esta suite ya tenían
  tipado explícito desde antes, pero sus ~150 funciones `test_*` seguían sin anotar --a
  diferencia de TestX, ReqResTest y RestfulBookerTest, que ya lo tenían. El tipo depende
  de qué fixture provee cada parámetro: `page: Page` para el nativo de Playwright,
  `DynamicControlsPage`/`LargeDomPage` para los fixtures propios de esos dos archivos que
  devuelven el Page Object ya navegado, `tuple[float, float]` para `coordenadas_simuladas`
  en Geolocation, y `str`/`int` para los parámetros de `pytest.mark.parametrize` en Key
  Presses y Status Codes. El `conftest.py` de la suite también quedó tipado, incluyendo el
  `Iterator[None]` del único fixture con `yield`.
- File Download (`/download`): otra página real que la lista vieja del pool tampoco
  tenía anotada. Su particularidad es que la lista de archivos no la controla el sitio
  sino quien lo visita -- cada link viene de un archivo que algún usuario subió antes por
  `/upload`, así que es contenido compartido que cambia con el tiempo. Ningún test de
  `test_file_download.py` asume un nombre de archivo puntual por eso: toma el primer
  link que encuentre, dispara la descarga con `page.expect_download()` y verifica tres
  cosas que no dependen de qué archivo sea -- que el nombre sugerido por la descarga
  coincide con el texto del link, que el archivo guardado pesa más de cero bytes, y que
  el click no navega a la URL del archivo (clickear un link que descarga no es lo mismo
  que clickear uno que navega, aunque las acciones de Playwright para ambos se vean
  idénticas). Un cuarto test descarga dos links distintos en la misma sesión y confirma
  que traen contenido distinto entre sí, para no validar sin querer siempre el mismo
  archivo cacheado.
- Secure File Download (`/download_secure`): la misma lista de archivos compartidos de
  `/download`, pero detrás de HTTP Basic Auth con las mismas credenciales admin/admin de
  `/basic_auth`. `test_secure_file_download.py` prueba primero el acceso con `requests`
  -- sin credenciales devuelve 401, con una credencial incorrecta también 401, y recién
  con admin/admin devuelve 200 con el listado real -- y después, ya en el navegador con
  `http_credentials` puesto en el contexto (igual que en `test_basic_auth.py`, porque el
  diálogo de Basic Auth es nativo y no hay forma de respondérselo después de navegar),
  repite los mismos cuatro chequeos de `test_file_download.py` sobre el link protegido:
  nombre sugerido, peso mayor a cero, que el click no navega, y que dos archivos
  distintos traen contenido distinto. El link de descarga nunca lleva credenciales en la
  URL ni en el click -- las reusa del contexto del navegador, que es lo que prueba que
  Basic Auth y descarga de archivos son dos mecanismos independientes que acá conviven
  en la misma página.
- Nested Frames (`/nested_frames`): la página raíz es un frameset con `frame-top` (otro
  frameset, con `frame-left`/`frame-middle`/`frame-right` adentro) y `frame-bottom` como
  hermano aparte. Esta página había quedado afuera del pool por confundirse con `/iframe`
  (el editor WYSIWYG de TinyMCE embebido), que sí se había descartado antes por quedar
  de solo lectura en algunos sandboxes -- son dos páginas distintas del sitio y
  `/nested_frames` no tiene ese problema. El Page Object encadena `frame_locator()` nivel
  por nivel (`frame-top` primero, recién después `frame-left`/`middle`/`right` dentro de
  ese resultado) porque esos tres no son hijos directos de la página. Un test aparte
  prueba justamente el error más común del patrón: pedirle a la página el `frame-left`
  sin pasar por `frame-top` no tira excepción, devuelve un locator que matchea cero
  elementos -- el framework no avisa que la cadena está incompleta, hay que saber que
  tiene que fallar ese `count()` para notar el problema.
- Stale Element (`/stale_element`): un botón tira el `<ul>` entero a la basura y lo
  reemplaza por uno nuevo con los mismos tres `<li>` -- mismo texto, nodos distintos.
  Sirve para mostrar en código la diferencia entre un `ElementHandle` (apunta a un nodo
  concreto del DOM) y un `Locator` (vuelve a buscar en vivo cada vez que se usa). Un test
  agarra el handle de un `<li>`, reconstruye la lista y confirma con `el.isConnected` que
  ese nodo quedó colgado, fuera del documento. Lo interesante es la asimetría: sobre ese
  mismo handle obsoleto, `text_content()` no tira error -- solo lee una propiedad por JS,
  no le importa si el nodo sigue en el documento --, pero `click()` sí explota con
  "Element is not attached to the DOM", porque para clickear de verdad Playwright
  necesita que el elemento esté visible y estable en la página. Un Locator sobre el mismo
  `<li>`, en cambio, nunca se rompe: se vuelve a resolver solo contra el DOM actual, así
  que sigue funcionando después de reconstruir la lista las veces que sea.
- El navegador desmarca solo al resto del grupo cuando se tilda un radio
  nuevo, pero eso solo actualiza la propiedad `checked` en memoria -- el
  atributo HTML `checked` de un radio tildado por el usuario normalmente
  nunca se vuelve a tocar y queda pegado al elemento que lo tenía al
  cargar la página. `/radio_buttons` es la excepción: un handler de
  `onchange` reescribe a mano (`setAttribute`/`removeAttribute`) el
  atributo `checked` de todo el grupo cada vez que cambia la selección,
  para que quede sincronizado con el estado real y no solo la propiedad.
  El test lo confirma leyendo `get_attribute("checked")` antes y después
  de tildar un radio distinto, no solo `is_checked()`, que es la señal
  nativa de Playwright y no distingue si la página además actualizó el
  atributo o no.
- Two-Factor Login (`/two_factor`): a diferencia de Form Authentication, acá el login
  con usuario y contraseña no entra directo a la secure area, redirige a una segunda
  pantalla que pide un código de un solo uso de 6 dígitos -- the-internet lo expone
  directo en el HTML (`#otp-code`) en vez de mandarlo por SMS, así que el flujo completo
  se puede probar de punta a punta sin un segundo canal. Un intento con un código
  equivocado no quema el código real: vuelve a la misma pantalla con el mismo OTP
  vigente, que sigue siendo válido después -- no es "un solo intento", es "hasta que
  aciertes o expire". Tanto `/two_factor/code` como `/two_factor/secure` están
  protegidas del lado del servidor por la sesión: entrar directo a cualquiera de las
  dos sin haber pasado antes por el login en ese mismo browser context redirige a
  `/two_factor` en vez de mostrar la página.
- Custom Dropdown (`/custom_dropdown`): no es un `<select>`, es un `<div role="combobox">`
  con un `<div role="listbox">` de opciones hechas con `div[role="option"]` -- nada de
  `select_option()`, toda interacción pasa por click o teclado, igual que vería un lector
  de pantalla. Se abre con click o con flecha/Enter/espacio sobre el combo cerrado, se
  navega con `ArrowUp`/`ArrowDown`, se confirma con `Enter` y se cierra sin elegir con
  `Escape` o clickeando afuera. Una de las cinco opciones (`Cherry`) trae
  `aria-disabled="true"` en vez de `disabled` nativo, pero Playwright la trata igual que
  a un control disabled real al chequear "actionability": un click sobre ella tira
  timeout en vez de ejecutarse y no hacer nada. La navegación por teclado la salta sola
  al recorrer las opciones, confirmado leyendo `aria-activedescendant` del combo, el
  único lugar donde el script registra cuál opción quedó resaltada sin estar todavía
  seleccionada.
- `/jqueryui/menu` tiene dos items de primer nivel con el mismo marcado HTML
  (mismo `role="menuitem"`, mismo `aria-haspopup`, cada uno con su propio
  `<ul>` anidado) y solo se diferencian por una clase/atributo:
  `ui-state-disabled` y `aria-disabled="true"` en "Disabled". El widget de
  jQuery UI usa esa marca para no enganchar el handler de hover en ese item
  puntual, así que pasar el mouse por encima no dispara nada -- ni siquiera
  un intento fallido, directamente ningún evento. El test no se conforma con
  que el submenú esté cerrado al principio (eso también sería cierto si el
  hover tardara en surtir efecto): hace `hover()` sobre el link, espera
  explícitamente y confirma que sigue cerrado, usando como control el mismo
  hover sobre "Enabled" sí lo abre. Los locators del Page Object no usan los
  `id` que jQuery UI autogenera (`ui-id-1`, `ui-id-2`, ...) porque son un
  detalle de implementación del widget, no algo que identifique a un item
  por su rol -- se navega por posición y por combinadores CSS (`> li`,
  `> ul`, `> a`) relativos a cada contenedor, igual que el resto de la
  suite evita depender de atributos que no pertenecen al propio sitio.
- `/dialog` es la primera página de esta suite con el elemento HTML
  `<dialog>` nativo, y el test confirma en código una distinción de la spec
  fácil de pasar por alto: `showModal()` y `show()` no son dos formas de
  abrir lo mismo. El modal deja inerte al resto del documento -- confirmado
  con `click()` sobre `#page-input`, que tira timeout de actionability
  porque el punto no recibe eventos de puntero, el mismo síntoma que el
  botón tapado de `/hiddenlayers` ya documentado en esta suite. Pero
  `fill()` no hace ese mismo chequeo de hit-test: pasa sin ninguna
  excepción, y sin embargo tampoco escribe nada, porque internamente
  necesita enfocar el input antes de tipear y un elemento inerte no puede
  recibir foco, ni con un click real ni con el `focus()` interno de
  Playwright. El resultado es un no-op completamente silencioso, confirmado
  leyendo `input_value()` después: sigue vacío. Un test que solo verificara
  "`fill()` no lanzó excepción" daría este caso por bueno sin haber escrito
  nada de verdad, así que el test afirma el valor resultante, no la ausencia
  de error. Los botones de "Confirm"/"Cancel" viven dentro de un
  `<form method="dialog">`: clickearlos dispara el cierre nativo del
  diálogo con el valor del botón en `dialog.returnValue`, pero ese cierre --
  y la actualización del párrafo de resultado que depende del evento
  `close` -- no termina antes de que `click()` retorne. Leer el resultado
  inmediatamente después del click todavía mostraba el texto de "abierto" en
  varias corridas; la solución es `expect(locator).to_have_text(...)`, que
  reintenta solo hasta que el valor cambia, en vez de un `wait_for_timeout()`
  a ciegas con un número fijo que podría quedar corto en una corrida más
  lenta. Por último, Escape solo cierra el diálogo abierto con
  `showModal()` -- dispara el evento `cancel` antes que `close`, y el propio
  handler de la página usa esa secuencia para pisar cualquier otro resultado
  con un mensaje fijo, sin importar el nombre tipeado o qué botón se hubiera
  clickeado antes -- pero no tiene ningún efecto sobre el diálogo abierto
  con `show()`, confirmado presionando Escape sobre el no-modal y
  verificando que ni su atributo `open` ni el párrafo de resultado cambian.
- `/abtest` corre un experimento real de Optimizely Classic, un producto que
  Optimizely discontinuó en 2018 pero cuyo script (`/js/vendor/298279967.js`)
  sigue cargado y funcionando: el servidor manda siempre el mismo HTML de
  control y es el script el que reescribe el `<h3>` del lado del cliente
  según el bucket que le toque a esa sesión -- una request sin JavaScript (un
  `curl`, por ejemplo) nunca ve la variación, solo un browser real la
  dispara. El test recolecta visitas de contextos nuevos e independientes
  hasta ver las dos variantes conocidas (`A/B Test Control` /
  `A/B Test Variation 1`) en vez de conformarse con la primera que aparezca,
  y confirma que el experimento deja sus propias cookies de tracking
  (`optimizelyEndUserId`, `optimizelyBuckets`, `optimizelySegments`) --
  ninguna del dominio externo `optimizely.com`, que la fixture de
  `conftest.py` bloquea -- prueba de que la asignación corre y persiste del
  lado del cliente, no de que el servidor elija al azar en cada visita.
- `/multiple_dropdown` tiene un `<select multiple>` cuyo HTML de origen nunca
  marca ninguna `<option>` con el atributo `selected` -- lo único que cambia
  al elegir una opción es la propiedad `.selected` del DOM, invisible en el
  propio HTML. El listener de `change` de la página lee esa propiedad a mano
  y recién ahí agrega o quita el atributo en cada `<option>`, así que
  confiar en el atributo sin que haya disparado ese evento daría un falso
  negativo. `select_option()` de Playwright sí dispara `change`, así que el
  atributo queda sincronizado después -- se verifica con `get_attribute()`
  en vez de con `option:checked` (que lee la propiedad, no el atributo) para
  probar justamente esa sincronización manual, no la selección en sí. Antes
  de llegar a este caso se descartó `/form_validation`: su validación de
  servidor (rechazar los usernames `tomsmith`/`admin` por `fetch`) a veces
  respondía en medio segundo y a veces no respondía nunca dentro de 30
  segundos en corridas sucesivas contra el sitio real, sin relación con el
  username enviado -- un timeout de servidor real e intermitente, no un bug
  del test, así que se abandonó por un caso del pool sin esa dependencia de
  red en vez de forzar un `sleep` o un timeout gigante para tapar la
  flakiness.
- `/cookie_consent` decide del lado del servidor, no con CSS, si manda el
  banner: con la cookie `cookie_consent` todavía sin definir, el HTML trae
  el `<div id="cookie-banner">` completo; apenas esa cookie queda en `all` o
  `necessary`, una recarga ya ni siquiera lo incluye en la respuesta -- el
  test lo prueba contando el locator (`.count() == 0`), no con
  `to_be_hidden()`, que hubiera pasado igual aunque el elemento siguiera
  presente oculto por estilos. El panel con los checkboxes de "Necessary"
  (tildado y disabled de fábrica, no se puede destildar) y "Analytics"
  arranca oculto con el atributo HTML `hidden`, y "Customize" lo alterna a
  mano junto con el `aria-expanded` del propio botón, sin transición de por
  medio. El botón "Save my choice" no manda un valor fijo: lee en el
  momento del click si el checkbox de Analytics está tildado y recién ahí
  arma "all" o "necessary" -- el test confirma las dos ramas, tildando el
  checkbox primero en una y dejándolo como arranca en la otra, en vez de
  asumir que ese botón siempre guarda lo mismo que "Accept all". Por
  último, "Forget my choice" no es un botón sino un link GET a
  `/cookie_consent/reset` que expira la cookie del lado del servidor y
  redirige de vuelta: el test navega ahí con `.click()` y confirma que el
  banner reaparece, en vez de borrar la cookie a mano desde el contexto de
  Playwright.
- `/svg` tiene tres `<rect>` y un `<circle>` dentro de un `<svg>`, y el propio
  enunciado de la página avisa que XPath necesita
  `*[local-name()='rect']` por el namespace de SVG -- un detalle real de
  XPath que no aplica a los selectores CSS por `id` que usa toda esta suite:
  Playwright los encuentra igual que a cualquier `<div>`, sin tratamiento
  especial. El verdadero problema de namespace apareció en otro lado:
  `inner_text()` asume un `HTMLElement` y tira `Node is not an HTMLElement`
  contra el `<text>` del círculo, que es un `SVGElement` -- la solución es
  `text_content()`, que lee el nodo de texto crudo sin pasar por el layout
  box que `inner_text()` necesita (el `<p id="result">` de la misma página,
  por ser HTML, sigue leyéndose con `inner_text()` sin problema). El handler
  de click de las barras primero pisa el `fill` de las tres a su color base
  y recién después pinta la clickeada, así que seleccionar una desmarca a
  las otras dos; el círculo usa su propio `<p>` de resultado compartido con
  las barras pero ningún otro estado en común, y el test lo confirma
  clickeando ambos y verificando que ninguno pisa el color del otro.
- `/shadowdom` tiene dos `<my-paragraph>`, un custom element con shadow root
  `{mode: 'open'}` que arma un `<p><slot name="my-text">My default text</slot></p>`
  en su propio árbol de sombra. El HTML liviano le asigna a ese slot un
  `<span>` al primer elemento y un `<ul>` con dos `<li>` al segundo, vía el
  atributo `slot="my-text"`. Playwright atraviesa shadow roots abiertos sin
  `frame_locator` ni `evaluate`: `page.locator("my-paragraph p")` encuentra
  los dos `<p>` sin problema. El problema aparece al leer su texto: ese
  `<p>` no tiene, en el DOM liviano, ningún descendiente propio más que el
  `<slot>` de fallback -- el nodo que el navegador proyecta ahí al pintar la
  página vive afuera, como hijo directo de `<my-paragraph>`, y solo se
  "aplana" con el slot en el árbol de render, no en el árbol que
  `text_content()` recorre. El test lo prueba explícitamente: leer el `<p>`
  interno con `text_content()` devuelve siempre `"My default text"` --el
  fallback que nadie ve en pantalla--, mientras que `inner_text()` sobre el
  host `<my-paragraph>` (afuera del shadow root) sí sigue el árbol ya
  aplanado y devuelve el texto real: `"Let's have some different text!"` en
  el primero, y ese mismo texto más `"In a list!"` en el segundo. La
  comprobación independiente pasa por `slot.assignedNodes()[0].tagName`
  dentro del propio shadow root, que confirma que lo proyectado es
  efectivamente un `SPAN` en un caso y un `UL` en el otro.
- `/digest_auth` se ve igual que `/basic_auth` -- mismo mensaje de éxito,
  mismas credenciales `admin`/`admin` -- pero el esquema HTTP es otro
  (`WWW-Authenticate: Digest realm="Protected Area", nonce=..., qop="auth"`
  en vez de `Basic`), y eso cambia cómo falla cada camino negativo. Ir sin
  credenciales a `/basic_auth` deja a Chromium con un diálogo nativo
  pendiente que nunca se resuelve -- hay que probar ese caso con `requests`
  para no colgar el test. Contra `/digest_auth`, en cambio, Chromium ni
  cuelga ni aborta la navegación con un error de red: tanto sin credenciales
  como con una incorrecta, deja pasar el 401 del servidor como una respuesta
  HTTP normal (ver "Mejoras sobre lo existente" más abajo -- esta suite
  documentó antes que esos dos casos tiraban `net::ERR_INVALID_AUTH_CREDENTIALS`
  y `net::ERR_HTTP_RESPONSE_CODE_FAILURE` respectivamente, comportamiento que
  dejó de reproducirse en una versión más nueva de Chromium). Del lado de
  `requests` aparece un
  tercer matiz: pasar `auth=("admin", "admin")` (un tuple simple) arma un
  header `Authorization: Basic` -- el esquema que el servidor no pidió --, y
  la respuesta es un 400, no un 401; hay que usar
  `requests.auth.HTTPDigestAuth` explícitamente para que la biblioteca
  negocie el nonce y responda en el esquema correcto.
- `/autocomplete` arma cada sugerencia con un `addEventListener('mousedown', ...)`
  que llama a `event.preventDefault()`, no con un `click` -- si no cancelara el
  `mousedown`, el `blur` del input (que cierra la lista) dispararía antes de que
  el click llegue a completarse, y la opción se cerraría sola sin seleccionar
  nada. El índice resaltado por teclado es también más sutil de lo que
  parece: arranca en `-1` ("nada todavía") y la función de resaltado lo
  recalcula como `(index + cantidad) % cantidad` cada vez. Una flecha abajo
  pide `index = activo + 1`; desde la última opción eso da `cantidad`, y
  `cantidad % cantidad` vuelve limpio a `0` (la primera). Pero una flecha
  arriba pide `index = activo - 1`; sin ninguna selección previa (`activo =
  -1`) eso pide el índice `-2`, no `-1`, así que `(-2 + cantidad) % cantidad`
  cae en la anteúltima opción, no en la última como esperaría la intuición de
  "dar la vuelta hacia atrás" -- confirmado contra el sitio real con 8
  sugerencias antes de escribirlo en una aserción, no asumido por el nombre
  de la función. El test de la pérdida de sincronía entre debounce y
  servidor usa `?delay=` en la URL para acortar la espera simulada en casi
  todos los casos (de 500ms a 50ms), salvo uno que navega sin ese parámetro
  para probar el delay real de producción y capturar el estado intermedio
  "Loading..." con `expect()`, que sondea hasta encontrarlo en vez de
  depender de un `sleep` calculado a mano.
- `/form_validation` responde 422, no 200, cuando el body trae algún
  `errors` -- confirmado contra la API real antes de escribir el test de
  contraste, porque el propio `fetch()` de la página decide qué rama
  mostrar (`"Please fix..."` o el mensaje de éxito) mirando `res.ok`, que en
  `fetch` es `true` solo para códigos 2xx: un test que solo mirara el JSON
  del body sin el status code habría pasado igual aunque el servidor
  devolviera 200 con errores adentro, un contrato distinto al real. El
  backend valida cuatro cosas nada más -- username y email no vacíos,
  password de 8 caracteres o más, terms tildado, y si el username ya está
  tomado -- y no toca ninguna otra regla del HTML (`pattern`, `minlength`
  del username, rango de `age`, formato de `website`), confirmado pegándole
  directo al endpoint con payloads que el navegador real jamás deja salir
  del formulario. El chequeo de "usuario ya tomado" es case-insensitive en
  el servidor (compara en minúsculas antes de buscar en su lista), pero
  **el propio formulario nunca permite probarlo con un usuario real**: el
  `pattern="[a-z0-9]+"` del campo rechaza cualquier mayúscula antes de que
  el evento de envío llegue a dispararse, así que `ADMIN` o `TomSmith`
  jamás salen del navegador como un intento de login -- la única forma de
  confirmar que el servidor no distingue mayúsculas es pegarle directo,
  sin pasar por el form que se supone que lo protege. Por último, el
  estado "Checking..." con el botón deshabilitado dura demasiado poco
  contra el servidor real para capturarlo con un `expect()` sin que fuera
  flaky -- se interceptó la ruta del propio POST con `page.route()` para
  demorar la respuesta a propósito un segundo, el mismo patrón que ya usa
  esta suite para separar el estado intermedio del final en vez de
  arriesgar una carrera contra el tiempo real del sitio.
- `/toasts` es la primera página de esta suite donde "cuántos elementos hay"
  es tan parte del comportamiento a probar como su contenido: cada click
  agrega un `<div class="toast">` nuevo al contenedor, nunca reemplaza al
  anterior, así que un test que solo mirara el último toast creado no
  distinguiría "se apilaron dos" de "se reemplazó uno por otro" -- hubo que
  contar `.toast` dentro del contenedor después de dos clicks para
  confirmar que son dos nodos reales, no un conteo visual casual. El id de
  cada toast (`#toast-N`) sigue el mismo acumulador `shown` que el contador
  de texto de la página, así que ambos números tienen que coincidir
  siempre -- el Page Object expone `toast_por_numero()` en vez de
  `toast_ultimo()` justamente para poder pedir el primero, el segundo o
  cualquier otro por su posición real en la secuencia, sin asumir que el
  último es siempre el que importa.
- El calendario de `/date_pickers` vuelve a dibujar toda la grilla de días
  cada vez que se abre o se cambia de mes, y en cada dibujado marca con
  `selected` al botón cuyo `data-date` coincide con el valor actual del
  campo -- no es un estado que se pise una sola vez al elegir el día, se
  recalcula siempre. Eso significa que navegar a otro mes hace perder la
  marca (ningún botón de ese mes coincide con la fecha elegida) pero
  volver al mes original la recupera sola, sin volver a clickear nada: el
  test lo prueba explícitamente navegando con `next-month` y `previous-month`
  en vez de asumir que `selected` es un estado que solo cambia por click. La
  grilla además arranca la semana en lunes, al revés del `Date.getDay()` de
  JavaScript (que da domingo = 0) -- confirmado con un mes real cuyo primer
  día cae domingo (enero de 2023) y contando que la primera fila tiene seis
  celdas vacías antes del botón "1", no cero. Para no depender de la fecha
  real del día en que corre la suite, la mayoría de los tests fijan el mes
  con `?month=YYYY-MM` en la URL; el único que depende de "hoy" es el que
  prueba justamente que un valor inválido de ese parámetro se ignora y cae
  al mes real, calculado con `datetime.date.today()` en el propio test en
  vez de hardcodear un mes que dejaría de coincidir con el real al día
  siguiente.
- `/locale` mezcla dos fuentes de idioma que no se enteran una de la otra:
  el servidor elige el saludo mirando el header `Accept-Language` que manda
  el navegador (`¡Hola!` para `es`, `Hallo!` para `de`, etc.), salvo que la
  URL lo pise con `?lang=` -- y un código que no reconoce lo ignora en vez
  de romper, y vuelve a decidir por el header. El navegador, aparte,
  formatea con `Intl` una fecha, un número y un precio fijos usando su
  propio locale y zona horaria, sin pedirle nada al servidor: un test prueba
  justamente que forzar `?lang=ja` con el contexto en `de-DE` cambia el
  saludo del servidor pero no toca ni el locale ni la zona horaria que
  muestra el navegador. Simulado con `locale` y `timezone_id` en el contexto
  de Playwright (igual que `geolocation` en Geolocation), para que el
  resultado no dependa del idioma ni del huso horario de la máquina que
  corre la suite -- incluyendo el detalle de que el espacio antes del
  símbolo de moneda en `es-AR` y `de-DE` es un *non-breaking space*
  (`\xa0`), no un espacio común, y en `fr-FR` tanto ahí como entre los
  miles es un *narrow no-break space* (` `) todavía más angosto.
- `/accessibility_issues` mete a propósito ocho problemas de accesibilidad
  distintos y los documenta en una tabla propia, una fila por `axe rule`:
  `image-alt` (la imagen de perfil no tiene `alt`), `label` y `select-name`
  (el input y el `select` no tienen ningún `<label for>` que los nombre),
  `button-name` y `link-name` (el botón y el link solo tienen un ícono, sin
  texto ni `aria-label`), `color-contrast` (un texto en `#cccccc`, gris
  claro sobre blanco), `aria-roles` (un `<div role="buton">`, el rol mal
  escrito a propósito) y `heading-order` (un `<h6>` que viene justo después
  del `<h3>` del título, saltando dos niveles que la página no usa en
  ningún otro lado). El propio link "Show the fixed page" lleva a
  `?fixed=true`, la misma página con los ocho widgets resueltos uno por
  uno -- el rol pasa a `button`, el heading a `<h4>`, etc. -- para poder
  afirmar con el DOM, no con una herramienta de accesibilidad externa, que
  cada problema documentado existe en una versión y no en la otra.
- `/permissions` tiene una tabla con el estado de cinco permisos
  (`geolocation`, `notifications`, `camera`, `microphone` y
  `clipboard-read`) que arrancan todos en `"prompt"` -- el estado neutral
  de "todavía no se le preguntó al usuario" -- y una página sin tocar
  nunca refleja justamente eso. Pero `BrowserContext.grant_permissions()`
  no es aditivo: en cuanto se le pide que otorgue aunque sea un solo
  permiso, trata esa lista como la única fuente de verdad y pasa a
  `"denied"` a cualquier otro permiso de la tabla, aunque nunca se lo haya
  tocado y llevara segundos en `"prompt"` -- confirmado otorgando solo
  `geolocation` y `notifications` a mitad del test (la tabla se actualiza
  sola, con el mismo listener de `"change"` que ya usa `CookieConsentPage`,
  sin necesidad de recargar) y viendo que `camera`, `microphone` y
  `clipboard-read` quedan en `"denied"` y no en `"prompt"`. Copiar usa
  `navigator.clipboard.writeText()`, que en Chromium no depende de
  `clipboard-read` -- ese permiso custodia solo la lectura -- así que
  "Copy" funciona igual aunque la tabla siga en `"prompt"`. Pegar sí
  depende de él: en headless no hay nadie que responda al diálogo que el
  navegador mostraría en un caso real, así que el intento no queda
  pendiente, se resuelve en contra sin que nadie lo niegue explícitamente,
  y la propia tabla pasa de `"prompt"` a `"denied"` como efecto colateral
  del intento fallido.
- `/responsive` cambia de layout con un media query de CSS, sin JavaScript
  ni reload: alcanza con redimensionar el viewport (`page.set_viewport_size`)
  para que el botón hamburguesa aparezca, el menú pase a estar oculto por
  default y el grid de tarjetas baje de tres columnas a una. El nombre del
  layout (`"desktop"`/`"mobile"`) tampoco es texto del DOM -- lo pone un
  pseudo-elemento `::after` (`#layout-name::after { content: "desktop"; }`),
  así que `text_content()` sobre `#layout-name` da siempre vacío; hay que
  leerlo con `getComputedStyle(el, "::after").content`, que además devuelve
  el valor con comillas literales (`'"desktop"'`) porque así serializa la
  propiedad CSS `content`. El listener de click del menú hace dos cosas a
  la vez con cualquier link -- escribe el resultado y cierra el menú -- así
  que en mobile un click sobre un link deja el menú oculto otra vez sin que
  nadie haya tocado el botón hamburguesa después de abrirlo.
- `/virtual_list` calcula su rango visible con la misma fórmula que hay que
  reproducir en el test (`primero = max(0, floor(scrollTop/30) - 5)`,
  `ultimo = min(9999, ceil((scrollTop+alto) / 30) + 5)`), pero el `alto`
  real del viewport (`clientHeight`) no es los 400px que declara el CSS:
  Foundation aplica `box-sizing: border-box` global, así que el borde de
  1px de cada lado le resta 2px al alto de contenido (398px reales) -- el
  test lee `clientHeight` por JS en vez de asumir el valor del CSS, para no
  depender de un detalle de framework ajeno a lo que prueba. El segundo
  problema apareció scrolleando "al fondo": `scrollTop` nunca llega a
  igualar la altura total reservada (300.000px) porque el navegador lo topa
  en `scrollHeight - clientHeight`, así que aplicar la fórmula de la página
  sobre la altura total del contenido (en vez del `scrollTop` real ya
  topado) daba un rango esperado distinto al real -- `scroll_top_actual()`
  lee el valor real del DOM después de scrollear en vez de reconstruirlo a
  mano desde otro número.
- `/network_console` tiene cinco botones pensados para mirarse desde afuera
  del DOM, no leyendo texto en pantalla: uno hace un `fetch()` real a un
  endpoint propio y lo que aparece en pantalla se confirma también con
  `page.expect_response`, no solo con el texto que la página escribe; otro
  pega contra `/status_codes/500` y la página logea la respuesta igual de
  "exitosa" aunque el request haya fallado -- `fetch()` nunca rechaza su
  promesa por un status HTTP de error, solo por una falla de red, así que
  el `then()` corre exactamente igual con un 500 que con un 200 --; otro
  tira un `console.log`/`warn`/`error` que hay que capturar con
  `page.on("console")` filtrando por el propio prefijo de la página, porque
  el fixture que aborta el script de Optimizely (`conftest.py`) también
  mete su propio "Failed to load resource" en la consola en un momento
  impredecible de la carga; otro tira un error dentro de un `setTimeout`
  que ningún try/catch síncrono alrededor del click llega a atrapar y que
  solo se ve con `page.on("pageerror")`, con un detalle llamativo: el
  mensaje que cruza a Playwright (`"the-internet: thrown on purpose"`) no
  es igual al que termina en pantalla (`"Uncaught error: Uncaught Error:
  the-internet: thrown on purpose"`) porque el propio `ErrorEvent.message`
  del navegador ya viene con su "Uncaught" puesto antes de que el script de
  la página le agregue el suyo; y el último dispara una violación de
  `Content-Security-Policy` real contra una imagen `data:`, pero el header
  que manda el servidor es `Content-Security-Policy-Report-Only`, así que
  el navegador solo avisa (evento `securitypolicyviolation`) y nunca
  bloquea nada -- el `<img>` sí termina en error, pero por un motivo
  aparte y verificable por separado: el base64 que usa la página es un GIF
  truncado a propósito (sin datos de imagen ni trailer), no un recurso que
  el CSP haya frenado, y la prueba de que no fue el CSP es que el único
  mensaje de consola que aparece es el genérico de un decode fallido,
  nunca el "Refused to load" que Chromium usa cuando de verdad bloquea algo
  por política de seguridad.
- El área de swipe y el botón de long press de `/pointer_events` quedan
  apenas debajo del borde inferior del viewport default de 720px de alto: el
  `pointerdown` se disparaba igual (el mouse se mueve a esa coordenada exista
  o no scroll), pero como el elemento no estaba realmente visible en pantalla
  el navegador nunca llegó a loguear ningún evento, ni siquiera el
  `pointerdown` inicial -- confirmado escuchando los eventos directo desde
  JavaScript con `page.evaluate()` antes de sospechar de la lógica de drag.
  La solución fue un `scroll_into_view_if_needed()` explícito antes de leer
  el `bounding_box()` de cada widget, el mismo mecanismo que ya usa
  `OverlappedPage` en `UiTestingPlaygroundTest` para un problema distinto
  (ahí lo tapa otro elemento, acá lo saca el borde del viewport).
- Mover el mouse directo del origen al destino en la lista ordenable no
  reordena nada: el listener de la página calcula en qué posición insertar
  el item arrastrado en cada `pointermove`, así que un solo salto sin pasos
  intermedios nunca dispara ese cálculo. `page.mouse.move(..., steps=10)`
  sí generó los eventos intermedios necesarios para que el reorden ocurra
  igual que con un arrastre real.
- `/javascript_error` no tira ningún error "normal": el `onload` del
  `<body>` explota antes de que el test pueda registrar nada, así que el
  timing del listener es el test en sí mismo. Un `page.on("pageerror")`
  puesto antes del `goto()` lo atrapa igual aunque se registre apenas unos
  milisegundos antes de navegar -- Playwright no depende de que el
  listener ya esté "escuchando en vivo" en el momento exacto del evento
  dentro de ese mismo tick de Python --, pero uno puesto después de que
  `goto()` ya devolvió el control llega tarde: el `load` que `goto()`
  espera por default ya incluyó el `onload` (y su excepción) antes de que
  el test tuviera chance de reaccionar, y no hay forma de "recuperar" un
  error que ya pasó. Confirmado además que esta excepción nunca pasa por
  `page.on("console")` -- esa API sólo refleja llamadas reales a
  `console.log/warn/error`, no excepciones no atrapadas -- así que un test
  que buscara errores de JS mirando sólo la consola se quedaría sin ver
  nada, aunque la página esté rompiendo en cada carga.
- Subdirectories (`/subdirectories`): tres páginas (la raíz y `/one` y
  `/two`) que se linkean en anillo -- cada una a las otras dos, nunca a sí
  misma -- confirmado antes de escribir ningún test que `/subdirectories`
  sin barra final responde 200 con el listado completo, pero
  `/subdirectories/` **con** barra, `/subdirectories/one/` y una ruta que
  no existe (`/subdirectories/tres`) responden las tres el mismo 404 de
  exactamente 18 bytes (`<h1>Not Found</h1>`), sin el nav, el div de
  flash-messages ni el footer "Powered by" que trae toda otra página real
  del sitio -- la ruta nunca llegó a resolver ningún layout de la app, el
  framework devolvió directo un "pass" de ruteo (header `x-cascade: pass`)
  antes de montar nada. El hallazgo más interesante fue en el propio HTML
  fuente de cada página: `<p>You are here: <pre>/subdirectories</pre></p>`
  anida el `<pre>` de la miga de pan dentro del `<p>`, pero `<pre>` es
  contenido de bloque y el parser HTML5 no permite bloque dentro de `<p>`
  -- el navegador cierra el `<p>` antes del `<pre>` y lo deja como
  hermano, no como hijo. Un locator `#content p pre` (el anidamiento que
  muestra el HTML fuente) nunca matchea nada contra el DOM real; hubo que
  ubicarlo por posición (`#content pre` con `.first`, porque el `<pre>` de
  la miga de pan es el primero de varios que hay en la página) en vez de
  por anidamiento. Confirmado con `page.locator("#content").inner_html()`
  contra el sitio real antes de corregir el Page Object, no solo
  sospechando del DOM por el fallo del test.
- Chat (`/chat`): a diferencia del resto de la suite, acá no hay HTTP de por
  medio -- la página abre un WebSocket a `/chat/socket` apenas carga, y
  todos los controles quedan deshabilitados hasta que ese socket termina de
  conectar (`#join` recién se habilita con el status en "Connected") y,
  después, hasta que se manda un nombre (`#message`/`#send` siguen
  bloqueados mientras no se hizo join). Cada sala es un parámetro de URL
  (`?room=`) completamente aislado de las demás -- confirmado abriendo dos
  salas al azar con `browser.new_context()` por usuario y comprobando que un
  mensaje mandado en una nunca aparece en la otra, ni como notificación de
  "joined". El propio código arma cada mensaje con `textContent`, nunca con
  `innerHTML`, así que mandar `<b>hola</b> mundo` llega íntegro como texto
  visible en el otro extremo (`&lt;b&gt;` en el HTML real) en vez de
  interpretarse como una etiqueta -- probado leyendo el `inner_html()` del
  mensaje recibido, no solo su texto. Cerrar el contexto del otro usuario
  (no solo navegar afuera) cierra el socket al toque y el resto de la sala
  recibe el aviso de "left" en segundos, sin necesidad de ningún timeout ni
  recarga.
- Canvas (`/canvas`): todo lo que se dibuja vive dentro de un `<canvas>`, fuera
  del DOM -- no hay forma de leer el contenido dibujado con ningún locator --,
  pero un `<p id="canvas-log">` aparte sí refleja en texto qué hizo cada acción,
  y es la única señal que estos tests pueden verificar. El elemento tiene 1px de
  borde, que `getBoundingClientRect()` incluye pero la opción `position` de
  `.click()` de Playwright no: pedirle un click en (100, 50) termina reportado
  por el sitio como "Clicked at 101, 51", un corrimiento de un píxel en cada eje
  que no aparece clickeando a ojo con el mouse real porque ahí no hay ninguna
  coordenada pedida de antemano para comparar. Tipear tampoco se refleja en el
  log en absoluto: cada tecla se acumula en una variable JS (`typed`) que solo
  se vuelca al DOM cuando se presiona Enter, así que no hay ninguna señal
  visible de que se está tipeando hasta que se confirma -- y un click en el
  medio no la pierde, porque el handler de click solo pisa el texto del log,
  nunca toca `typed`. El filtro de teclas (`event.key.length === 1`) ignora por
  completo cualquier tecla con nombre largo (Shift, flechas, Escape, Tab) sin
  tocar el buffer ni el log, pero trata a la barra espaciadora como lo que es
  para JavaScript, un caracter de longitud 1, así que un espacio sí queda
  incluido en el texto tipeado.
- Live Updates (`/live_updates`): el servidor manda actualizaciones por Server-Sent
  Events (`EventSource`) con una cantidad y un intervalo que se piden por query string
  (`?count=`, `?interval=`). Confirmado contra el endpoint real con `curl` antes de
  escribir ningún test: `count` se recorta entre 1 y 10 aunque se pida más o menos (0
  trae 1 actualización, 20 trae 10), y sin ningún parámetro el default es 5. Pero un
  valor no numérico (`count=abc`) nunca llega a pedírsele al servidor: el propio script
  de la página sólo reenvía el parámetro a la URL del `EventSource` si pasa
  `/^\d+$/`, así que ese caso cae en el default de 5 del servidor (visto desde el
  navegador) y no en el 1 que da pegarle directo al endpoint con ese mismo valor roto
  (visto con `curl`) -- `test_un_count_invalido_en_la_url_se_descarta_y_cae_al_default_del_servidor`
  confirma esto capturando el pedido real que sale del navegador y comprobando que no
  lleva ni `count=` ni `interval=`. Cada actualización llega como un `<li data-id="N">`
  cuyo `N` es el `lastEventId` del evento, siempre en orden, y el botón de inicio queda
  deshabilitado desde el click hasta el evento `done` final.
- WebSocket (`/websocket`): a diferencia del chat de `/chat` (dos usuarios, salas por
  URL), esta página es una sola conexión de eco servidor-cliente -- el servidor repite
  cada mensaje como `Echo: <mensaje>` -- así que alcanza con un solo browser context. El
  mensaje de bienvenida que llega apenas abre la conexión ("Connected. Send a message
  and the server sends it back.") usa exactamente la misma clase CSS (`message
  received`) que el eco de un mensaje real: no hay ningún atributo que distinga "esto lo
  mandó el servidor espontáneamente" de "esto es la respuesta a lo que mandé yo",
  confirmado comparando el atributo `class` de los dos `<li>` en el mismo test. El propio
  handler de submit del formulario corta en seco con `if (... || input.value === '')
  return`, así que mandar el formulario con el campo vacío no agrega ningún mensaje ni
  dispara ningún envío por el socket -- a diferencia de un mensaje con contenido real. El
  enunciado de la página promete dos límites distintos, confirmados por separado: un
  mensaje de más de 1000 caracteres cierra la conexión con el código **1009**
  ("WebSocket frame length too large") -- el mensaje se agrega localmente como "sent"
  antes de que el servidor lo rechace, porque el cliente lo muestra de forma optimista
  sin esperar confirmación --, mientras que llegar a 100 mensajes en la misma conexión
  cierra con **1000** ("Message limit (100) reached"), el mismo código que un cierre
  manual pero con una razón distinta. Al conectar, el propio script vacía `#messages`
  (`messages.innerHTML = ''`) antes de abrir el socket nuevo: reconectar después de
  cualquiera de los tres cierres (manual, mensaje largo, límite de mensajes) no acumula
  el historial de la conexión anterior, arranca una lista nueva con un único mensaje de
  bienvenida. No se probó el tercer límite que promete el sitio (cerrar tras 30 segundos
  sin mensajes): esperar ese tiempo real, multiplicado por las 2-3 corridas que pide esta
  rutina antes de commitear, no se justificaba frente a los otros dos cierres ya
  cubiertos con el mismo mecanismo (código + razón en `#connection`).
- Modern File Download (`/download_modern`): a diferencia de `/download` y
  `/download_secure`, que listan archivos subidos por cualquier visitante, esta página
  tiene nombre y contenido fijos, así que los tests sí los afirman punto por punto. Tres
  formas de descargar hechas en el propio navegador -- un botón que arma un `Blob` y lo
  descarga con un `<a download>` creado al vuelo, otro que hace `fetch()` a la API y
  arma el nombre del archivo parseando a mano el header `Content-Disposition` de la
  respuesta (no la URL pedida), y un link con un `data:` URL fijo en el HTML que no pide
  nada al servidor -- y cuatro variantes de ese mismo header mandadas por el servidor
  para otros tantos links: `inline` (no dispara el evento `download` de Playwright,
  navega y abre el archivo en la pestaña, a diferencia de cualquier otro link de esta
  suite), `filename*=UTF-8''r%C3%A9sum%C3%A9.txt` con acentos (Chromium lo prioriza
  sobre su propio fallback ASCII `filename="resume.txt"` mandado en el mismo header),
  un nombre con espacios (llega intacto a `suggested_filename`) y `attachment` sin
  ningún nombre (Chromium no se queda sin uno: lo arma con el último segmento de la URL
  más la extensión que infiere del `Content-Type` de la respuesta, `no_name` ->
  `no_name.txt`). Verificado antes de escribir ningún test pegándole a cada endpoint con
  `curl -I` para confirmar el header exacto que manda cada uno.
- Diferencias visuales (`/visual_diff`): una tarjeta que el servidor dibuja
  siempre igual para la misma URL, y cinco parámetros que activan un cambio
  cada uno -- `shift` corre el botón una cantidad de píxeles, `color` le
  cambia el fondo, `font` agranda toda la tarjeta, `hide_logo` esconde el
  logo y `typo` rompe el título --, verificados sin ninguna captura de
  pantalla: posición y color del botón se leen de su propio atributo
  `style`, no de una comparación de imágenes. `shift` no rechaza un valor
  fuera del rango 0-50 que la propia página declara: lo recorta al límite
  más cercano (100 -> 50, -5 -> 0), el mismo patrón de clamping que
  `/live_updates`, mientras que un valor no numérico (`abc`) ni siquiera
  cuenta como "fuera de rango": se descarta entero y la tarjeta queda en su
  base. De los tres colores válidos, pedir `green` no cambia nada visible
  porque es justo el color que ya trae la tarjeta por default, y un color
  fuera de la lista se ignora igual que un `shift` roto. `hide_logo=true`
  no saca el `<img>` del DOM -- sigue estando ahí, solo con
  `visibility: hidden` en vez de `display: none` --, así que `count()`
  sigue viendo el elemento aunque `is_visible()` lo marque oculto.
- API lenta y que falla (`/slow_api`): un formulario configura, por cada
  llamada, el delay de respuesta, cuántos intentos fallan, con qué status
  (500, 503 o 429) y si hay reintentos, y la propia página hace los
  reintentos del lado del cliente -- hasta 3, 1 segundo real aparte cada
  uno -- en vez de pedírselos al test. Con `fail=2` y reintentos activados,
  los intentos 1 y 2 fallan y el 3ro responde bien, dentro del límite de 3
  reintentos; con `fail=5` (más que ese límite) el 4to intento también
  falla y ahí se rinde, sin probar un 5to. Con el checkbox de reintentos
  destildado, un solo fallo alcanza para rendirse aunque el siguiente
  intento hubiera funcionado. El botón de llamar queda deshabilitado
  mientras la respuesta está en curso y vuelve a habilitarse solo cuando
  ya hay un resultado final, sea éxito o un "Gave up" tras agotar los
  reintentos.
- Shadow DOM avanzado (`/shadowdom_advanced`): `<outer-card>` envuelve a
  `<inner-card>`, cada uno con su propio shadow root en modo `open` -- un
  único locator por id (`#inner-button`), sin nombrar ningún host
  intermedio, atraviesa los dos niveles y clickea el botón de más adentro,
  porque el motor de selectores CSS de Playwright pierce shadow roots
  abiertos de forma transparente y encadenada. `<closed-card>` abre su
  shadow root en modo `closed`; la propia página dice que "page scripts"
  no pueden entrar ahí pero "WebDriver" sí -- en la práctica, para
  Playwright, que resuelve sus locators leyendo `shadowRoot` como
  cualquier script, el contenido de adentro (`#closed-text`,
  `#closed-input`) queda tan inalcanzable como para la página misma:
  `el.shadowRoot` es `null` y ambos locators dan `count() == 0`. Un
  `<slot-card>` con tres `<slot>` (title, body, footer) donde el HTML
  liviano solo trae hijos con `slot="title"` y `slot="body"`: leyendo
  `assignedNodes()` de cada `<slot>` -- no su fallback declarado --, title
  y body devuelven el nodo proyectado real y footer devuelve una lista
  vacía, prueba de que ese slot se queda con el contenido por default
  porque nadie le asignó nada. Un `<star-rating>` form-associated
  (`formAssociated = true`, con `attachInternals()`) que vive dentro de un
  `<form novalidate>`: sin elegir estrella, enviar el formulario no manda
  nada al servidor y muestra el mensaje de error que el propio componente
  eligió vía `setValidity()` ("Pick a rating"), no uno genérico del
  navegador; clickear la tercera de cinco estrellas (cada una un `<button>`
  dentro del shadow root abierto del componente) rellena los íconos de las
  tres primeras (`★★★☆☆`) y permite enviar el formulario, que arma su
  resultado con `FormData` normal aunque el control no sea un `<input>`
  nativo.
- Recursos lentos (`/slow`): el propio texto de la página ("takes 30
  seconds to complete") sugiere que el pedido a `/slow_external` termina
  completando, solo que tarde. Confirmado aparte con `curl` en varias
  corridas reales de más de 30 segundos cada una: el endpoint nunca
  devuelve 200, siempre 503 (la página de error de Heroku), porque el
  router de la plataforma mata cualquier request que supere su propio
  límite de 30 segundos antes de que el dyno llegue a responder nada --
  el test que espera la respuesta real necesita `timeout=35_000` en
  `expect_response()` para no competir con ese mismo límite y terminar
  compitiendo por un timeout propio más corto que el ajeno. El pedido en
  sí lo dispara un `$.get()` que nadie espera, así que no bloquea el
  `load` de la página -- a diferencia del script de Optimizely que esta
  misma suite ya aborta por la misma razón (ver fixture
  `bloquear_analitica_externa` en `conftest.py`), acá el pedido lento no
  hacía falta abortarlo: alcanza con no esperarlo, y un test aparte
  (`page.expect_request()`, sin esperar la respuesta) confirma que sí se
  dispara de verdad.
- `/tinymce` es el caso que esta misma suite había descartado antes por
  asumirlo de solo lectura en entornos sandboxeados -- resultó ser
  editable de verdad, pero con dos trampas propias. La primera es el
  `id` del iframe de contenido: TinyMCE lo genera como `mce_0_ifr` (un
  contador interno, no un valor al azar como los ids de otras páginas de
  este mismo sitio), así que apoyarse en ese número hubiera sido frágil
  sin necesidad -- el iframe también expone `title="Rich Text Area"`, un
  atributo de accesibilidad estable que no depende de cuántos editores
  haya en la página, y es el que usa `page.frame_locator()`. La segunda
  es que la barra de herramientas vive en el documento principal, pero
  el contenido editable vive en el `document` del iframe: un locator de
  Playwright puede atravesar esa frontera para clickear un botón de la
  barra y leer el resultado dentro del iframe en la misma función de
  test, sin ningún `frame_locator` intermedio para los botones en sí.
- Frames (`/frames`): a diferencia de toda otra página de este sitio,
  esta no tiene ningún contenido propio más allá de dos links de
  navegación hacia Nested Frames y hacia el editor WYSIWYG -- el único
  comportamiento real que hay para probar es que cada link lleve a donde
  dice. El segundo link tiene una trampa: apunta a `/iframe`, no a
  `/tinymce`, aunque las dos rutas sirvan exactamente el mismo HTML
  (confirmado comparando las dos respuestas con `curl` antes de escribir
  el test) -- verificar la URL de destino después del click sin saber
  esto hubiera dado un test en apariencia correcto pero comprobando la
  ruta equivocada.

```bash
cd DesafiosPlaywright && python3 -m pytest -v
```

---

## UI Testing Playground — ocho formas distintas de estar "oculto", un botón que ignora clicks de JS, una tabla que se reordena sola, una barra de progreso al azar, un link que se reemplaza a sí mismo al pasarle el mouse, un botón cuyo id cambia en cada carga, un dato que tarda 15 segundos reales en llegar por AJAX, otro que tarda los mismos 15 segundos sin tocar la red, una página cuya propia carga tarda 5 segundos reales de servidor, un espacio invisible que rompe un XPath aparentemente correcto, tres botones idénticos a simple vista que solo se distinguen por una clase CSS entre varias, un input que un div superpuesto vacía solo si se escribe sin escrollarlo antes a la vista, un botón verde que queda tapado por uno azul idéntico en posición al clickearlo, un botón que solo cambia de nombre si el campo se edita de una forma que el navegador reconoce como real, un segundo diálogo nativo que aparece recién un segundo después de responder al primero, un generador de GUID escondido dentro de un shadow root que el DOM global ni siquiera puede ver, un botón que un contenedor con scroll recorta fuera de su área visible sin que `is_visible()` se dé cuenta, un texto visible en pantalla que no es igual, carácter a carácter, al nodo de texto crudo del DOM que lo contiene, un formulario de login cuyos campos empiezan con id="username"/id="password" en el HTML real pero quedan con un GUID al azar apenas termina de cargar la página, nueve controles -- ocho de formulario y un `<div contenteditable>` -- que fill("") vacía por igual pero que no se leen todos con la misma API, y un campo de texto que arranca habilitado pese al nombre del único botón de la página ("Enable Edit Field with 5 seconds delay"), que en realidad lo deja inválido por 5 segundos reales antes de volver a habilitarlo solo, y una página armada a propósito para la espera automática de Playwright donde destildar una sola de cinco propiedades de actionability (visible, habilitado, editable, que nada la tape, que tenga área no nula) y aplicar la invierte por una demora real antes de restaurarla sola, con un detalle que no está en el enunciado: destildar cualquiera de las primeras cuatro sin haber tocado nunca la quinta también colapsa el elemento a un bounding box de 0x0, porque el script de la página nunca inicializa esa bandera hasta que se interactúa con ese checkbox puntual, y cuatro botones que piden cuatro formas distintas de ser "no clickeable de entrada" -- fuera del viewport, dentro de un contenedor con scroll propio, detrás de un scroll anidado de dos niveles y tapado por un `visibility: hidden` que depende de un hover -- donde el auto-scroll que trae `click()` de Playwright resuelve solo los primeros tres, no el cuarto, y una página armada para practicar selectores CSS -- ID, clase, clase compuesta, atributo, combinador adyacente y general, `:nth-child` en una lista y en una tabla -- con cinco botones que están igual de invisibles para un humano pero no para Playwright: `display:none` y `visibility:hidden` sí cuentan como ocultos, pero un padre con `overflow:hidden` de tamaño cero, `opacity:0` y una posición a miles de píxeles fuera de pantalla no mueven la aguja de `to_be_visible()`, que solo mira el tamaño de la caja propia del elemento y su estilo `visibility`, y tres niveles de shadow DOM anidados que un único locator atraviesa sin nombrar ningún host intermedio, y cinco `<select>` -- uno cuyas opciones usan non-breaking space entre palabras en vez de espacio común, uno con dos values que comparten el mismo prefijo, y dos multi-select, uno con opciones ya preseleccionadas en el propio HTML -- donde `select_option(label=...)` normaliza el nbsp pero no acepta un regex compilado como label, así que "seleccionar por patrón" en los hechos es filtrar los `<option>` por texto y recién ahí seleccionar por el value real que matchea, y un botón que al apretarlo pone a otro a orbitar durante 5 segundos exactos de animación CSS antes de sacarle la clase sola, donde un click normal de Playwright no clickea hasta que ese movimiento termina porque sus propios chequeos de actionability esperan a que el elemento esté quieto, y solo un click forzado salta esa espera y lo clickea con la animación todavía puesta, y dos iframes anidados que no existen en el HTML servido por el servidor sino que un script crea en runtime vía `srcdoc`, con el mismo markup de cuatro botones repetido en ambos para practicar cuatro formas de ubicarlos (atributo `data-*`, texto, `name` y XPath con clase) y el mismo id de resultado en los dos frames, que confirma que cada `frame_locator` resuelve contra su propio documento y no contra el primer nodo que matchea en toda la página, y una página de geolocalización servida por HTTP en vez de HTTPS, donde otorgar el permiso en el contexto de Playwright y simular coordenadas no alcanza porque el navegador bloquea `getCurrentPosition()` por origen inseguro antes de llegar a mirar el permiso, con el mismo resultado visible ("unavailable") que sin otorgar nada, y un uploader de documentos montado dentro de un iframe sin id ni title, donde seleccionar archivos dos veces seguidas acumula en vez de reemplazar, un `accept` y un cartel de "límite 15MB" que no son ninguna validación real porque `set_input_files()` no pasa por el selector nativo que esos atributos sí filtrarían, y un botón de "eliminar" que es un `<svg>` suelto sin rol ni elemento `<button>` detrás

Suite sobre uitestingplayground.com, un sitio diseñado a propósito para casos difíciles
de automatización (a diferencia de the-internet, acá el desafío es cada página puntual,
no el sitio completo).

**Cubre:**
- `/visibility`: un botón "Hide" oculta otros siete, cada uno con una técnica CSS/DOM
  distinta -- `display: none`, `visibility: hidden`, `opacity: 0`, ancho 0, posición
  fuera de pantalla, superposición con otro elemento y eliminación directa del DOM --
  verificando con qué técnicas `is_visible()` de Playwright coincide con lo que ve un
  usuario real y con cuáles no.
- `/click`: un botón que ignora clicks disparados por JavaScript y solo reacciona a un
  click físico de mouse, verificando ambos caminos -- `locator.click()` de Playwright sí
  lo activa, `element.click()` ejecutado vía `page.evaluate()` no.
- `/dynamictable`: una tabla de procesos (Name, CPU, Disk, Memory, Network) que en cada
  recarga cambia al azar tanto el orden de sus columnas como el de sus filas,
  verificando que el valor de CPU de Chrome ubicado por nombre de columna coincida con
  el que muestra el label de abajo, y que tanto las columnas como la posición de la
  fila de Chrome efectivamente cambien de orden entre recargas (no solo que el test
  "no falle" con un orden fijo).
- `/progressbar`: una barra que sube de 25% a 100% a un ritmo aleatorio y que hay que
  frenar lo más cerca posible del 75%, verificando el caso límite de frenarla antes de
  que arranque a moverse, el caso general de frenarla al llegar al 75%, que el label de
  resultado coincida con el valor real de la barra, y que `Stop` efectivamente corte el
  avance en vez de solo dejar de leerlo.
- `/mouseover`: dos links que, al pasarles el mouse por encima, se reemplazan a sí
  mismos por un clon con otro título y otra clase, verificando que el título y la clase
  cambian de verdad tras el hover, que dos clicks consecutivos suben el contador en 2 (el
  escenario que la propia página pide probar), que una referencia al nodo tomada *antes*
  del hover queda inválida y no se puede clickear, y que el segundo link -- descrito por
  la página como "idéntico" tras el reemplazo -- en realidad solo mantiene el título, no
  la clase.
- `/dynamicid`: un botón cuyo único atributo `id` es un UUID distinto en cada carga de
  página, verificando que el id efectivamente cambia entre recargas, que el id de una
  carga anterior deja de existir en el DOM tras recargar (la prueba concreta de por qué
  ubicarlo por ese atributo rompería el test a la primera recarga) y que un locator por
  rol y texto visible -- que no depende del id -- puede clickear el botón sin problema
  en tres recargas seguidas.
- `/ajax`: un botón que dispara un pedido real al servidor (`$.get("/ajaxdata")`) que
  tarda 15 segundos en responder antes de que aparezca un `<p>` con el texto cargado,
  verificando que no hay contenido antes del click, que el spinner aparece de inmediato
  al clickear (lo muestra el propio handler, no la respuesta) y que, tras esperar
  explícitamente a que la etiqueta aparezca, el texto es el esperado y el spinner ya
  no está visible.
- `/clientDelay`: un botón casi idéntico al de `/ajax` -- mismo spinner, mismos 15
  segundos de espera -- pero que calcula el resultado íntegramente en el navegador
  con un `setTimeout`, verificando que el contenido y el spinner arrancan igual que
  en `/ajax` (vacío y oculto), que tras esperar aparece el texto correcto y el
  spinner se oculta, y -- la diferencia real entre ambos casos -- que ningún pedido
  `xhr`/`fetch` se dispara entre el click y que el texto aparece.
- `/loaddelay`: una página cuyo servidor tarda ~5 segundos reales en mandar la
  respuesta antes de que el navegador termine de cargarla -- a diferencia de
  `/ajax` y `/clientDelay`, donde la página carga al toque y el retraso aparece
  recién después de un click -- verificando que la propia navegación
  (`page.goto()`) queda bloqueada al menos esos segundos, que el botón ya está
  visible apenas termina de cargar sin necesitar ningún wait_for adicional, y
  que esa demora no dispara ningún pedido `xhr`/`fetch` de por sí.
- `/nbsp`: un botón cuyo texto visible es idéntico a simple vista a "My Button", pero
  el espacio real entre las dos palabras es un carácter non-breaking space (`\xa0`), no
  un espacio común, verificando que un XPath con `text()='My Button'` (espacio normal)
  no encuentra nada, que el mismo XPath con un nbsp sí encuentra el botón, que el texto
  crudo del elemento efectivamente contiene ese carácter, y que un locator por rol y
  texto visible encuentra y clickea el botón sin que haga falta saber nada de esto.
- `/classattr`: tres botones con el mismo texto visible ("Button"), cada uno con varias
  clases CSS a la vez (`btn class1 btn-success btn-test`, `btn class2 btn-warning
  btn-test`, `btn class3 btn-primary btn-test`), verificando que un XPath que compara el
  atributo `class` completo contra un único valor no encuentra ninguno de los tres, que
  un selector CSS por clase sí encuentra exactamente el botón correcto, que clickearlo
  dispara un `alert` nativo con el texto exacto que distingue a ese botón de los otros
  dos, y que clickear cualquiera de los otros dos no dispara ningún diálogo.
- `/alerts`: tres botones (Alert, Confirm, Prompt) que abren diálogos nativos del
  navegador, verificando el mensaje exacto de cada uno, que aceptar o cancelar el
  Confirm dispare, un segundo después, un SEGUNDO `alert` con "Yes" o "No" según la
  respuesta, que aceptar el Prompt con un texto dispare ese mismo texto en el segundo
  alert ("User value: ..."), y que cancelarlo lo reemplace por "no answer" en vez de un
  valor vacío.
- `/shadowdom`: un componente `<guid-generator>` (Custom Element con
  `attachShadow({mode: "open"})`) que vive en un shadow root propio, fuera
  del documento principal, verificando que `page.locator("#editField")` lo
  encuentra igual que a cualquier otro elemento mientras que
  `document.querySelector("#editField")` desde el documento global no ve
  nada, que el botón de generar carga un valor con formato de GUID válido en
  el input, que dos clicks seguidos dan dos GUIDs distintos, y que el botón
  de copiar al clipboard dispara un error real de la página en este deploy
  puntual en vez de copiar nada.
- `/scrollbars`: un botón ubicado dentro de un contenido de 600x300 recortado
  por un contenedor de 300x150 con scroll propio, verificando que la posición
  real del botón cae afuera del rectángulo visible del contenedor en los dos
  ejes a la vez, que `is_visible()` de Playwright no detecta ese recorte y
  sigue dando `True`, que clickearlo sin ningún scroll manual previo escrolea
  el contenedor automáticamente en ambos ejes antes de clickear, y que
  `force=True` -- que bypassea otras verificaciones de "actionability" --
  sigue escrolleando igual, porque ese paso no depende de `force`.
- `/verifytext`: un `<span>` cuyo texto visible en pantalla ("Welcome
  UserName!") no es el mismo string que su nodo de texto crudo del DOM --
  tiene un `<span>` anidado alrededor de "UserName" y espacios/saltos de
  línea de más que el navegador normaliza al renderizar --, verificando que
  un XPath de igualdad exacta (`//span[.='Welcome UserName!']`) no encuentra
  nada, que la misma comparación con `normalize-space()` sí encuentra
  exactamente ese span, que `get_by_text(exact=True)` de Playwright coincide
  con el mismo elemento, y que la variante sin `exact` -- que busca la frase
  como substring en toda la página -- también matchea, sin ninguna relación
  con lo que hay que automatizar, los dos bloques `<code>` de la propia
  tabla "Does not work / Works" que imprimen el enunciado de la página como
  texto plano.
- `/sampleapp`: un formulario de login donde cualquier nombre de usuario no
  vacío junto con la password `pwd` loguea con éxito, verificando el mensaje
  de bienvenida con el nombre ingresado, que una password incorrecta y un
  usuario vacío (con la password correcta) dan el mismo mensaje de error y
  limpian los dos campos, que el mismo botón pasa de "Log In" a "Log Out" al
  loguearse y que clickearlo de nuevo ya logueado revierte todo el estado al
  original, y que el id real de los campos de usuario y contraseña no es un
  valor fijo: no existe apenas carga la página y cambia otra vez en cada
  recarga.
- `/clearinput`: nueve campos distintos (ocho controles de formulario --
  texto, textarea, password, email, number, search, url, tel -- y un `<div
  contenteditable>`) precargados con texto, verificando que `fill("")`
  limpia por igual a los ocho controles estándar, que ese mismo método
  también está permitido sobre el `contenteditable` aunque no sea un
  control de formulario, que `input_value()` -- la forma correcta de leer
  un control estándar -- falla explícitamente sobre el `contenteditable`
  porque no tiene `.value`, que el label de estado de la página cuenta a
  los nueve campos como vacíos después de limpiarlos a todos y a uno solo
  como pendiente si se deja alguno sin tocar, y que `inner_text()` sobre el
  `contenteditable` ya limpio no da un string vacío como podría esperarse.
- `/upload`: un uploader de documentos que la página monta dentro de un
  `<iframe src="/static/upload.html">` sin id ni title, con un input
  `#browse` oculto detrás de un botón "Browse files" y una zona de
  drag&drop sobre el mismo contenedor. Seleccionar un archivo lo agrega a
  una lista (`.file-item`) y a un contador de texto ("N file(s)
  selected"), verificando que una segunda selección sobre el mismo input
  **acumula** sobre la anterior en vez de reemplazarla -- el estado de
  React junta `[...anteriores, ...nuevos]` -- y que eliminar un archivo
  del medio (un `<svg>` sin rol ni `<button>` detrás, clickeable solo con
  mouse) no afecta a los demás, mientras que eliminar el último devuelve
  la página a su estado inicial exacto (sin `.file-list`, sin el texto de
  éxito, sin la clase `active` del contenedor). El input declara
  `accept=".pdf,.docx,.pptx,.txt,.xlsx"` y el texto de la página promete un
  límite de 15MB, pero ninguno de los dos es una validación real: son solo
  un filtro para el selector nativo del sistema operativo, así que un
  archivo con otra extensión agregado vía `set_input_files()` (que no pasa
  por ese selector) entra igual, sin ningún error. Un último test suelta
  un archivo por drag&drop armando un `DataTransfer` real con un
  `evaluate_handle()` dentro del propio iframe y disparando el evento
  `drop` a mano, confirmando que ese camino cae en el mismo handler que
  "Browse files" y deja la página en el mismo estado.

**Desafíos técnicos resueltos:**
- `is_visible()` de Playwright no es un sinónimo de "el usuario lo ve": solo mira el
  layout (bounding box) y los estilos `visibility`/`display`. Un botón con
  `opacity: 0` o movido a `position: absolute; left: -9999px` sigue dando
  `is_visible() == True`, porque conserva tamaño y `visibility: visible` -- son
  técnicas que esconden algo a simple vista sin que Playwright las detecte. El único
  caso que de verdad lo engaña es el que no toca ningún estilo del botón: superponerle
  otro elemento encima. `is_visible()` no mira qué hay delante, así que también da
  `True`, pero ahí un click real sí choca con esa capa y termina en timeout de
  "actionability" en vez de llegar al botón -- la única forma de confirmar la
  superposición no es leer un estado, es intentar clickear y ver que falla.
- `display: none` sí saca al elemento del flujo de layout (`bounding_box()` devuelve
  `None`); `visibility: hidden` y ancho 0, en cambio, conservan un bounding box pero
  Playwright los trata igual como no visibles -- dos resultados iguales
  (`is_visible() == False`) por razones de DOM distintas.
- El botón "Hide" depende de un handler de jQuery cargado desde un CDN externo
  (`code.jquery.com`). Si esa descarga no llega a tiempo, el click no dispara nada y
  `$` queda indefinido sin ningún error visible en el test -- solo se nota después,
  esperando en vano un cambio que nunca iba a pasar. La solución espera explícitamente
  a que `$` esté definido antes de clickear, y recarga la página si no llega a
  tiempo, en vez de asumir que la carga de scripts externos nunca falla.
- La capa que tapa al botón superpuesto se posiciona con jQuery `.position()` dentro
  del mismo handler de click: justo después del click, ese cálculo a veces todavía no
  corrió y la capa queda en su estado inicial (altura 0) por un instante. El test
  espera explícitamente a que la capa tenga altura real antes de afirmar nada sobre
  la superposición, en vez de asumir que el click ya dejó todo listo.
- `/click` filtra el evento de click en su propio handler con la condición
  `event.screenX > 0`: un click sintético disparado desde JavaScript
  (`elemento.click()`) no trae coordenadas de pantalla reales -- queda en
  `screenX == 0` -- y el handler lo descarta en silencio, sin lanzar ningún
  error que delate que "no pasó nada". `locator.click()` de Playwright, en
  cambio, dispara el click a través del protocolo de DevTools como un evento
  de mouse físico de verdad, con coordenadas reales, y sí pasa el filtro. El
  test prueba las dos formas sobre el mismo botón para dejar esa diferencia
  documentada en código, no solo en la descripción de la página.
- `/dynamictable` no usa un `<table>` HTML ni un plugin de JS como la tabla
  ordenable de `/tables`: son `<div>` con atributos ARIA (`role="row"`,
  `role="columnheader"`, `role="cell"`), y tanto el orden de las columnas
  como el de las filas se vuelve a tirar al azar en cada recarga, salvo la
  columna del nombre de proceso, que siempre queda primera. Un locator por
  índice fijo (`.nth(1)` para "la columna de CPU") funciona en la primera
  carga y falla en la siguiente sin ningún aviso, porque sigue devolviendo
  una celda real, solo que de otra columna. La solución es preguntarle a los
  propios encabezados en qué posición está "CPU" antes de leer la celda, en
  vez de asumir una posición. Dos tests aparte confirman que el supuesto que
  obliga a esa solución es real: hacen varias recargas y verifican que el
  orden efectivamente cambió al menos una vez, para no quedarse validando
  contra una sola distribución posible por casualidad.
- `/progressbar` calcula el delay entre pasos una sola vez por cada click en
  Start (al azar entre 0 y 499ms) y lo reusa en los ~50 pasos que faltan
  hasta el 75% -- en el peor caso, llegar del 25% al 75% puede tardar más de
  24 segundos. Un timeout corto confundiría ese caso límite, real y válido,
  con una falla de la página, así que el test espera con un margen generoso
  en vez de asumir un ritmo fijo. Además, el primer incremento no sigue ese
  delay random: está programado con un `setTimeout` fijo de 1000ms, separado
  del resto -- eso permite un test 100% determinístico (Start seguido de
  Stop sin ninguna espera siempre cae en esa ventana fija) en un desafío que
  por diseño es aleatorio. Por último, el propio label de resultado de la
  página trata el 25% como "todavía no arrancó" (`ratio == 25 ? "n/a" :
  ratio - 75`) en vez de mostrar `-50`: asumir la resta sin leer el código
  fuente hubiera hecho fallar ese test determinístico contra el sitio real.
- `/mouseover` está diseñada a propósito para reproducir el "stale element
  problem" de Selenium: el handler de `onmouseenter` no modifica el `<a>`
  original, lo clona (`cloneNode`), le cambia atributos al clon y reemplaza
  el nodo viejo por el nuevo con `removeChild`/`appendChild`. Guardar una
  referencia al elemento con `page.query_selector()` (el equivalente de
  Playwright a un `WebElement`) y clickearla después del hover falla con
  "Element is not attached to the DOM", porque esa referencia sigue
  apuntando al nodo que ya no existe en el documento -- confirmado
  explícitamente leyendo `el.isConnected` antes de intentar el click, no
  solo capturando la excepción. Un `Locator` no tiene este problema porque
  no guarda un nodo: se vuelve a resolver contra el DOM actual en cada
  acción, así que dos `.click()` seguidos sobre el mismo `Locator` -- el
  escenario que la página pide probar explícitamente -- siempre encuentran
  el clon vigente y suben el contador de a uno por click, sin perder
  ninguno.
- La página describe el segundo link ("Link Button") como uno que "se
  reemplaza con uno idéntico" al pasarle el mouse, a diferencia del primero
  (que cambia de título). Leyendo el código fuente, `linkButtonActive()` le
  cambia la clase a `text-warning` igual que al primero -- la única
  diferencia real contra el primer link es que el título no cambia
  (`title="Link Button"` se mantiene en las dos versiones). "Idéntico"
  describe el título, no el resto del clon, y el test lo verifica
  explícitamente en vez de asumir la descripción de la página al pie de la
  letra.
- El id de `/dynamicid` es un UUID (`4e044870-4ee7-...`), que casi siempre
  arranca con un dígito. Un selector CSS de id no puede empezar con un
  dígito sin escaparlo: interpolar el id crudo en un locator tipo
  `page.locator(f"#{id}")` no "no encuentra nada" cuando ese id ya no
  existe tras recargar -- tira directamente un `SyntaxError` de selector
  inválido, porque `#4e04...` ni siquiera es CSS válido. El test confirma
  esa ausencia con un selector de atributo (`[id="..."]`) en su lugar, que
  no tiene esa restricción.
- `/ajax` no simula el delay en el cliente: el botón llama a `/ajaxdata`, un endpoint
  real del servidor que tarda 15 segundos exactos en responder antes de que el
  callback de `$.get()` inserte el `<p>` con el resultado -- confirmado midiendo la
  respuesta directamente con `curl` antes de escribir el test. Un timeout por
  defecto de Playwright (5 segundos) falla ahí siempre, no por flaky: el test espera
  la etiqueta con un timeout explícito por encima de esos 15 segundos reales, en vez
  de asumir que todo delay de AJAX es cosa del cliente.
- `/clientDelay` y `/ajax` se ven y se comportan idéntico desde afuera: mismo
  botón, mismo spinner, los mismos 15 segundos de espera antes de que aparezca el
  texto. La diferencia está en qué pasa por detrás. `/ajax` dispara un
  `$.get("/ajaxdata")` real, un pedido de red que un servidor tarda 15 segundos en
  responder. `/clientDelay`, en cambio, llama a `CreateLabel()`, que no pide nada a
  ningún servidor: programa el mismo texto con un `setTimeout(fn, 15000)` del propio
  navegador. Confirmado capturando los eventos `request` de Playwright durante la
  espera: en `/clientDelay` el único pedido que se dispara es el de una fuente de
  ícono ya en caché, ninguno de tipo `xhr` ni `fetch` -- a diferencia de lo que
  pasaría en `/ajax`, donde el pedido a `/ajaxdata` sí aparecería en esa misma
  lista. Dos páginas que un test visual no podría distinguir, pero que son dos
  problemas de automatización distintos: esperar una respuesta de servidor no es lo
  mismo que esperar a que el navegador termine de ejecutar su propio JavaScript.
- `/loaddelay` no simula nada en el navegador: medido directamente con
  `curl -w "%{time_total}"` antes de escribir el test, el servidor tarda
  ~5 segundos exactos en mandar el documento HTML completo, así que
  `page.goto()` queda bloqueado todo ese tiempo y recién devuelve el control
  cuando la página ya terminó de cargar -- por eso el botón ya está visible
  apenas vuelve `goto()`, sin ningún `wait_for` extra. Es el mismo síntoma
  visible que `/clientDelay` (una espera de varios segundos antes de ver
  contenido) pero por una causa opuesta a las de `/ajax` y `/clientDelay`:
  ahí la página carga instantánea y el delay llega recién después de un
  click (vía red real o `setTimeout` del navegador); acá el delay es previo
  a que la página exista para el navegador. Confirmado también capturando
  eventos `request` durante la navegación: ninguno es `xhr` ni `fetch`,
  porque no hace falta ninguna llamada aparte -- todo el retraso va en la
  respuesta del propio documento.
- El HTML de `/nbsp` escribe el texto del botón como `My&nbsp;Button`, que un
  navegador renderiza exactamente igual que "My Button" con espacio normal -- no hay
  ninguna diferencia visual que delate el problema. Un XPath `//button[text()='My
  Button']` escrito con el espacio que se ve en pantalla compara contra el string
  literal `"My Button"` carácter por carácter, y `\xa0 != 0x20`, así que no encuentra
  nada aunque el botón esté ahí. `locator.text_content()` confirma la causa exacta:
  el string real devuelto es `'My\xa0Button'`. El motor de texto propio de Playwright
  (el que usan `get_by_text()` y `get_by_role(name=...)`), a diferencia de XPath,
  normaliza nbsp a espacio común antes de comparar -- por eso un locator por rol y
  texto visible encuentra el mismo botón sin que el test necesite saber que ese
  espacio es distinto, mientras que el XPath literal del enunciado de la página sigue
  fallando tal como está escrito.
- `scroll_into_view_if_needed()` de Playwright no resuelve el caso de
  `/overlapped`: confirmado con `bounding_box()` antes y después de llamarlo,
  no mueve el scroll del contenedor interno un solo píxel, porque Playwright
  solo escrolea si el elemento no intersecta el viewport -- y `#name` ya es
  parte del viewport visible, lo que lo tapa es otro elemento encima, no un
  recorte de pantalla. `fill()` sobre ese input "funciona" sin error ninguno
  (el campo pasa el chequeo de actionability de Playwright, que no mira qué
  hay delante), pero la propia página detecta la superposición por su
  cuenta: un listener de `input` calcula el punto central del campo con
  `getBoundingClientRect()` y pregunta con `elementFromPoint()` qué elemento
  hay ahí, y mientras la respuesta sea el `<div>` gris en vez del input, borra
  el valor que se acababa de escribir. La solución real es forzar el scroll
  del contenedor con JavaScript (`el.evaluate("el => el.scrollIntoView()")`),
  que sí reubica al input fuera del área que tapa el div -- un caso donde el
  método de Playwright pensado justamente para esto no alcanza, y hay que
  bajar un nivel más.
- El atributo `class` de `/classattr` no es un valor único: es una lista de tokens
  separados por espacio (`btn class3 btn-primary btn-test`). Un XPath que compara el
  atributo completo con `@class='btn-primary'` -- el propio ejemplo que la página
  muestra como "esto no funciona" -- exige una igualdad exacta de todo el string, así
  que nunca encuentra el botón aunque `btn-primary` sea una de sus clases reales. Un
  selector CSS por clase (`button.btn-primary`), en cambio, busca dentro de la lista
  completa de tokens, no un match exacto del atributo entero. El `get_by_role()` por
  nombre visible tampoco sirve para distinguir el botón correcto acá: los tres
  muestran "Button" (el nombre accesible normaliza y recorta los espacios de más que
  tiene el tercero en el HTML), así que el único diferenciador real es la clase. El
  handler de la página (`event.target.className.indexOf("btn-primary")`) confirma que
  el criterio del propio sitio también es por clase, no por texto ni por posición: el
  test lo verifica clickeando los tres botones por separado y comprobando que solo uno
  dispara el `alert`.
- `/overlapped`: un input (`#name`) dentro de un contenedor con scroll interno
  (`overflow-y: scroll`), parcialmente tapado por un `<div>` gris posicionado de forma
  absoluta encima suyo, verificando que escribir en el campo sin escrollarlo antes a la
  vista termina con el campo vacío, que escrollarlo primero hace que el texto quede
  cargado, y que ese mismo scroll también libera a `#subject` (que arranca más abajo
  en el contenedor).
- `/hiddenlayers`: un botón verde que, al clickearlo, hace aparecer un botón azul
  superpuesto exactamente en el mismo lugar (mismo `bounding_box()`), confirmado por
  `ClickEventHandler` agregando un nuevo `.spa-view` con z-index más alto dentro del
  mismo contenedor `position: relative`. Un segundo click normal de Playwright sobre
  el locator del botón verde ya tapado no clickea a ciegas lo que haya debajo: el
  chequeo de actionability exige que el punto reciba eventos de puntero, y como el
  azul está encima, el click reintenta hasta el timeout sin dispararse nunca. Forzar
  ese click (`force=True`) tampoco "engaña" a la página para tratarlo como un click en
  el verde: el evento se dispara en esas coordenadas, pero el navegador resuelve el
  `target` real por hit-testing contra lo que hay ahí en ese momento, y el propio
  handler de la página lo confirma logueando "Blue button pressed", no "Green button
  pressed". La forma correcta de automatizar el escenario -- el que la propia página
  describe como "make sure that green button can not be hit twice" -- no es forzar el
  locator viejo, sino clickear el locator del elemento vigente (`#blueButton`), que
  pasa el chequeo de actionability sin problema porque de verdad es el tope del stack.
- `/textinput`: un botón cuyo texto cambia al valor escrito en un input, pero solo si
  el navegador considera que el campo fue editado de verdad, no por cualquier forma de
  llenarlo. Depende de dos variables globales que la página actualiza por separado
  (`document.NewButtonNameI` en cada evento `input`, `document.NewButtonNameC` en cada
  evento `change`) y solo cambia el botón cuando, al clickearlo, las dos coinciden.
  `fill()` no dispara `change` por sí mismo -- confirmado leyendo
  `document.NewButtonNameC` justo después de un `fill()` sin haber clickeado nada
  todavía, que da `None` -- pero sí deja el campo marcado como "editado" para el
  navegador, así que el `change` real llega recién al perder el foco, que es lo que
  hace el propio click del botón, y con el valor correcto. El tipeo físico
  (`press_sequentially()`) llega al mismo resultado por el mismo motivo. Asignar
  `.value` por script en vez de con `fill()` no deja al campo marcado como "editado":
  perder el foco después no dispara ningún `change` nativo, y el botón se queda con su
  texto original. Un evento `input` disparado a mano con `dispatchEvent()` sí
  actualiza `NewButtonNameI` (el handler no distingue de dónde vino el evento), pero
  tampoco pasa por ninguna API real de edición de texto: el `change` nativo al perder
  foco nunca llega y `NewButtonNameC` queda `undefined`. Esto separa dos cosas que a
  simple vista parecen la misma: si un evento `input`/`change` se disparó, y si el
  navegador considera que el campo fue editado por el usuario a los fines de un
  `change` nativo posterior -- lo primero no implica lo segundo. Por último, disparar
  `input` y `change` a mano pero con valores distintos entre sí tampoco actualiza el
  botón: el handler exige que ambas variables coincidan, no solo que existan.
- `/alerts` no deja ningún rastro en el DOM de qué pasó: a diferencia de
  `/javascript_alerts` (DesafiosPlaywright), acá Confirm y Prompt no escriben ningún
  resultado en una página -- lo único que producen es un SEGUNDO `alert()` que la
  propia página dispara con `setTimeout(fn, 1000)` recién después de responder al
  primero. Un `page.once("dialog", ...)` como el que alcanza para `/javascript_alerts`
  se queda corto acá: hay dos diálogos por interacción, no uno, así que el test
  registra el handler con `page.on()` (no `once`) para capturar ambos, y lo saca
  explícitamente con `page.remove_listener()` al final de cada caso para no dejarlo
  pegado. Como el segundo diálogo llega después de que el primer `click()` ya
  retornó, hace falta un `page.wait_for_timeout()` posterior antes de poder leer la
  lista de diálogos capturados -- no hay ningún elemento al que hacerle `expect()`
  que resuelva la espera por sí solo. El valor del Prompt cancelado tampoco es un
  string vacío: el propio JS de la página reemplaza el `null` que devuelve
  `dialog.dismiss()` por el string `"no answer"` antes de mostrar el segundo alert,
  así que cancelar y aceptar con un campo vacío no dan el mismo resultado.
- `/shadowdom` mete el input y los dos botones dentro de un shadow root
  abierto (`attachShadow({mode: "open"})`) de un Custom Element
  (`<guid-generator>`), no en el `<body>` del documento. Confirmado con
  `document.querySelector("#editField")` ejecutado por `page.evaluate()`
  desde el documento principal: devuelve `null`, porque las APIs nativas del
  DOM no atraviesan el límite de un shadow root por default. `page.locator()`
  de Playwright sí lo encuentra con el mismo selector CSS de toda la vida
  (`#editField`), sin ninguna sintaxis especial ni tener que pedir
  `shadowRoot` a mano -- a diferencia de Selenium clásico, donde hay que
  resolver el `shadow-root` como un paso explícito antes de poder buscar
  dentro. El enunciado de la propia página pide comparar el valor del
  clipboard contra el input después de clickear "copiar", pero contra este
  deploy puntual (servido por `http://`, no `https://`) eso no se puede
  cumplir: la Clipboard API ni siquiera existe ahí, confirmado con
  `typeof navigator.clipboard === "undefined"` antes de clickear nada -- no
  es un permiso denegado (`context.grant_permissions()` no cambia nada,
  probado explícitamente), es que el navegador no expone esa API fuera de un
  contexto seguro (https o localhost). El handler de la página llama a
  `navigator.clipboard.writeText(...)` sin ningún `try/catch` alrededor, así
  que el click no falla en silencio: dispara un error real de la página,
  capturado con `page.on("pageerror")`, con "writeText" en el mensaje. El
  test verifica ese error real en vez de simular el escenario completo que
  la página describe, que en este deploy es directamente imposible de
  automatizar tal como está escrito.
- `/scrollbars` recorta un botón fuera del área visible de un contenedor de
  300x150 con scroll propio (su contenido real mide 600x300), así que su
  posición de página cae afuera del rectángulo visible en los dos ejes a la
  vez -- y aun así `is_visible()` sigue dando `True`, porque solo mira
  layout y estilos del elemento mismo, no si un ancestro con `overflow`
  lo está recortando. A diferencia de Selenium, donde este caso clásico
  exige un `scrollIntoView()` manual antes de clickear (o falla
  directamente), el paso de "actionability" de `locator.click()` de
  Playwright escrolea el contenedor más cercano por su cuenta, en ambos
  ejes, antes de clickear -- confirmado leyendo `scrollLeft`/`scrollTop`
  del contenedor antes y después del click, sin ningún scroll manual de
  por medio. Ese scroll además es un paso aparte de las demás
  verificaciones de "actionability" (visible, habilitado, estable, que
  nada más reciba el evento): `force=True`, que sí bypassea esas otras,
  sigue escrollando igual.
- `/verifytext` tiene, dentro de `div.bg-primary`, un único
  `span.badge-secondary` con el markup `Welcome <span>UserName</span>!`
  envuelto en indentación y saltos de línea propios del HTML fuente. El
  string-value de XPath de ese span (`.`) concatena el texto de todos sus
  nodos descendientes tal cual están en el markup, así que
  `//span[.='Welcome UserName!']` no es igual, carácter a carácter, al
  resultado -- confirmado leyendo `text_content()` del propio elemento,
  que devuelve la frase rodeada de espacios y saltos de línea en vez del
  string limpio. `normalize-space()` colapsa ese espacio en blanco interno
  y recorta los extremos antes de comparar, y encuentra el span sin
  ambigüedad porque es el único elemento de toda la página cuyo texto
  normalizado es exactamente esa frase. `get_by_text(exact=True)` de
  Playwright se comporta igual que `normalize-space()` -- normaliza
  espacios antes de comparar -- y coincide con el mismo span, sin que el
  test necesite escribir ningún XPath. La variante sin `exact` (substring,
  sin acotar a ninguna sección) es la que expone el caso más interesante:
  la propia tabla "Does not work / Works" de la página imprime las dos
  expresiones XPath del enunciado como texto plano dentro de bloques
  `<code>`, y ese texto también contiene, de forma literal, la frase
  "Welcome UserName!" -- un locator por texto flexible sin acotar a la
  sección correcta encuentra 3 elementos en vez de 1, confirmado leyendo
  el `tagName` de cada coincidencia (`CODE`, `CODE`, `SPAN`), y dos de
  ellos son justamente el enunciado que describe el problema, no el
  elemento a automatizar. Acotar el locator al contenedor `div.bg-primary`
  de la sección "Playground" -- en vez de perseguir una condición de texto
  más estricta -- alcanza para que incluso la variante sin `exact=True`
  vuelva a dar 1 sola coincidencia.
- `/sampleapp` manda un HTML donde los inputs de usuario y contraseña tienen
  literalmente `id="username"` e `id="password"` -- confirmado pidiendo la
  página con `requests`, sin ejecutar ningún JavaScript. Pero un `<script>`
  inline, ubicado más abajo en el mismo documento, le asigna a cada uno un
  GUID al azar como nuevo id apenas el parser llega a esa línea -- antes de
  que Playwright termine de cargar la página y devuelva el control tras
  `goto()`. Un locator por `#username` no encuentra nada desde el primer
  momento, y ni copiando el GUID vigente alcanzaría para el día siguiente:
  se recalcula en cada recarga, confirmado comparando el id antes y después
  de un `page.reload()`. El atributo `name` (`UserName`/`Password`), que ese
  script nunca toca, es el único identificador estable entre cargas. El
  botón de login tampoco distingue entre dos elementos: es el mismo
  `<button id="login">` el que pasa a actuar como logout con solo cambiar
  una variable interna (`loggedIn`) y su propio texto visible, así que el
  test clickea ese mismo locator en los dos sentidos en vez de buscar un
  botón de logout que no existe como tal.
- `/clearinput` tiene un `<div contenteditable>` entre sus nueve campos, y
  `fill("")` de Playwright lo acepta igual que a un `<input>` o
  `<textarea>` -- es el tercer tipo de elemento que ese método admite --,
  pero deja adentro un `<br>` huérfano en vez de un elemento vacío de
  verdad (confirmado leyendo `innerHTML` después: queda `<br>`, no `""`).
  `text_content()`, que es lo que la propia página usa para decidir si el
  campo está vacío, ignora ese `<br>` y da `""`; `inner_text()` -- el texto
  tal como se renderiza, que sí respeta los saltos de línea -- da `"\n"`,
  no un string vacío. Una verificación escrita con `inner_text()` en vez de
  `text_content()` fallaría ahí aunque el campo esté, a todo efecto
  práctico y según la propia página, limpio. Además, `input_value()` --
  la forma de leer los otros ocho campos -- no sirve para este: tira un
  error explícito porque un `<div>` no tiene `.value`, aunque sea
  contenteditable.
- Los 18 Page Objects de esta suite heredaban de `BasePage` tipado, pero sus
  propios métodos no: parámetros como `texto`, `valor` o `id_buscado` sin
  anotar, y métodos que devuelven un `Locator`, un `float`, un booleano o
  directamente nada sin declararlo. Se tipan los 69 métodos que faltaban en
  los 18 archivos, sin tocar ningún locator ni ninguna aserción -- el mismo
  refactor que ya se había hecho en `DesafiosPlaywright` y `TestX`, acá
  completando la tercera suite de UI del repo. Dos casos puntuales
  (`DynamicTablePage._porcentaje_a_float` y `ProgressBarPage.resultado_numerico`)
  usaban `re.search(...).group()` encadenado sin chequear que el patrón
  matcheara -- `mypy` marca esa cadena como un error porque `re.search()`
  puede devolver `None`, así que se separó en una variable con un `assert`
  explícito en el medio, sin cambiar el resultado en el camino real donde
  el patrón siempre matchea. Verificado corriendo los 80 tests de la suite
  dos veces seguidas antes de commitear.
- Los ~80 tests de esta suite repetían, como primeras dos líneas de cada
  función, instanciar el Page Object correspondiente y navegar con
  `page.goto(f"{BASE_URL}/<ruta>")` -- la misma URL fija para todos los
  tests de un mismo archivo, copiada y pegada en cada uno. Se agregó un
  `conftest.py` con 18 fixtures (una por Page Object: `click_page`,
  `dynamic_id_page`, `sample_app_page`, etc.), cada una navegando una sola
  vez y devolviendo el Page Object ya listo para usar. Quedaron afuera a
  propósito los tests que necesitan algo distinto de "navegar y listo":
  los que miden el tiempo que tarda el propio `goto()` (`/loaddelay`), los
  que registran un listener de red o de diálogo antes de navegar para no
  perderse el primer evento, y el único test que navega dentro de un loop
  (`/dynamictable`, para comparar varias cargas entre sí) -- esos siguen
  instanciando el Page Object a mano, porque forzarlos a la fixture les
  cambiaría el comportamiento, no solo el estilo. 73 de los 80 tests
  pasaron a usar la fixture; los otros 7 quedaron como estaban.
  Verificado corriendo los 80 tests de la suite dos veces seguidas antes de
  commitear.
- El pool de casos nuevos (the-internet, UI Testing Playground, SauceDemo, ReqRes/Restful
  Booker) ya está cubierto en su totalidad. Los 18 Page Objects de esta suite ya tenían
  tipado explícito desde antes (ver el ítem anterior), pero el `conftest.py` con las 20
  fixtures que entregan cada Page Object ya navegado, y las ~75 funciones `test_*` de los
  19 archivos de test, seguían sin anotar -- mismo refactor ya aplicado en DesafiosPlaywright,
  TestX, ReqResTest y RestfulBookerTest. El tipo de cada parámetro depende de qué fixture lo
  provee: `page: Page` para el nativo de Playwright, el Page Object correspondiente
  (`AjaxDataPage`, `AlertsPage`, etc.) para las fixtures propias de la suite, y `str` para
  `id_campo` en el único test parametrizado (Clear Input). Verificado corriendo los 93 tests
  de la suite dos veces seguidas sin ningún fallo.
- `/disabledinput`: un campo de texto y un botón llamado "Enable Edit Field with 5
  seconds delay", verificando que el campo arranca habilitado desde que carga la
  página -- pese a lo que promete el nombre del botón -- y que clickearlo hace
  justo lo contrario de lo que dice: lo deshabilita de inmediato (confirmado
  leyendo el propio label de estado, que pasa a "Input Disabled..."), y recién 5
  segundos reales después lo vuelve a habilitar ("Input Enabled..."). Mientras
  está deshabilitado, `fill()` reintenta contra el chequeo de actionability de
  "enabled" hasta agotar su timeout y falla sin escribir nada; un
  `expect().to_be_enabled()` reemplaza al `sleep(5)` a ciegas que pediría la
  consigna de la página. Una vez habilitado, `fill()` deja el valor puesto y
  dispara el evento `input`, pero el `onchange` que la página usa para
  actualizar el status -- "Value changed to: ..." -- no dispara hasta que el
  campo pierde el foco con `blur()`. Verificado corriendo los 98 tests de la
  suite tres veces seguidas sin ningún fallo.
- `/autowait`: una página armada específicamente para practicar la espera
  automática de Playwright, con un combobox que elige el tipo del elemento
  `#target` (botón, input, textarea, select, label) y cinco checkboxes
  (Visible, Enabled, Editable, On Top, Non Zero Size) que, al destildarse y
  tocar un botón "Apply", invierten esa propiedad puntual por una demora real
  (3, 5 o 10 segundos a elección) antes de que la propia página la restaure
  sola. El hallazgo más interesante no está en el enunciado: el objeto
  `options` que la página usa para recordar esas cinco banderas nunca
  inicializa la clave `nonzero` -- se crea recién cuando ese checkbox puntual
  dispara su propio evento `change` --, así que hasta que no se lo toca al
  menos una vez, `!options.nonzero` evalúa `true` (`undefined` es falsy) y la
  rutina que aplica los settings colapsa el elemento a un `bounding_box()` de
  0x0 en *cualquier* Apply, no solo cuando se destilda "Non Zero Size" a
  propósito -- confirmado destildando solo "Enabled" y leyendo el bounding box
  real antes de clickear, sin asumir nada por el nombre del checkbox que sí se
  tocó. El primer test deja ese colapso tal cual (botón disabled y sin área al
  mismo tiempo); el resto primero destilda y vuelve a tildar "Non Zero Size"
  sin cambiar su resultado -- para que la página registre esa clave de forma
  explícita -- y así poder aislar una sola propiedad por vez: "Visible"
  (oculto de verdad pero con el bounding box intacto), "On Top" (un
  `<div id="overlay">` nuevo, del mismo tamaño y posición exactos que el
  target, que intercepta el click en vez de tapar nada a la vista) y
  "Editable" sobre un `<input>` elegido por el combobox (queda `readonly`,
  que bloquea `fill()` igual que `disabled` bloquearía un `click()`). En
  todos los casos, un `click()`/`fill()` con poco margen (500ms) agota su
  propio timeout mientras la propiedad sigue invertida -- confirmado con
  `pytest.raises` antes de asumir que el mismo call con más tiempo va a
  funcionar --, y ese mismo `click()`/`fill()`, sin ningún `expect()` ni
  `sleep()` de por medio, reintenta solo hasta que Playwright considera al
  elemento actionable otra vez, justo cuando la página lo restaura. Verificado
  corriendo los 103 tests de la suite dos veces seguidas sin ningún fallo.
- `/scrolltoclick`: cuatro botones que piden cuatro formas distintas de no
  estar accesible de entrada -- uno fuera del viewport inicial de la página,
  uno dentro de un contenedor con su propio scroll interno, uno en un scroll
  anidado donde hay que scrollear primero el contenedor externo para que el
  interno entre en pantalla, y uno tapado por `visibility: hidden` que solo
  se revela al pasar el mouse por la fila que lo contiene. Lo interesante no
  es el escenario en sí sino cuánto de él ya viene resuelto: el chequeo de
  actionability que hace `click()` de Playwright incluye su propio
  `scrollIntoViewIfNeeded`, así que los primeros tres casos se clickean con
  un `click()` sin ayuda manual -- confirmado leyendo `scrollTop`/`scrollLeft`
  de cada contenedor antes y después del click, no solo que el botón haya
  quedado en verde. El cuarto caso rompe ese patrón a propósito: no es un
  problema de posición sino de estado CSS (`visibility: hidden` que depende
  de un `:hover` en el DOM), algo que ningún auto-scroll puede resolver por
  sí solo -- confirmado con un `click()` que agota su propio timeout antes de
  agregar el `hover()` explícito que de verdad lo desbloquea. Verificado
  corriendo los 108 tests de la suite dos veces seguidas sin ningún fallo.
- `/cssselectors`: una página de práctica de selectores CSS con seis
  secciones -- ID, clase, atributo, combinadores, `:nth-child` y
  visibilidad -- más tres niveles de shadow DOM anidados. El selector de
  clase (`.css-btn-group .css-btn`) agrupa a los tres botones por igual,
  pero el compuesto (`.css-btn.highlight`, sin espacio, dos clases en el
  mismo elemento) encuentra solo al tercero, que es el único que suma esa
  clase extra. El combinador adyacente (`+`) y el general (`~`) se
  distinguen con los mismos tres hermanos: el `<span>` final sí es
  adyacente al segundo párrafo (nada se interpone entre los dos), pero no
  al primero -- `.first-para + .following-span` no encuentra nada porque
  el hermano inmediato de `.first-para` es `.second-para`, no el span --
  mientras que `~` lo encuentra desde cualquiera de los dos sin importar
  la distancia. La sección de visibilidad tiene seis botones ocultos por
  seis mecanismos CSS distintos, y el algoritmo de `to_be_visible()` de
  Playwright no los trata a todos igual: `display:none` deja el elemento
  sin caja (`bounding_box()` da `None`) y `visibility:hidden` sí reserva
  su caja pero el estilo computado lo descalifica explícitamente, así que
  los dos cuentan como ocultos -- pero un padre `overflow:hidden` de
  tamaño cero, `opacity:0` y una posición a -9999px de la pantalla no
  cuentan para nada: el elemento conserva su propia caja con tamaño real
  y ningún `visibility:hidden` encima, así que Playwright los reporta
  como visibles aunque un usuario real no vea ninguno de los tres. La
  pseudo-clase `:visible` (propia de Playwright, no CSS estándar) filtra
  exactamente igual que `to_be_visible()`, pero no existe un `:hidden`
  complementario -- pedirlo explota con un `SyntaxError` real del motor
  de selectores, no con una lista vacía, y la forma correcta de negarlo
  es `:not(:visible)`. Encadenarla sola sobre un locator ya resuelto
  (`locator("button").locator(":visible")`) tampoco filtra ese conjunto:
  busca descendientes de cada botón que la cumplan, y un `<button>` no
  tiene hijos, así que siempre da cero sin importar cuántos de los seis
  sean realmente visibles -- la pseudo-clase tiene que ir pegada al
  selector de elemento en el mismo paso, no colgada en un `.locator()`
  encadenado aparte. Por último, tres custom elements anidados
  (`<css-outer-component>` → `<css-inner-component>` →
  `<css-deep-component>`) crean shadow roots abiertos uno dentro del
  otro: `page.locator("#shadow-btn-l3")` perfora los tres niveles sin
  nombrar ningún host intermedio, mientras que
  `document.querySelector()` del navegador no ve nada más allá del árbol
  liviano.
- `/select`: cinco controles `<select>` -- single-select por label y por
  value, uno cuyas opciones (`New York`, `Salt Lake City`, ...) usan un
  `\xa0` (non-breaking space) en vez de espacio común entre palabras, uno
  con dos values que comparten el mismo prefijo (`v3.0` y `v3.0-beta`) y
  dos multi-select, uno con tres opciones ya marcadas `selected` en el
  propio HTML. A diferencia del XPath de `/nbsp` -- que exige el carácter
  exacto --, `select_option(label=...)` sí normaliza el nbsp: un label
  con espacios comunes encuentra igual la opción "Salt Lake City" aunque
  su texto real use `\xa0` entre las tres palabras. La página promete
  "regex-based selection" pero `select_option()` no acepta un `Pattern`
  compilado como label -- lo rompe con un `TypeError`, no con un fallo
  silencioso --, así que la única forma real de seleccionar "por regex"
  es filtrar los `<option>` por texto con `.filter(has_text=...)`, leer
  el `value` de la que matchea y pasarle ese value a `select_option()`;
  sin anclas, ese mismo patrón matchea tanto "Release 3.0" como "Release
  3.0 Beta" porque el primero es substring literal del segundo. En el
  multi-select, pasarle una nueva lista de values a `select_option()` no
  suma a lo ya tildado: reemplaza por completo la selección anterior, así
  que las tres frutas preseleccionadas al cargar la página quedan todas
  destildadas apenas se elige una sola distinta.
- `/animation`: un botón que al apretar "Start Animation" le agrega la clase
  `spin` a otro botón (`animation: orbit 5s forwards` en CSS, ver
  `/static/style.css`), que lo deja orbitando durante 5 segundos exactos
  antes de que el propio `animationend` le saque esa clase, verificando que
  un `click()` normal sobre el botón en movimiento no clickea apenas se le
  pide: como parte de sus chequeos de actionability, Playwright espera a
  que el elemento esté "stable" (misma bounding box en dos frames
  consecutivos) antes de clickear, así que el click llega recién pasados
  esos 5 segundos reales (medido con `time.monotonic()`, no asumido) y con
  la clase `spin` ya sacada. `force=True` salta ese chequeo de estabilidad
  en particular -- a diferencia de `/autowait`, que cubre los otros cuatro
  chequeos de actionability (visible, habilitado, editable, que nada lo
  tape) pero no este -- y clickea al instante con el botón todavía
  orbitando, dejando registrado en el status el className real de ese
  instante con `spin` todavía puesto.
- `/frames`: dos iframes anidados (uno dentro del otro) que no existen en el
  HTML servido por el servidor -- un script los crea en runtime asignándoles
  `srcdoc` después de cargar la página -- con el mismo markup de cuatro
  botones repetido en los dos, pensados para practicar cuatro formas de
  ubicar el mismo tipo de elemento: por atributo `data-*`, por texto, por
  `name` y por XPath con clase. Igual que en `NestedFramesPage` de
  `DesafiosPlaywright`, hay que encadenar `frame_locator()` nivel por nivel:
  pedir el frame interno directo desde la página, sin pasar primero por el
  externo, no encuentra nada. Cada frame tiene su propio `#result` con el
  mismo id -- clickear en uno y confirmar que el resultado del otro queda
  intacto prueba que Playwright resuelve cada `frame_locator` contra su
  propio documento, no contra el primer nodo que matchea ese id en toda la
  página.
- `/geolocation`: a diferencia de `/geolocation` en `the-internet.herokuapp.com`
  (servida por HTTPS, donde otorgar el permiso y simular coordenadas en el
  contexto de Playwright funciona sin problema), esta página se sirve por
  HTTP. `navigator.geolocation` sigue presente -- no es que falte la API --
  pero el navegador exige un contexto seguro (HTTPS o `localhost`) antes de
  llegar a mirar ningún permiso: `context.grant_permissions(["geolocation"])`
  más `context.set_geolocation(...)`, llamados en cualquier momento sobre el
  contexto ya creado (no hace falta pasarlos como `browser_context_args` al
  crear el contexto), terminan en el mismo "unavailable" que sin otorgar
  nada. Pedirle a `getCurrentPosition()` el error crudo por JS, saltando el
  texto genérico que pinta la página, confirma el motivo real:
  `GeolocationPositionError.code == 1` (`PERMISSION_DENIED`) con un mensaje
  que habla de "secure origin", no de un permiso denegado por el usuario ni
  por Playwright -- dato que no se puede sacar mirando solo el DOM, porque
  ahí un permiso realmente denegado y un origen inseguro pintan exactamente
  lo mismo.
- `/upload`: el uploader no vive en el documento principal, sino dentro de un
  `<iframe>` sin `id` ni `title` -- el único de la página --, así que hay que
  ubicarlo con `page.frame_locator("iframe")` antes de poder tocar cualquiera
  de sus elementos, igual que en `FramesPage`. Simular el drag&drop fue la
  parte más delicada: Playwright no tiene una API de alto nivel para soltar
  archivos arrastrados desde fuera del navegador, así que hubo que construir
  un `DataTransfer` real con `new File([...], nombre, {type})` dentro del
  propio contexto JS del iframe (`locator.evaluate_handle()`, no
  `page.evaluate_handle()`: el `DataTransfer` tiene que crearse en el mismo
  frame donde se dispara el evento, o Playwright lo rechaza con "JSHandles
  can be evaluated only in the context they were created") y despacharlo a
  mano con `dispatch_event("drop", {"dataTransfer": ...})` sobre el
  contenedor. El botón de "Browse files" tampoco es un botón real: es un
  `<label for="browse">` que activa un `<input type="file" hidden>`, así que
  alcanza con `set_input_files()` sobre el input oculto sin necesidad de
  clickear ningún elemento visible.

Verificado corriendo los 155 tests de la suite dos veces seguidas sin ningún fallo.

```bash
cd UiTestingPlaygroundTest && python3 -m pytest -v
```

---

## SauceDemo — Login, carrito, eliminar productos, checkout completo, logout, ordenar productos y usuarios especiales

Tests de login (casos exitosos, errores y validaciones), agregado y eliminación de
productos del carrito, el flujo completo de compra, el cierre de sesión, el
ordenamiento del catálogo y los usuarios de prueba que SauceDemo ofrece a propósito
con bugs y comportamientos distintos, con Page Objects para el login, el inventario,
el carrito y el checkout.

**Cubre:**
- Ordenar el catálogo por precio (`lohi`, de menor a mayor, y `hilo`, de mayor a
  menor) con `standard_user`, verificando que el resultado coincide con la lista de
  precios ordenada numéricamente, y que dos productos con el mismo precio
  ($15.99) mantienen su orden relativo original en ambos sentidos
- Checkout de principio a fin: agregar un producto, ir al carrito, completar los tres
  pasos del checkout y llegar a la pantalla de confirmación
- Eliminar productos del carrito, tanto desde el botón "Remove" del propio catálogo
  (vuelve a mostrar "Add to cart" y baja el contador) como desde la lista del
  carrito (saca el producto de `.cart_item` y también baja el contador), confirmando
  que ambos caminos comparten el mismo estado: eliminar desde el carrito y volver con
  "Continue Shopping" deja el catálogo con el botón ya revertido, sin recargar la
  página. También que vaciar el carrito del todo hace desaparecer el badge en vez de
  dejarlo en "0"
- Verificación de que el impuesto (8% del subtotal) y el total se calculan de verdad, no
  son un texto fijo en la página
- Que el carrito queda vacío después de confirmar la compra
- Validación del formulario de checkout: continuar sin completar los datos personales
  muestra un error y no avanza de pantalla
- `problem_user`: las seis imágenes del catálogo apuntan al mismo archivo (contra
  `standard_user`, donde las seis son distintas), y el selector de orden no reordena
  la lista para **ningún** criterio -- ni "Name (Z to A)" ni ninguno de los dos
  órdenes por precio (contra `standard_user`, donde los tres sí reordenan
  correctamente)
- `performance_glitch_user`: el login se repite varias veces con sesiones nuevas para
  confirmar que el delay artificial de ~5 segundos es intermitente, no constante
- `error_user`: agregar los seis productos al carrito deja el contador en 3, no en 6,
  porque tres de los seis botones "Add to cart" no hacen nada al clickearse (ni su
  propio texto cambia a "Remove" ni suman al contador), siempre los mismos tres
  productos y nunca los otros tres (contra `standard_user`, donde agregar un producto
  sí suma al contador)
- Logout desde el menú hamburguesa: vuelve a la pantalla de login con el campo de
  usuario vacío, y la sesión queda realmente invalidada del lado cliente, no solo
  "oculta" -- ni volviendo con el botón atrás del navegador ni entrando de nuevo a
  `/inventory.html` a mano se puede ver el catálogo sin loguearse otra vez
- `locked_out_user`: nunca llega a entrar, pero el mensaje que recibe depende de si la
  contraseña puesta era la correcta o no -- con `secret_sauce` ve el mensaje específico
  de cuenta bloqueada, y con cualquier otra contraseña ve el mismo mensaje genérico de
  "usuario y contraseña no coinciden" que vería cualquier login inválido, sin ninguna
  mención al bloqueo. También se verifica que el botón "X" del mensaje de error lo
  cierra, algo que ningún test anterior de login había probado

**Desafíos técnicos resueltos:**
- El test que ya existía para `problem_user` solo probaba que "Name (Z to A)" no
  reordenaba el catálogo, y la descripción original del bug hablaba de ese criterio
  puntual. Probando los otros tres contra el sitio real antes de escribir el test de
  ordenar por precio, el `<select>` de orden tampoco reordena nada al elegir "Price
  (low to high)" ni "Price (high to low)": el bug no es específico de un criterio, es
  que el handler de cambio de orden no hace nada para ningún valor del `<select>` con
  este usuario. El test nuevo generaliza esa cobertura a los dos criterios de precio en
  vez de dar por sentado que solo afecta al que ya estaba probado.
- El catálogo tiene dos productos al mismo precio ($15.99: "Sauce Labs Bolt T-Shirt" y
  "Test.allTheThings() T-Shirt (Red)"), confirmado leyendo los precios reales antes de
  escribir el test. Comparar solo la lista de precios ordenada no alcanza para detectar
  un sort inestable que invirtiera el orden de los empatados entre `lohi` y `hilo` --
  numéricamente seguiría dando la lista correcta igual. El test de empate verifica por
  separado que esos dos nombres puntuales mantienen su orden relativo original en
  ambos sentidos, confirmando que el sort es estable y no solo numéricamente correcto.
- La versión actual de SauceDemo es una SPA (bundle servido con Vite): al hacer clic en
  "Checkout" o en "Continue", la URL cambia primero (`history.pushState`) y el
  componente de la página nueva recién se monta un instante después. Un locator
  consultado apenas se resuelve `wait_for_url()` a veces todavía encuentra el DOM de la
  página anterior -- por ejemplo, el formulario de datos personales devolvía `count()
  == 0` justo después de navegar a `/checkout-step-one.html`, porque el carrito
  seguía siendo lo único montado. La solución es esperar con `expect().to_be_visible()`
  sobre un elemento propio de la página nueva antes de interactuar con ella, en vez de
  confiar en que la URL ya implica que el contenido está listo. El mismo problema
  aparece al entrar al inventario con cualquier usuario: `wait_for_url()` por sí solo no
  alcanza, hace falta esperar a que el primer producto esté visible antes de leer nada.
- El impuesto que muestra el resumen de compra no es un 8% redondeado a ojo: es
  `round(subtotal * 0.08, 2)`. El test recalcula ese valor a partir del subtotal real
  que muestra la página en cada corrida, en vez de hardcodear un monto fijo, para que
  siga siendo válido si cambia el precio del producto usado en la prueba.
- Las imágenes "rotas" de `problem_user` no son imágenes caídas: las seis responden
  **200** y cargan con dimensiones reales (`naturalWidth`/`naturalHeight` distintos de
  cero), a diferencia del caso de `/broken_images` ya cubierto en DesafiosPlaywright. El
  bug es otro: el catálogo entero muestra el mismo archivo sin importar qué producto es,
  así que el test no verifica "que la imagen cargue" sino que las seis sean
  exactamente la misma, contra `standard_user` donde las seis son distintas entre sí.
- El delay de `performance_glitch_user` resultó no ser determinístico: midiendo 30
  logins seguidos contra el sitio real, el delay de ~5 segundos apareció en 21 de 30
  (70%), no en los 30. Un test que afirmara "este usuario siempre tarda más de 2
  segundos" sería flaky por diseño en el ~30% de corridas que caen rápidas. La solución
  es repetir el login varias veces con contextos nuevos (una sesión limpia por intento)
  y afirmar solo lo reproducible: que aparece al menos un login lento en varios
  intentos, sin exigir que todos lo sean. El cronómetro además tiene que envolver el
  `click()` del login entero, no solo el `wait_for_url()` posterior -- el delay ocurre
  durante la propia respuesta al click, así que medir después de que `login()` ya
  retornó siempre da un tiempo casi nulo, aunque el login en sí haya tardado 5 segundos.
- Las 29 funciones `test_*` de esta suite no tenían tipado explícito, a pesar de que sus
  propios Page Objects (`LoginPage`, `InventoryPage`, `CheckoutPage`) sí lo tenían desde
  antes y de que ReqRes/Restful Booker ya habían sumado tipado a sus funciones `test_*`.
  El tipo de cada parámetro depende de qué fixture lo provee: `page: Page` para el fixture
  nativo de Playwright, y `Callable[..., InventoryPage]`/`Callable[..., LoginPage]` para
  `inventory_as`/`login_as` de `conftest.py`, que no devuelven el Page Object directo sino
  una función que lo construye con el usuario pedido. El único test que depende de varios
  contextos de navegador en paralelo (`performance_glitch_user`) usa el fixture `browser`
  en vez de `page`, así que ese quedó tipado como `Browser`, no como los demás.
- Después de hacer logout, pulsar atrás en el navegador deja la barra de direcciones
  apuntando de nuevo a `/inventory.html`, pero eso no es que la sesión haya quedado
  "viva" en caché: la propia app detecta que no hay sesión y redirige sola a `/`, solo
  que esa redirección es asíncrona. Leer la URL o el contenido del DOM justo después de
  `go_back()` es flaky -- a veces se llega a ver `/inventory.html` en blanco, sin
  productos, a mitad de camino de la redirección todavía no terminada. La solución es
  esperar explícitamente con `wait_for_url()` a que la URL vuelva a `/` antes de afirmar
  nada, en vez de confiar en que `go_back()` ya deja todo resuelto.
- Entrar directo a `/inventory.html` sin haber hecho login nunca dispara el mismo
  chequeo del lado cliente que usa logout: no hace falta loguearse y desloguearse para
  probar la protección de la ruta, alcanza con navegar directo a la URL protegida.
- El id de cada botón "Add to cart" (`#add-to-cart-sauce-labs-backpack`, etc.) incluye
  el nombre del producto tal cual lo usa el sitio, y uno de los seis es
  `test.allthethings()-t-shirt-(red)` -- con puntos y paréntesis, caracteres que un
  selector CSS de id necesita escapar. `boton_agregar()` seguía armando un `#id` crudo
  porque ningún test anterior había tocado ese producto puntual; con él, Playwright
  tira `Unexpected token "allthethings("` al intentar clickear. La solución es un
  selector por atributo (`[id="..."]`) en vez de `#id`, que no necesita escapar nada
  por ir entre comillas.
- Confirmar cuáles de los seis productos fallan para `error_user` no se puede asumir
  por nombre: hubo que clickear los seis botones contra el sitio real y comparar el
  contador final contra el texto de cada botón uno por uno. Son siempre "Sauce Labs
  Bolt T-Shirt", "Sauce Labs Fleece Jacket" y "Test.allTheThings() T-Shirt (Red)" los
  que no responden, y siempre los otros tres los que sí -- no es aleatorio ni depende
  del orden en que se clickean.
- El botón que sí funciona no se puede re-consultar después del click para verificar
  que su texto cambió a "Remove": al clickearse, SauceDemo le cambia el `id` de
  `add-to-cart-...` a `remove-...`, así que el locator armado con el id original ya no
  encuentra nada. El test del producto sano verifica el contador del carrito en vez de
  releer el mismo botón, que alcanza para mostrar el contraste con los tres rotos sin
  depender de un locator que el propio sitio invalida.
- El bloqueo de `locked_out_user` no es un chequeo que corra antes que la validación de
  credenciales, sino después: probando a propósito con una contraseña incorrecta para
  ese mismo usuario, el sitio real nunca llega a mencionar el bloqueo y devuelve el
  mensaje genérico de credenciales inválidas, idéntico al de cualquier otro usuario mal
  escrito. El test de contraseña incorrecta confirma justamente esa ausencia de mención
  al bloqueo, no solo que "algún" error aparezca.
- `visual_user`: un sexto usuario de prueba de SauceDemo, distinto de los cinco ya
  cubiertos arriba, pensado para bugs *visuales* en vez de funcionales. Tiene tres fallas
  reales y reproducibles contra el sitio real, todas verificadas antes de escribir el
  test: la miniatura de "Sauce Labs Backpack" en el catálogo se reemplaza por un
  placeholder de 404 (`sl-404-...`) mientras las otras cinco cargan normal; los seis
  precios que muestra el catálogo no coinciden con los reales y además no son
  constantes -- se vuelven a generar al azar en cada carga de la página, confirmado
  pegándole tres veces seguidas y viendo seis valores distintos cada vez, así que el
  test solo puede afirmar que no coinciden con el catálogo real, no un valor fijo; y al
  abrir el detalle de esa misma mochila, el `src` de la imagen pasa a ser el correcto
  (a diferencia de la miniatura) pero su altura real en pantalla queda achatada, con
  una relación de aspecto distinta a la que ve `standard_user` con el mismo archivo.
- Eliminar un producto no esconde ni deshabilita el botón original: SauceDemo
  reemplaza el elemento entero, así que el `#add-to-cart-...` que existía antes del
  click deja de encontrarse por completo (`count() == 0`) y aparece un `#remove-...`
  nuevo en su lugar, no el mismo nodo con otro texto. Confirmado leyendo el DOM real
  antes de escribir el test, porque un `expect(...).to_be_hidden()` sobre el locator
  viejo da falso: no está oculto, no existe. Lo mismo pasa a la inversa al volver a
  agregarlo, y es la razón por la que `InventoryPage.boton_eliminar()` necesita su
  propio selector en vez de reutilizar `boton_agregar()` con otro texto esperado.
- El carrito es estado compartido entre `/inventory.html` y `/cart.html`, no algo que
  cada página recalcule leyendo la URL: sacar un producto desde la lista del carrito y
  volver al catálogo con "Continue Shopping" alcanza para que ese mismo producto ya
  aparezca con su botón de "Add to cart" en el inventario, sin recargar la página ni
  volver a loguearse. Verificado contra el sitio real antes de escribir el test,
  porque bien podría haber sido una vista derivada de la URL que recién se actualiza
  al navegar de nuevo.
- La misma carrera de SPA que ya afecta al checkout (la URL cambia por
  `history.pushState` antes de que el componente nuevo esté montado) aparece también
  al entrar al carrito: un `.count()` leído apenas después de `wait_for_url()` a veces
  todavía ve el DOM del inventario. A diferencia del resto de la suite, que resuelve
  esto con un `wait_for_url()` seguido de un `expect().to_be_visible()` sobre un
  elemento puntual, acá alcanza con `expect(cart.items).to_have_count(...)`: la propia
  aserción ya reintenta sola hasta que el carrito termina de montarse, sin necesitar un
  wait aparte.
- Trece tests repetían a mano el mismo bloque de tres líneas (crear el `LoginPage`,
  navegar y loguearse) para después operar sobre el inventario. Ahora `TestX/conftest.py`
  suma dos fixtures, `login_as` y `inventory_as`, que reciben el usuario y devuelven el
  Page Object ya logueado -- `inventory_as` además espera a que la navegación a
  `/inventory.html` termine antes de devolver el `InventoryPage`. Los dos tests que
  miden cuánto tarda el login en sí (`performance_glitch_user` y la aserción de
  velocidad de `standard_user`) se dejaron sin tocar porque necesitan cronometrar el
  `login()` directamente, no un helper que ya incluye la espera.

```bash
python3 -m pytest TestX -v
```

---

## API — ReqRes, Restful Booker y JSONPlaceholder

Tres APIs públicas con comportamientos distintos, que obligan a probar cosas distintas.

**ReqRes** — registro, login, creación, modificación y borrado de usuarios, con casos
negativos (registro sin email, sin contraseña).

**Restful Booker** — reservas con **autenticación por token**: el token se obtiene en un
fixture y se envía en la cookie de las operaciones que lo requieren.

**JSONPlaceholder** — CRUD completo.

**Cubre:**
- GET con verificación de status code, tipos de datos y estructura JSON
- POST con creación de recursos y verificación de status 201
- PUT para modificación de recursos existentes
- DELETE para eliminación
- Casos negativos (404 para recursos inexistentes)
- `pytest.mark.parametrize` para correr el mismo test con múltiples inputs
- Verificación de unicidad de IDs con `set()`
- Paginación: metadata (`page`, `per_page`, `total`, `total_pages`), que las páginas no
  se superpongan, que `per_page` recalcule `total_pages`, y qué devuelve pedir una
  página fuera de rango
- Filtros de Restful Booker (`GET /booking?firstname=...&lastname=...&checkin=...&checkout=...`):
  por nombre solo, por nombre y apellido combinados, sin coincidencias, y por rango de
  fechas de estadía
- Códigos de error específicos de Restful Booker: `/auth` con password incorrecta, con
  username incorrecto y sin credenciales (los tres casos devuelven 200, no 401/403), un
  `PUT` sin token y uno con un token inventado (ambos 403, confirmando que la API valida
  el contenido del token y no solo que la cookie exista), y una reserva pedida con un id
  no numérico (404, el mismo que un id numérico inexistente)
- Códigos de error específicos de ReqRes sobre su propio `x-api-key`: sin
  ningún header de autenticación la API responde 200 igual (modo demo
  compartido), pero una key con formato válido que no existe sí se rechaza
  con 403 y un cuerpo de error propio (`"error": "invalid_api_key"`), tanto
  en un `GET` como en un `POST` de creación
- Respuesta demorada de ReqRes (`?delay=N`): el cuerpo es idéntico al de la misma
  petición sin delay (el parámetro solo retrasa la respuesta, no cambia los datos),
  el tiempo real medido con `time.perf_counter()` respeta el piso de segundos pedido,
  y un `timeout` de cliente más corto que el delay del servidor corta la espera con
  `requests.exceptions.Timeout` en vez de esperar a que la respuesta demorada llegue
  igual
- Recurso `/api/unknown` (colores) de ReqRes: comparado en la misma corrida contra
  `/api/users` para confirmar que comparte exactamente la misma forma de paginación
  (`total: 12`, `per_page: 6`, `total_pages: 2`) aunque sea un recurso sin relación
  (colores, no personas), con su propio set de campos (`color` en hex, `pantone_value`
  con el formato real "NN-NNNN"), un color puntual, un id inexistente con el mismo 404
  que `/api/users/23`, y que sus dos páginas no se superponen
- Contrato de schema de ReqRes (`jsonschema`): valida que `GET /users/<id>`, la lista de
  `GET /users` y el `POST /users` de creación cumplan la forma exacta del JSON que
  prometen (tipos, campos obligatorios, formato de `email` y de `avatar`), más dos tests
  que confirman que el propio esquema rechaza un documento inválido, para no confiar en
  un esquema que por error aceptara cualquier cosa
- Health-check `GET /ping` de Restful Booker: confirma que responde 201 ("Created")
  en vez del 200 que esperaría un monitoreo típico, que query params y una barra
  final de más no cambian nada, y que `POST`/`DELETE` sobre esa misma ruta caen en
  un 404 genérico sin header `Allow`, no en un 405 propio de método no soportado
- Contrato de schema de Restful Booker (`jsonschema`): valida que la reserva creada por
  `POST /booking`, la reserva individual de `GET /booking/<id>` y cada item de la lista
  de `GET /booking` cumplan la forma del JSON que prometen, incluyendo que
  `additionalneeds` es el único campo que la API omite por completo de la respuesta
  cuando no se lo envía (no lo devuelve vacío ni en `null`), más dos tests que confirman
  que el esquema rechaza un documento inválido
- JSONPlaceholder, parametrizado contra datos reales: tres usuarios conocidos
  (`id`, `name`, `email` verificados contra la API antes de escribirlos en el
  test, no copiados de memoria) y tres ids inexistentes (`9999`, `0`, `-1`),
  cada grupo corriendo como un solo `test_...[caso]` por `pytest.mark.parametrize`
  en vez de una función por caso
- Contrato de schema de JSONPlaceholder (`jsonschema`): valida que `GET /users/<id>`
  y `GET /posts/<id>` cumplan la forma exacta del JSON que prometen (incluyendo los
  objetos anidados `address.geo` y `company`), que un usuario inexistente devuelva
  un cuerpo vacío (`{}`) en vez de una estructura de error, y que el `POST /posts`
  de creación devuelva siempre el mismo `id` fijo sin importar el contenido
  enviado, más dos tests que confirman que el esquema rechaza un documento
  inválido, mismo patrón que ya usan ReqRes y Restful Booker. Extendido a los dos
  recursos que se habían quedado sin su propio contrato (`/albums` y `/photos`, que
  `test_albums.py` y `test_photos.py` solo comparaban contra un dict literal): un
  álbum y una foto individual contra `SCHEMA_ALBUM` y `SCHEMA_PHOTO`, más dos tests
  que confirman que cada esquema rechaza un documento inválido (`userId` como string
  en el álbum, una foto sin `url`)
- Recurso `/todos` de JSONPlaceholder: una tarea individual y su contrato de schema,
  un id inexistente con el mismo 404 de cuerpo vacío que `/users` y `/posts`, el
  filtro por `userId` (incluido un usuario que no existe, 200 con lista vacía), el
  filtro por `completed=true` combinado o no con `userId`, un `PATCH` que marca una
  tarea como terminada, y un `DELETE` que no persiste nada
- Recurso `/comments` de JSONPlaceholder y su contrato de schema: un comentario
  individual, un id inexistente (404 con cuerpo vacío), el filtro por `postId` y por
  `email` (exacto y combinado, con el mismo caso de mayúsculas que ignora el
  filtro de `/todos`), la ruta anidada `GET /posts/<id>/comments` comparada en vivo
  contra el filtro por querystring del mismo recurso, un post inexistente por esa
  ruta anidada (200 con lista vacía, a diferencia del 404 de pedir el post directo),
  y el mismo patrón de `POST`/`PATCH`/`DELETE` sin persistencia que ya tienen
  `/posts` y `/todos`
- Recurso `/albums` de JSONPlaceholder, el que quedaba sin tocar junto con
  `/photos`: un álbum individual, un id inexistente (404 con cuerpo vacío,
  mismo patrón que `/todos` y `/comments`), el filtro por `userId` (incluido
  un usuario inexistente, 200 con lista vacía) combinado con `id` para acotar
  a la intersección, la ruta anidada `GET /albums/<id>/photos` (50 fotos)
  comparada en vivo contra `GET /photos?albumId=<id>` del otro recurso que
  quedaba sin probar, un álbum inexistente por esa misma ruta anidada (200
  con lista vacía, a diferencia del 404 de pedir el álbum directo), y el
  mismo patrón de `POST`/`PATCH`/`DELETE` sin persistencia que ya tienen
  `/posts`, `/todos` y `/comments`
- Recurso `/users` de JSONPlaceholder en profundidad, más allá de los `name`/`email`
  que ya verificaba `test_api.py`: los objetos anidados `address` (con `geo` adentro)
  y `company` completos de un `GET` individual, el filtro por `username` y por
  `email` (exacto e inexistente, 200 con lista vacía), `username` combinado con el
  `id` correcto y con uno incorrecto (intersección vacía, no un filtro ignorado), las
  tres rutas anidadas que JSONPlaceholder expone bajo un usuario -- `/users/<id>/posts`,
  `/users/<id>/albums` y `/users/<id>/todos`, cada una con su propia cantidad de items
  -- comparadas en vivo contra el filtro por `userId` del recurso correspondiente, esas
  mismas tres rutas para un usuario inexistente (200 con lista vacía en las tres), y el
  mismo patrón de `POST`/`PATCH`/`DELETE` sin persistencia que ya tienen `/posts`,
  `/todos`, `/comments` y `/albums` -- con la salvedad de que `/users` es el único de
  los seis recursos con solo 10 semillas en vez de 100, así que el `id` fake que
  inventa su `POST` es 11, no el 101 de todos los demás

**Desafíos técnicos resueltos:**
- El `id` de un usuario es un entero en el `GET` (`"id": 2`) pero un **string** en la
  respuesta del `POST` de creación (`"id": "649"`). Son dos contratos distintos aunque
  el campo se llame igual: el esquema de creación no puede reusar el del `GET`, y el test
  de contrato lo deja explícito en vez de descubrirlo por un fallo críptico de tipos.
- Pedir una página que no existe (`?page=999`) no da 404: ReqRes responde **200** con
  `data: []`, y encima refleja el número de página pedido en el cuerpo aunque no exista.
  Un test que solo mirara el status code daría esa respuesta por una página más. El caso
  valida el cuerpo completo, no solo que la request "no falló".
- `total_pages` no es un valor fijo: depende de `per_page`. El test lo verifica
  calculándolo (`ceil(total / per_page)`) en vez de hardcodear el número que da con el
  `per_page` por defecto, para que siga siendo válido si el default cambia.
- El `x-api-key` de ReqRes no es obligatorio para que la API responda: sin
  ningún header, la petición igual da 200, solo que en un modo "demo
  compartido" distinguible por `_meta.context == "keyless_success"`. Pero
  una key con formato de key que no existe en el sistema no cae en ese
  mismo modo tolerante — la API la reconoce como key, la busca, no la
  encuentra, y corta con 403. Dos casos que a simple vista son "no hay
  autenticación válida" en realidad recorren caminos distintos del backend
  con respuestas distintas, y confundirlos sería validar la mitad de la
  historia.
- El filtro `firstname` de Restful Booker exige coincidencia **exacta y sensible a
  mayúsculas**: ni una variante en minúsculas ni un substring del nombre real encuentran
  la reserva, a diferencia de un `LIKE` de SQL. `checkin`/`checkout` como filtro no
  buscan una fecha exacta, sino que delimitan un rango: una reserva entra si sus fechas
  caen dentro de ese rango, no si coinciden con los parámetros. Como es una API pública
  compartida con reservas de otros tests corriendo en paralelo, los casos identifican sus
  propias reservas con un `firstname` único por corrida (`uuid4`) y verifican pertenencia
  al resultado en vez de igualdad exacta de listas, para no depender de qué otros datos
  haya en ese momento en el sandbox — y las borran al terminar.
- `totalprice` en Restful Booker está tipado como entero en la respuesta, incluso si se
  manda un `float`: `111.9` y `111.1` vuelven los dos como `111`. No es que redondee,
  **trunca** hacia abajo — el esquema de la reserva (`SCHEMA_RESERVA`) exige
  `"type": "integer"` para ese campo, y un test dedicado confirma que lo que realmente
  pasa es un truncamiento y no una pérdida silenciosa de precisión que un chequeo de
  tipo nada más no detectaría.
- `ApiTest` era la única suite de API sin `conftest.py`: cada test llamaba a
  `requests.get/post/put/delete` suelto, abriendo y cerrando una conexión TCP
  nueva por request en vez de reusarla como sí hacen `ReqResTest` y
  `RestfulBookerTest` con sus propios fixtures. Se agregó un fixture
  `session` (`requests.Session`, cerrada al terminar cada test) que ahora
  usan los cuatro archivos, y los dos tests de usuarios se migraron a
  `pytest.mark.parametrize` — antes eran tres funciones fijas (un usuario
  conocido y un único id inexistente, `9999`), ahora son dos listas de casos
  que se leen como datos, no como código repetido.
- `RestfulBookerTest` era la única de las tres suites de API sin `config.py`:
  `conftest.py` y `test_bookings.py` tenían la URL base escrita a mano en cada
  request (`test_bookings.py` la repetía 21 veces), mientras que
  `test_auth_errores.py` y `test_filtros.py` ya la habían extraído cada uno a
  su propia constante local, duplicada entre los dos archivos. Se agregó un
  `config.py` con el mismo patrón que `ApiTest`/`ReqResTest`
  (`BASE_URL = os.environ.get('BASE_URL', ...)`, así se puede apuntar a otro
  entorno sin tocar código) y los cuatro archivos ahora importan la misma
  constante en vez de tener cada uno su copia.
- `test_bookings.py` creaba reservas con `POST` en cinco tests
  (`test_crear_reserva`, `test_modificar_reserva`, `test_patch_reserva`,
  `test_reserva_patch`) y nunca las borraba, a diferencia de
  `test_filtros.py`, que ya limpia cada reserva que crea con un
  `try/finally` propio. Como Restful Booker es una API pública compartida,
  esas reservas quedaban acumulándose para siempre, sin que correr la suite
  de nuevo las borrara. Se agregó un fixture `reservas_creadas` en
  `conftest.py`: una lista vacía que el test llena con los `bookingid` que
  crea, y que el fixture recorre borrando uno por uno en su teardown
  (`DELETE /booking/<id>` con la cookie de `token`), corra el test con éxito
  o falle. Un test nuevo (`test_borrado_con_cookie_de_token_elimina_la_reserva_de_verdad`)
  prueba ese mismo mecanismo de borrado de punta a punta: crea una reserva,
  la borra con el `DELETE` + cookie exacto que usa el fixture, y confirma
  con un `GET` posterior que da 404 — no alcanza con que el `DELETE`
  responda 201, hay que confirmar que la reserva realmente deja de existir.
- Las cuatro fuentes del pool de casos nuevos siguen agotadas, así que el
  refactor del día fue sobre `ReqResTest` y `RestfulBookerTest`: eran las dos
  únicas suites de API sin tipado explícito (`ApiTest` ya lo tenía en su
  `conftest.py`, y los Page Objects de las suites de UI ya se tiparon en
  commits anteriores). Se agregan tipos a las fixtures de ambos
  `conftest.py` y a las funciones sueltas de ayuda (`crear_reserva`,
  `eliminar_reserva`, `ids_filtrados` en `test_filtros.py`; `crear_reserva`
  en `test_auth_errores.py` y `test_contrato_schema.py`) sin tocar ninguna
  aserción. De paso se encontró una duplicación real, no solo cosmética: el
  `x-api-key` de ReqRes estaba repetido a mano en tres lugares distintos —
  el fixture `headers` de `conftest.py`, el propio fixture `obtener_token`
  (que armaba su propio dict de headers en vez de pedir el fixture ya
  existente) y `test_obtener_token` en `test_users.py` (que repetía el
  mismo armado inline). Las tres copias dependían ahora de un solo fixture
  `headers`, así que si la clave cambia algún día alcanza con editarla en un
  solo lugar. Verificado corriendo las dos suites completas (25 + 29 tests)
  dos veces seguidas antes de commitear.
- El pool sigue agotado, así que el refactor del día continúa el anterior:
  ese commit tipó los `conftest.py` y las funciones sueltas de ayuda de
  `ReqResTest`/`RestfulBookerTest`, pero dejó sin tocar las firmas de las
  propias funciones `test_*`, que seguían recibiendo sus fixtures
  (`headers`, `token`, `reservas_creadas`, `obtener_token`) sin ninguna
  anotación y sin declarar su retorno. Se tipan las 52 funciones de test que
  faltaban en los 7 archivos de ambas suites (`test_users.py`,
  `test_pagination.py` y `test_contrato_schema.py` de ReqRes;
  `test_bookings.py`, `test_auth_errores.py`, `test_contrato_schema.py` y
  `test_filtros.py` de Restful Booker), sin tocar ninguna aserción ni
  ninguna lógica. Verificado corriendo las dos suites completas (25 + 29
  tests) dos veces seguidas antes de commitear.
- El pool sigue agotado, así que el refactor del día encontró un leak real
  que los anteriores no tocaron: cuando se agregó el fixture
  `reservas_creadas` para que `test_bookings.py` dejara de acumular reservas
  en la API pública (ver más arriba), `test_auth_errores.py` quedó afuera.
  Sus dos tests de `PUT` (`test_put_sin_token_responde_403` y
  `test_put_con_token_invalido_responde_403_igual_que_sin_token`) también
  llaman a su propio `crear_reserva()` para tener un booking contra el que
  mandar el `PUT`, pero nunca registraban ese id para borrarlo: cada corrida
  de la suite — local o en CI, en cada push — dejaba dos reservas más
  acumulándose para siempre en `restful-booker.herokuapp.com`, el mismo
  problema que ya se había resuelto en el otro archivo. Se agregó el
  parámetro `reservas_creadas: list[int]` a esos dos tests y el
  `reservas_creadas.append(booking_id)` que faltaba, mismo patrón que ya
  usan `test_bookings.py` y `test_contrato_schema.py`. Verificado corriendo
  la suite completa (29 tests) dos veces seguidas antes de commitear.
- `ApiTest` era la única de las tres suites de API sin contrato de schema,
  a diferencia de `ReqResTest` y `RestfulBookerTest`, que ya validaban la
  forma de sus respuestas con `jsonschema`. Se agregó
  `ApiTest/test_contrato_schema.py` con esquemas para el usuario individual
  (incluyendo los objetos anidados `address.geo` y `company`, que ningún
  otro esquema del repo tenía) y para el post individual. De paso se
  encontraron dos comportamientos reales que ningún test anterior cubría:
  un usuario inexistente (`GET /users/9999`) devuelve 404 con el cuerpo
  literal `{}`, distinto tanto del 200 con `data: []` de ReqRes como del
  404 con cuerpo propio de Restful Booker; y el `POST /posts` de creación
  no persiste nada, siempre devuelve `"id": 101` sin importar el contenido
  enviado — confirmado con dos `POST` de payloads distintos que vuelven con
  el mismo id. Verificado corriendo la suite completa (15 tests) tres veces
  seguidas antes de commitear.
- Las cuatro fuentes del pool quedaban formalmente agotadas, pero ReqRes tiene
  un segundo recurso de ejemplo (`/api/unknown`, colores) que ningún test
  anterior tocaba — toda la suite hablaba siempre de `/api/users`. Se agregó
  `ReqResTest/test_colors.py` con 5 tests: paginación comparada en vivo contra
  `/api/users` (mismo `total`/`per_page`/`total_pages` pese a ser datos
  distintos), la forma propia de cada color (`color` en hex, `pantone_value`
  con formato Pantone real), un color puntual, un id inexistente con el mismo
  404 que `/api/users/23`, y que la página 2 no repite colores de la página 1.
  Verificado corriendo `test_colors.py` solo y la suite completa de ReqRes
  (30 tests) dos veces seguidas antes de commitear.
- Las cuatro fuentes del pool siguen agotadas, pero Restful Booker tiene un
  endpoint propio que ninguna suite tocaba: `GET /ping`, el health-check que
  describe su propio swagger. Se agregó `RestfulBookerTest/test_ping.py` con
  3 tests y se encontró algo genuino, no un relleno: el health-check no
  devuelve 200, devuelve **201** ("Created"), el mismo código que usa
  `POST /booking` para confirmar que creó una reserva -- un monitoreo externo
  que solo acepte 200 como "está vivo" marcaría esta API como caída todo el
  tiempo. Un segundo test confirma que ni una barra final ni query params
  sueltos cambian esa respuesta. Un tercero prueba `POST` y `DELETE` contra
  la misma ruta: no caen en un 405 (que indicaría que Express reconoce el
  path pero rechaza el verbo, y listaría los métodos válidos en un header
  `Allow`), caen en el mismo 404 genérico de cualquier URL inexistente, sin
  ese header -- la ruta simplemente no existe para esos métodos. Verificado
  corriendo `test_ping.py` solo tres veces seguidas y la suite completa de
  Restful Booker (32 tests) dos veces seguidas antes de commitear, con
  `mypy` y `pyflakes` limpios sobre la carpeta.
- Las cuatro fuentes del pool de casos nuevos siguen agotadas, pero
  JSONPlaceholder tiene un sexto recurso (`/todos`) que `ApiTest` nunca había
  tocado -- toda la suite hablaba de `/users` y `/posts`. Se agregó
  `ApiTest/test_todos.py` con 13 tests y, en `test_contrato_schema.py`, el
  esquema `SCHEMA_TODO` con sus dos tests de contrato (uno por el feliz, uno
  que confirma que el propio esquema rechaza `completed` como string). El
  hallazgo real: el filtro `GET /todos?completed=...` no interpreta ese
  parámetro como un booleano, lo compara letra por letra contra el string
  `"true"`/`"false"` tal como lo serializa el backend -- `completed=TRUE`,
  `completed=True` y `completed=1` no dan 400 ni matchean nada, devuelven
  **200 con una lista vacía**, así que un typo en el valor del filtro pasa
  desapercibido salvo que se revise el resultado y no solo el status code.
  Se verificó cada número exacto contra la API en vivo antes de escribirlo
  en el test (20 tareas para `userId=1`, 90 completadas de 200 en total, 9
  pendientes del usuario 1) en vez de asumirlos. Verificado corriendo
  `test_todos.py` solo y la suite completa de `ApiTest` (30 tests) dos veces
  seguidas antes de commitear, con `mypy` y `pyflakes` limpios sobre la
  carpeta.
- La entrada anterior decía que `/todos` era "el sexto recurso" de
  JSONPlaceholder, como si fuera el único que quedaba sin probar -- no era
  cierto: una revisión de `ApiTest/*.py` mostró que solo `/posts`, `/users`
  y `/todos` tenían algún test; `/comments`, `/albums` y `/photos` nunca se
  habían tocado. Se agregó `ApiTest/test_comments.py` con 14 tests sobre
  `/comments` (el recurso de comentarios de un post) y, en
  `test_contrato_schema.py`, `SCHEMA_COMMENT` con sus dos tests de contrato.
  Cada comportamiento se confirmó contra la API en vivo antes de escribirlo:
  el filtro `GET /comments?email=...` compara letra por letra igual que
  `completed` en `/todos` (un email real con otra capitalización da 200 con
  lista vacía, no 400), `GET /posts/1/comments` devuelve exactamente el
  mismo cuerpo que `GET /comments?postId=1` -- dos rutas para el mismo
  recurso, con el mismo filtro aplicado -- y un post inexistente (`/posts/9999/comments`)
  da 200 con lista vacía por la ruta anidada, no el 404 que da pedir
  `/posts/9999` directo. Verificado corriendo `test_comments.py` solo y la
  suite completa de `ApiTest` (46 tests) dos veces seguidas antes de
  commitear, con `mypy` y `pyflakes` limpios sobre la carpeta.
- Las cuatro fuentes del pool de casos nuevos siguen agotadas, así que el
  refactor del día fue sobre `RestfulBookerTest`: era la única de las tres
  suites de API sin fixture `session` (`requests.Session`), a diferencia de
  `ApiTest`, que ya lo tenía. Sus cinco archivos de test (`conftest.py`,
  `test_bookings.py`, `test_auth_errores.py`, `test_filtros.py`,
  `test_contrato_schema.py`, `test_ping.py`) llamaban a `requests.get/post/
  put/patch/delete` suelto en cada request -- decenas de llamadas por
  corrida, cada una abriendo su propia conexión TCP nueva contra la misma
  API en vez de reusar una conexión keep-alive, el mismo problema que ya se
  había resuelto en `ApiTest`. Se agregó el fixture `session` a
  `conftest.py` (mismo patrón que `ApiTest/conftest.py`) y se migraron las
  cinco funciones de ayuda sueltas (`crear_reserva` en tres archivos
  distintos, `ids_filtrados`) y las 32 funciones de test para recibirlo y
  usarlo en vez de `requests` a secas, sin tocar ninguna aserción ni
  ninguna lógica -- el fixture no fija ningún header por defecto, así que
  el `Cookie` de autenticación que algunos tests mandan a propósito (o
  dejan afuera, a propósito, para probar el 403) sigue viajando exactamente
  igual que antes. Verificado corriendo la suite completa (32 tests) tres
  veces seguidas antes de commitear, con `mypy` y `pyflakes` limpios sobre
  la carpeta.

```bash
cd ReqResTest && python3 -m pytest -v
cd RestfulBookerTest && python3 -m pytest -v
cd ApiTest && python3 -m pytest -v
```

---

## Postman — Restful Booker con Newman

La misma suite de Restful Booker que está en Python, hecha en Postman para comparar las
dos herramientas: **11 pedidos y 22 pruebas** que corren en integración continua con
**Newman**, que es Postman desde la terminal.

**Cubre:**
- Autenticación: el token se obtiene en el primer pedido y queda en una variable de la
  colección, que usan después los pedidos que lo necesitan.
- El id de la reserva creada también se guarda en una variable, y encadena el resto del
  recorrido: consultar, modificar, borrar y verificar que se borró.
- Valores por defecto en la colección, así que corre sin configurar nada; el environment
  es opcional y los pisa si se elige. La integración continua prueba las dos formas.
- Pruebas con `pm.test` y `pm.expect` sobre status code y contenido del JSON.

**Lo que esta API enseña, validado contra la API real:**

- **Un 200 no significa éxito.** Un login con la clave incorrecta responde 200, con el
  error solo en el cuerpo (`"reason": "Bad credentials"`). Un test que solo mirara el
  status code daría ese login por bueno. Por eso se valida que no haya token.
- **Borrar responde 201 "Created"**, no 200 ni 204 como indica la convención. El test
  valida lo que la API hace de verdad: si algún día cambiara, avisaría.
- **Restful Booker sí guarda los cambios, ReqRes no.** Acá tiene sentido consultar una
  reserva después de crearla, o verificar un 404 después de borrarla. En ReqRes ese
  mismo test está mal planteado, porque es una API simulada que no persiste nada — ver
  "Decisiones y bugs encontrados".

```bash
npm install -g newman
newman run postman/restful-booker.postman_collection.json \
  -e postman/restful-booker.postman_environment.json
```

O desde la app de Postman: *Import* → `restful-booker.postman_collection.json` →
*Run collection*. **Funciona recién importada, sin elegir environment:** la URL y las
credenciales de demo tienen un valor por defecto en la propia colección. El
environment de `postman/` es opcional y, si se elige, sus valores tienen prioridad.

---

## Decisiones y bugs encontrados

**Probar una API simulada no es probar una API real.** Tres tests de ReqRes fallaban:
hacían un PUT, PATCH o DELETE y después volvían a pedir el usuario esperando verlo
modificado o borrado. Pero ReqRes es una API simulada: responde como si guardara el
cambio y no persiste nada, así que el GET siempre devolvía el usuario original. El test
validaba algo que esa API nunca promete. Ahora se valida la respuesta de la operación
misma, que es lo único que ReqRes garantiza.

**Cada suite corre desde su propia carpeta.** Varias carpetas tienen módulos con el
mismo nombre (`config.py` en cuatro de ellas). Corriendo todo junto desde la raíz, Python
importa el primero que encuentra y las demás suites usan la configuración equivocada:
los tests de ReqRes le pegaban a otro sitio y daban 404. La integración continua corre
cada suite como un trabajo aparte, desde su carpeta, sin tocar el código de los tests.

**Mayúsculas en nombres de archivo.** El módulo de configuración de ISPBoss estaba
guardado en el repositorio como `IspBoss_config.py`, pero se importaba como
`ispboss_config`. Python distingue mayúsculas al importar, así que en cualquier máquina
que clonara el repo el test ni siquiera cargaba. El origen probable es un renombre que
solo cambió mayúsculas: macOS no las distingue en los nombres de archivo y, por eso, git
no siempre registra ese tipo de cambio. El archivo se renombró a minúsculas, que además
es la convención de Python.

**Un `__init__` idéntico repetido en 49 Page Objects.** `DesafiosPlaywright`,
`UiTestingPlaygroundTest` y `TestX` tenían exactamente el mismo patrón en cada Page
Object: `def __init__(self, page): self.page = page`, sin ningún type hint, copiado y
pegado 49 veces. Cada carpeta suma ahora un `base_page.py` con una clase `BasePage`
tipada (`page: Page`) de la que heredan todos sus Page Objects, que llaman a
`super().__init__(page)` en vez de repetir la asignación. El cambio es mecánico (no
toca ningún locator ni ninguna aserción) y se verificó corriendo las tres suites
completas, dos veces seguidas cada una, antes de commitear — mismos tests, mismos
resultados, con menos código repetido y con tipado explícito en el único punto que
todas comparten.

**La URL de JSONPlaceholder repetida a mano en los cuatro tests de `ApiTest`.** A
diferencia de `ReqResTest`, `RestfulBookerTest` y `UiTestingPlaygroundTest`, que ya
leen su URL base desde un `config.py` con `os.environ.get(...)`, `ApiTest` tenía
`"https://jsonplaceholder.typicode.com"` escrito literalmente en los cuatro archivos
de test. Cambiar de ambiente significaba editar cuatro strings sueltos en vez de una
sola constante, y nada impedía que alguno quedara desactualizado. Se sumó
`ApiTest/config.py` con el mismo patrón que las otras suites (`BASE_URL` con default y
override por variable de entorno) y los cuatro tests pasaron a importar `BASE_URL` en
vez de repetir la URL. Las aserciones y el comportamiento de cada test quedaron
idénticos: se corrió la suite dos veces seguidas antes de commitear, mismos 5 tests,
mismo resultado.

**Tipado incompleto en los Page Objects de `TestX`.** El pool de casos nuevos de
the-internet, UI Testing Playground, SauceDemo y las APIs (ReqRes/Restful Booker) se
agotó por completo (la única excepción deliberada es `nested_frames` de the-internet,
descartado antes por quedar solo-lectura en sandboxes). `LoginPage`, `InventoryPage` y
`CheckoutPage` ya heredaban de `BasePage` tipado, pero sus propios métodos no: `login()`
recibía `username`/`password` sin anotar, `ordenar()` tomaba `opcion` como lo que fuera,
y siete métodos como `subtotal()` o `nombres_productos()` no declaraban qué devuelven
(`float`, `list[str]`, `list[float]`, `list[str | None]`). Se sumó tipado explícito a los
18 métodos que faltaban en los tres archivos, sin tocar ningún locator ni ninguna
aserción — se verificó corriendo la suite completa (24 tests) dos veces seguidas antes
de commitear, mismos resultados.

**Una línea muerta disfrazada de verificación, en `TestX/Inventory_Page.py`.**
`obtener_cantidad_carrito()` tenía un `assert self.obtener_cantidad_carrito() == "1"`
escrito *después* del `return` del método -- nunca se ejecutaba, y si por algún cambio
hubiera pasado a ejecutarse habría sido una llamada recursiva infinita. Probablemente
un `assert` de depuración que quedó pegado al método en vez de borrarse. Se eliminó al
sumar las fixtures `login_as`/`inventory_as` de `TestX/conftest.py` (ver SauceDemo más
arriba), que es lo que de verdad reduce la duplicación que el `assert` fallido
pretendía cubrir.

**Seis tests casi idénticos en `DesafiosPlaywright/test_key_presses.py`.** Con el pool
de casos nuevos agotado, toca mejorar lo existente. `test_letra_muestra_su_nombre_en_mayuscula`,
`test_digito_muestra_el_numero`, `test_barra_espaciadora_muestra_space`,
`test_escape_muestra_escape`, `test_backspace_muestra_back_space_con_guion_bajo` y
`test_flecha_muestra_la_direccion` eran la misma secuencia (`goto` → `presionar(tecla)` →
`expect` del texto resultante) repetida seis veces, solo cambiando la tecla y el texto
esperado. Se reemplazaron por un único `test_tecla_muestra_el_nombre_esperado` con
`pytest.mark.parametrize` sobre los seis pares `(tecla, texto_esperado)`, con `ids`
explícitos para que cada caso siga identificable en el reporte de CI. Los otros dos
tests del archivo (`test_cada_tecla_pisa_el_resultado_anterior` y el de Enter, que
cubren un comportamiento distinto: persistencia entre teclas y submit implícito del
formulario) quedaron igual. Se corrieron los 8 tests del archivo dos veces seguidas
antes de commitear: mismos 8 casos, mismos resultados, con una sexta parte del código
de antes.

**Cuatro tests que probaban la misma validación en `ReqResTest/test_users.py`.**
`test_login_sin_email`, `test_login_sin_password`, `test_registro_sin_email` y
`test_registro_sin_password` repetían la misma secuencia -- armar un payload con un
campo faltante, pegarle al endpoint, esperar 400 -- cambiando solo el campo omitido y
el endpoint. Se reemplazaron por `test_login_con_campo_faltante_devuelve_400` y
`test_registro_con_campo_faltante_devuelve_400`, cada uno parametrizado con los dos
casos (`sin_email`, `sin_password`) y con `ids` explícitos para que el reporte de CI
siga distinguiéndolos. De paso se confirmó contra la API real que las cuatro
respuestas devuelven `"error"` en el body -- algo que antes solo uno de los cuatro
tests originales chequeaba -- y esa aserción se agregó a los dos tests nuevos. Se
corrió la suite completa de ReqRes (25 tests) dos veces seguidas antes de commitear:
mismos resultados, dos tests menos y una aserción más estricta en los que quedaron.

**Tres archivos de `DesafiosPlaywright` que todavía repetían `goto()` +
Page Object en cada test.** La mayoría de los archivos de esta suite (`test_radio_buttons.py`,
`test_nested_frames.py`, etc.) ya usan una fixture local por página que navega una sola vez y
entrega el Page Object listo. `test_checkboxes.py`, `test_context_menu.py` y
`test_drag_and_drop.py` habían quedado con el patrón viejo: cada uno de sus 7 tests repetía
`page.goto(...)` seguido de instanciar el mismo Page Object, con la misma URL en todos los
tests del archivo. Se sumó una fixture (`checkboxes_page`, `context_menu_page`, `drag_page`)
a cada uno y los tests pasaron a recibirla como parámetro en vez de repetir las dos líneas,
igual que el resto de la suite. Ningún locator ni ninguna aserción cambió. Se corrieron los
7 tests de los tres archivos dos veces seguidas antes de commitear: mismos resultados, con
la suite completa (`DesafiosPlaywright`) corrida una vez más al final para confirmar que no
quedó nada roto en los otros 232 tests de la carpeta.

**Tres archivos más de `DesafiosPlaywright` con el mismo patrón viejo.**
Seguía quedando `goto()` + Page Object repetido en cada test de `test_dropdown.py`,
`test_hovers.py` y `test_windows.py` (3 tests cada uno, misma URL siempre). Se les
sumó la misma fixture local que ya tienen la mayoría de los archivos de esta suite
(`dropdown_page`, `hovers_page`, `windows_page`), que navega una sola vez y entrega
el Page Object listo; los tests pasaron a recibirla como parámetro en vez de repetir
las dos líneas. En `test_windows.py` dos de los tres tests también necesitaban la
fixture `page` sin envolver (para comparar `page.context.pages` y la URL de la
pestaña original contra la nueva ventana que abre `windows_page`), así que quedaron
pidiendo ambas fixtures a la vez. Ningún locator ni ninguna aserción cambió. Se
corrieron los 9 tests de los tres archivos dos veces seguidas antes de commitear:
mismos resultados, con la suite completa de `DesafiosPlaywright` (297 tests) corrida
una vez más al final para confirmar que no quedó nada roto en el resto de la carpeta.

**Pisar `browser_context_args` a nivel de módulo arrastra tests que no lo piden.**
Al escribir `test_locale.py` (`/locale`, con un saludo que depende del contexto de
Playwright y una fecha/número/precio que dependen de otro), dos de los cuatro tests
necesitaban variar `locale`/`timezone_id` por caso y los otros dos fijaban uno propio
para probar el override de `?lang=`. La primera versión pisaba `browser_context_args`
(el patrón que ya usa `test_geolocation.py`) parametrizado por los cinco locales: pero
la fixture `autouse=True` de `conftest.py` pide `page` para TODOS los tests del
archivo, así que los otros dos tests -- que no declaraban `caso_de_locale` en su firma
-- quedaban arrastrados igual por la cadena `page` → `context` → `browser_context_args`
→ `caso_de_locale`, y terminaban corriendo 5 veces cada uno con el mismo resultado. Se
resolvió con una fixture propia (`pagina_con_locale`) que arma el contexto a mano sobre
`browser` -- que no depende de `browser_context_args` -- y los otros dos tests pasaron
a pedir directamente `browser` en vez de `page`, sin pisar ninguna fixture del módulo:
de 20 tests recolectados bajaron a los 12 reales. Aparte, verificar los valores exactos
que compara el test (separadores de miles, el orden del signo de moneda, si el espacio
antes de `€` es un *non-breaking space* o uno común) contra el Chromium que trae de
fábrica este sandbox hubiera sido verificar contra la versión equivocada: el navegador
pre-instalado acá es una revisión más nueva que la que fija `requirements.txt`
(`playwright==1.61.0`, que la integración continua instala con `playwright install`).
Se descargó aparte, solo para esta verificación, la revisión exacta que pide el
`requirements.txt` del repo (sin tocar el entorno ni el repo), y los doce tests se
corrieron tres veces seguidas contra ese binario antes de commitear.

**El pool seguía sin agotarse: the-internet.herokuapp.com tiene más páginas
todavía.** Después de dar por completo el pool original varias veces, releer
el menú en vivo de la home (no la lista vieja) mostró que el sitio real sigue
agregando casos nuevos: `/large_form`, `/subdirectories`, `/permissions`,
`/canvas`, `/responsive`, `/spa`, `/download_secure`, `/live_updates`,
`/websocket`, entre otros, sin ningún Page Object en esta carpeta. Se eligió
`/large_form` por ser el más rico de los que no dependen de timing ni de
condiciones de red (a diferencia de `/live_updates` o `/websocket`) ni de dos
pestañas o dos browsers a la vez (a diferencia de `/chat`). Confirmado contra
el sitio real con `curl` antes de escribir ningún test: el botón de reset no
dispara el evento `input` del slider de experiencia (el `<span>` que lo
refleja queda desincronizado), y la tabla de confirmación omite por completo
la fila de un campo de selección múltiple vacío en vez de mostrarla con un
valor vacío como hace con los campos escalares. Se corrieron los 11 tests
nuevos tres veces seguidas, y la suite completa de `DesafiosPlaywright` (330
tests) una vez más al final, antes de commitear -- sin ninguna regresión
nueva: los 6 tests que ya fallaban antes de este cambio (`digest_auth`,
`floating_menu`, `forgot_password`) siguen fallando exactamente igual, por
cambios del lado del sitio real ajenos a esta suite, no por nada tocado hoy.

**`/responsive`: el nombre del layout no es un nodo de texto, es un
pseudo-elemento CSS.** Del resto de páginas sin Page Object que quedaban
del pool (`/subdirectories`, `/canvas`, `/spa`, `/download_secure`), se
eligió `/responsive` por ser la única que depende de una acción de
automatización real (redimensionar el viewport) en vez de solo layout
estático o un login que esta suite no tiene por qué resolver. Confirmado
contra el sitio real antes de escribir ningún test: `#layout-name` nunca
tiene texto propio, el "desktop"/"mobile" que se lee en pantalla lo pone
un `::after` controlado por `@media (max-width: 640px)`, así que hubo que
leerlo con `getComputedStyle(el, "::after").content` en vez de
`text_content()` -- ese valor además viene con comillas literales
(`'"desktop"'`) porque así serializa la propiedad CSS `content`, y el test
las descarta explícitamente en vez de compararlas por accidente. También
se confirmó que el handler de click de cada link del menú hace dos cosas a
la vez (escribe el resultado Y cierra el menú), así que en mobile un test
que abre el menú y clickea un link tiene que esperar que quede cerrado de
nuevo sin haber tocado el botón hamburguesa una segunda vez. Se corrieron
los 7 tests nuevos tres veces seguidas, y la suite completa de
`DesafiosPlaywright` (343 tests) una vez más al final, antes de
commitear: 4 tests ya rotos de antes (`forgot_password`, que ahora
responde 200 en vez del 500 que esta suite esperaba, y
`floating_menu`), sin ninguna regresión nueva.
- SPA Routing (`/spa`) cambia de vista con `pushState`/`popstate`, nunca con
  un reload real -- pero comparar la URL antes y después de un click no
  alcanza para confirmarlo, porque la URL cambia exactamente igual en los dos
  casos. La señal que sí distingue un cambio de vista real de un reload
  completo es el propio contexto de JavaScript de la página: se marca
  `window.__sin_reload = true` justo antes del click y se confirma que sigue
  en `true` después, porque un reload reinicia el contexto entero y esa
  marca se perdería con él -- si en cambio sobrevive, es la prueba de que
  nunca hubo una navegación de verdad. El regex que decide qué vista mostrar
  a partir de la URL (`/^\/spa\/(about|contact)\/?$/`) acepta una barra final
  opcional, pero esa rama del código nunca llega a ejecutarse: pedir
  `/spa/about/` con `page.request.get()` devuelve **404** directo del
  servidor, antes de que llegue ningún HTML ni corra ningún script --
  confirmado contra el sitio real con `curl` antes de escribir el test. La
  barra opcional del regex es código muerto que cubre una URL que el propio
  sitio jamás sirve.

**El `base_page.py` que el refactor anterior dejó en tres carpetas seguía
siendo exactamente el mismo archivo, copiado y pegado tres veces.**
`DesafiosPlaywright/base_page.py`, `UiTestingPlaygroundTest/base_page.py` y
`TestX/base_page.py` quedaron, después de ese refactor, carácter por
carácter idénticos entre sí (`class BasePage: def __init__(self, page:
Page) -> None: self.page = page`). Tocar esa clase -- agregarle un método
común, por ejemplo -- significaba editar tres archivos a mano y que no se
desincronizaran. No se podía simplemente borrar dos copias e importar la
tercera entre carpetas: la integración continua corre cada suite desde su
propia carpeta a propósito, precisamente para que módulos con el mismo
nombre (`config.py`, y ahora `base_page.py`) no choquen entre suites (ver
"Cada suite corre desde su propia carpeta" más arriba) -- un
`from UiTestingPlaygroundTest.base_page import BasePage` dentro de
`DesafiosPlaywright` rompería ese aislamiento. Se sumó `shared/base_page.py`
con la única implementación real, y los tres `base_page.py` de cada suite
pasaron a ser un *shim* de diez líneas que la carga con
`importlib.util.spec_from_file_location` por ruta absoluta
(`Path(__file__).resolve().parent.parent / "shared" / "base_page.py"`) en
vez de un `import` común -- así no depende de `sys.path` ni de si pytest
corre desde la raíz o desde la carpeta de la suite, y no reintroduce el
problema de nombres duplicados que la separación por carpetas evita. Los 49
Page Objects que heredan de `BasePage` no cambiaron ni una línea. Se
verificó con `--collect-only` en las tres suites (383, 93 y 29 tests
recolectados sin error de import) y corriendo una muestra real de cada una
dos veces seguidas antes de commitear: mismos resultados.

**`/canvas`: la única señal de que algo pasó está en un `<p>` aparte, nunca
en el propio canvas.** De las páginas del pool que todavía no tenían Page
Object (`/canvas`, `/download_secure`, `/live_updates`, `/websocket`), se
eligió `/canvas` por ser la única que no depende de timing real de red ni de
dos conexiones a la vez: lo que dibuja el `<canvas>` no está en el DOM y
ningún locator puede leerlo, pero el propio sitio expone cada acción en texto
a través de `#canvas-log`, así que los tests verifican ese reflejo en vez de
tratar de inspeccionar píxeles. Confirmado contra el sitio real con un script
exploratorio antes de escribir ningún test: el elemento tiene 1px de borde
que `getBoundingClientRect()` suma pero que la opción `position` de
Playwright no tiene en cuenta -- pedir un click en (100, 50) se reporta como
"Clicked at 101, 51", un corrimiento de un píxel en cada eje que sólo existe
porque se le pidió a Playwright una coordenada exacta de antemano para
comparar contra el borde. Tipear además no deja ningún rastro en el log hasta
que se presiona Enter -- el buffer vive en una variable JS que un click en el
medio nunca toca, así que el texto pendiente sobrevive a un click intermedio
sin perderse -- y el filtro de teclas del sitio (`event.key.length === 1`)
ignora por completo cualquier tecla de nombre largo (Shift, flechas, Escape,
Tab) pero trata a la barra espaciadora como un caracter más, así que un
espacio sí cuenta como texto tipeado. El sandbox donde corre esta rutina trae
preinstalado un Chromium más nuevo que el que fija `playwright==1.61.0` en
`requirements.txt` (el mismo problema de versión ya documentado para
Responsive/SPA más arriba), así que los 8 tests se corrieron dos veces
seguidas con un `conftest.py` temporal que apuntaba al binario preinstalado,
borrado antes de commitear -- la integración continua instala su propio
Chromium exacto con `playwright install` y no necesita ese ajuste. También se
corrió la suite completa de `DesafiosPlaywright` (391 tests) al final, sin
ninguna regresión nueva: los mismos 4 tests que ya fallaban antes de este
cambio (`floating_menu`, `forgot_password` x3) por cambios del sitio real
siguen fallando exactamente igual.

**`/download_secure`: el último de la lista de páginas sin Page Object que
venía arrastrando desde `/canvas`, `/responsive` y `/large_form`.** De las
que quedaban (`/download_secure`, `/live_updates`, `/subdirectories` -- esta
última cubierta en el medio sin que esta lista se actualizara --), se eligió
`/download_secure` por combinar dos mecanismos que esta suite ya prueba por
separado -- HTTP Basic Auth (`/basic_auth`) y descarga de archivos
compartidos (`/download`) -- en una sola página, sin agregar un mecanismo
nuevo. Confirmado contra el sitio real con `curl` antes de escribir ningún
test: sin credenciales devuelve 401, con admin/admin devuelve 200 con el
mismo formato de lista que `/download`. `test_secure_file_download.py`
reusa la fixture de `browser_context_args` con `http_credentials` de
`test_basic_auth.py` y las aserciones de descarga de `test_file_download.py`
-- no hay nada realmente nuevo que page object o assertion necesiten, lo
único nuevo es que ambos mecanismos convivan en la misma página y que la
descarga nunca lleve credenciales propias, las reusa del contexto. Los 6
tests se corrieron dos veces seguidas contra el sitio real con el mismo
`conftest.py` temporal apuntando al Chromium preinstalado del sandbox
(mismo motivo que en `/canvas`), borrado antes de commitear. También se
corrió la suite completa (397 tests) al final: los mismos 4 tests que ya
fallaban antes (`floating_menu`, `forgot_password` x3) siguen fallando
igual, sin ninguna regresión nueva.

**`/live_updates`: de las dos páginas que quedaban sin Page Object
(`/live_updates`, `/websocket`), la que no depende de dos conexiones a la
vez.** `/websocket` necesita coordinar dos usuarios en tiempo real como
`/chat`; `/live_updates` en cambio es una sola conexión de servidor a
cliente con Server-Sent Events, así que se eligió esta. Confirmado contra
el endpoint real (`/live_updates/events`) con `curl` antes de escribir
ningún test: `count` se recorta en el servidor entre 1 y 10 sin rechazar
nada (`count=0` trae 1 actualización, `count=20` trae 10), y sin parámetro
el default es 5. Pegarle al endpoint con `count=abc` devuelve 1
actualización -- pero eso nunca pasa desde la página real, porque el
propio script del cliente sólo reenvía `count`/`interval` a la URL del
`EventSource` si el valor pasa `/^\d+$/`; un valor roto en la URL de la
página (`?count=abc`) simplemente no se manda, así que el navegador cae en
el default de 5 del servidor, no en el 1 del endpoint pelado. Se confirmó
capturando el pedido de red real que dispara el click en vez de asumirlo:
`test_un_count_invalido_en_la_url_se_descarta_y_cae_al_default_del_servidor`
escucha el evento `request` de Playwright y comprueba que la URL que
efectivamente sale hacia `/live_updates/events` no lleva ni `count=` ni
`interval=`. Los 9 tests nuevos se corrieron dos veces seguidas con el
mismo `conftest.py` temporal apuntando al Chromium preinstalado del
sandbox (mismo motivo que en `/canvas` y `/download_secure`), borrado
antes de commitear. También se corrió la suite completa de
`DesafiosPlaywright` (406 tests) una vez más al final: los mismos 4 tests
que ya fallaban antes de este cambio (`floating_menu`, `forgot_password`
x3) por cambios del sitio real siguen fallando exactamente igual, sin
ninguna regresión nueva.

**`/slow_api`: el pool de casos original de las cuatro fuentes ya está agotado -- este
fue el último que quedaba sin cubrir en the-internet.herokuapp.com.** Confirmado contra
el endpoint real (`/slow_api/data`) con `curl` antes de escribir ningún test: el fallo
o éxito de cada intento no depende del servidor tirando un dado, depende solo de
comparar el parámetro `attempt` que manda el propio cliente contra `fail`; `attempt >
fail` responde 200, si no responde el status de error elegido. Eso hace la suite
100% determinística a pesar de simular fallos de red. Los reintentos los hace el
JavaScript de la página, no el test: hasta 3, 1 segundo real de `setTimeout` aparte
cada uno, así que `fail=2` (dentro del límite) termina en éxito al 3er intento y
`fail=5` (por encima) se rinde tras el 4to. Los 5 tests nuevos se corrieron tres veces
seguidas sin un solo fallo. También se corrió la suite completa (445 tests) al final:
aparecieron 9 fallos en archivos sin relación con este cambio
(`browser_permissions` x2, `chat`, `digest_auth` x2, `floating_menu`,
`forgot_password` x3) -- más que los 4 ya conocidos de entradas anteriores. No se
investigaron a fondo porque quedan fuera del alcance de este commit (un caso nuevo,
no un arreglo de toda la suite), pero quedan anotados acá para no perderles el rastro:
candidatos a revisar son cambios reales del sitio (como ya pasó con `forgot_password`,
que ahora responde 200 en vez de 500) y permisos de navegador/diálogos nativos que se
comportan distinto según el sandbox donde corre Chromium.

## Mejoras sobre lo existente

Con las cuatro fuentes agotadas, en vez de un caso nuevo cada entrada puede ser una
mejora sobre lo que ya está: un refactor, un fixture propio, un test parametrizado, o
-- como esta vez -- la investigación de uno de los fallos que quedaron anotados en la
lista de arriba para no perderles el rastro.

**`digest_auth`: dos de los dos fallos de esta suite eran tests desactualizados, no un
problema del sandbox.** La entrada de `/slow_api` dejó anotados 9 fallos sin investigar,
dos de ellos en `test_digest_auth.py`: `test_sin_credenciales_la_navegacion_falla_en_vez_de_colgarse`
y `test_credenciales_incorrectas_fallan_con_un_error_de_red_distinto` esperaban que
Chromium abortara la navegación con `net::ERR_INVALID_AUTH_CREDENTIALS` (sin
credenciales) o `net::ERR_HTTP_RESPONSE_CODE_FAILURE` (credenciales incorrectas).
Reproducido a mano con Playwright puro (sin pytest, contexto nuevo, sin ningún login
previo en el mismo proceso del navegador, para descartar que fuera un auth cacheado
de otro test): en los dos casos `page.goto()` ya no tira ningún error, devuelve
directo el 401 del servidor como una respuesta HTTP normal -- el mismo resultado que
ya daba `requests.get()` sin autenticar. No es un comportamiento específico de este
sandbox: no depende de qué test corrió antes, es el comportamiento actual de la
versión de Chromium que instala Playwright 1.61, y al no haber ningún plugin de orden
aleatorio en la suite, correría igual en la integración continua. Se renombraron los
dos tests (`test_sin_credenciales_la_navegacion_no_cuelga_y_devuelve_401`,
`test_credenciales_incorrectas_tambien_devuelven_401`) para afirmar lo que
efectivamente pasa -- un `response.status == 401`, igual que del lado de
`requests` -- en vez de esperar una excepción que ya no ocurre, y se sacó del
import el símbolo `Error` que quedó sin uso. La suite completa de `test_digest_auth.py`
(8 tests) se corrió tres veces seguidas sin un solo fallo. También se corrió la suite
completa de `DesafiosPlaywright` (445 tests) antes y después del cambio: antes, 9
fallos (los de la lista de `/slow_api`); después, los mismos 7 que no tocó este commit
más uno nuevo y aislado (`entry_ad`, que al correrlo solo tres veces seguidas pasó las
tres, así que es flakiness real del sitio bajo carga, no una regresión de este cambio) --
es decir, los dos de `digest_auth` quedaron resueltos y nada más se rompió. Quedan sin
investigar los otros 7 (`browser_permissions` x2, `chat`, `floating_menu`,
`forgot_password` x3): los mismos candidatos ya anotados, para la próxima entrada de
este tipo.

**`/slow`: el pool no estaba tan agotado como decía la entrada anterior.** Recorrer
el menú real de `the-internet.herokuapp.com` en vez de confiar en la lista guardada
encontró tres páginas que nunca se habían cubierto: `/iframes_advanced`, el índice
`/frames` y `/slow`. Se eligió `/slow` porque, a diferencia de las otras dos, no
depende de ningún iframe editable (el mismo motivo por el que el WYSIWYG de
`/frames/iframe` sigue descartado, ver la nota de `nested_frames` más arriba).
Confirmado con `curl` antes de escribir ningún test, en corridas reales de más de 30
segundos cada una: `/slow_external` nunca responde 200 como da a entender el propio
texto de la página ("takes 30 seconds to complete") -- el router de Heroku lo mata a
los ~30 segundos con un 503, siempre, sin excepción. Los 3 tests nuevos se corrieron
dos veces seguidas sin un solo fallo. También se corrió la suite completa de
`DesafiosPlaywright` (453 tests): los mismos 7 fallos ya conocidos y anotados arriba
(`browser_permissions` x2, `chat`, `floating_menu`, `forgot_password` x3) siguen
fallando exactamente igual, sin ninguna regresión nueva. Quedan `/iframes_advanced` y
el índice `/frames` como pool real todavía sin agotar para una próxima entrada.

**`/iframes_advanced`: el último caso nuevo real del pool de `the-internet.herokuapp.com`
antes de quedar solo el índice `/frames`.** La página junta tres iframes que no se
automatizan igual que uno común, confirmado a mano con `curl` y con un script de
Playwright suelto antes de escribir ningún test: uno sandboxeado sin
`allow-same-origin`, uno `srcdoc` sin URL propia y uno que cuelga del shadow root
abierto de un custom element en vez de ser hijo directo de `<body>`. El dato que no
se podía adivinar sin probarlo: `frame_locator("#shadow-frame")` lo encuentra directo
desde la página, sin nombrar `<frame-host>` ni su shadow root en el camino, porque el
motor de selectores de Playwright atraviesa shadow roots abiertos solo -- a diferencia
de `querySelector()` del propio navegador, que se detiene en ese límite. Los 5 tests
nuevos se corrieron tres veces seguidas sin un solo fallo. También se corrió la suite
completa de `DesafiosPlaywright` (458 tests): los mismos 7 fallos ya conocidos y
anotados arriba (`browser_permissions` x2, `chat`, `floating_menu`,
`forgot_password` x3) siguen fallando exactamente igual, sin ninguna regresión nueva.
Queda el índice `/frames` como único real del pool de `the-internet.herokuapp.com`
todavía sin agotar.

**`forgot_password`: uno de los 7 fallos conocidos era un bug que el sitio ya
arregló, no un problema del sandbox.** Con el índice `/frames` como único resto
real del pool y sin acceso hoy a `uitestingplayground.com` (el certificado TLS
que devuelve ahora resuelve a un `*.azurewebsites.net` genérico de Microsoft, no
al dominio pedido -- la página está caída o migrada, no bloqueada por este
sandbox), esta entrada retoma la lista de 7 fallos sin investigar que quedó
anotada en la entrada de `/slow_api`: `browser_permissions` x2, `chat`,
`floating_menu`, `forgot_password` x3. Se eligió `forgot_password` porque sus
3 fallos comparten pinta de ser la misma causa, así que arreglarlo de una
resuelve tres de los 7 de golpe. Reproducido primero con `requests.post()` puro
contra `/forgot_password`, sin Playwright de por medio, con los mismos tres
inputs que usa la suite (`usuario@example.com`, vacío, texto sin arroba): los
tres dan **200** y redirigen a `/email_sent`, no el 500 que esperaban los tests
-- y la página de destino muestra siempre el mismo texto fijo, "Your e-mail's
been sent!", dentro de un `<div id="content">` sin ningún `<h1>` adentro (el
test viejo buscaba `page.locator("h1")`, que en esa página no existe). No es un
problema de este sandbox ni de la versión de Chromium: es un cambio real del
sitio, confirmado con una librería HTTP aparte y sin ningún navegador de por
medio. Se actualizó `ForgotPasswordPage.mensaje_confirmacion` para apuntar a
ese texto con `get_by_text(exact=True)` en vez de al `<h1>` que ya no está, y
los tres tests pasaron de esperar un 500 a afirmar lo que el sitio realmente
hace ahora: 200, redirección a `/email_sent` y el mensaje fijo visible, para
los tres inputs por igual -- la conclusión de la suite no cambia (el servidor
sigue sin validar el contenido del campo), solo cambió cuál es el código de
respuesta y dónde vive la confirmación. Los 4 tests de `test_forgot_password.py`
se corrieron tres veces seguidas sin un solo fallo. También se corrió la suite
completa de `DesafiosPlaywright` (458 tests) antes y después del cambio: antes,
los mismos 7 fallos ya conocidos; después, los otros 4 (`browser_permissions`
x2, `chat`, `floating_menu`) siguen fallando exactamente igual y nada más se
rompió -- es decir, los tres de `forgot_password` quedaron resueltos sin
ninguna regresión nueva. Quedan sin investigar `browser_permissions` x2,
`chat` y `floating_menu` para la próxima entrada de este tipo.

**`floating_menu`: el umbral de la aserción estaba atado a un layout que ya
cambió, no a un comportamiento real de `stickyfloat`.** Con el índice `/frames`
como único resto real del pool de `the-internet.herokuapp.com` (sigue
descartado: solo linkea a `/nested_frames`, ya cubierto, y a `/iframe`, el
WYSIWYG editable que esta suite no toca) y sin acceso hoy a
`uitestingplayground.com` (mismo síntoma que en la entrada anterior: el
certificado TLS que devuelve resuelve a un `*.azurewebsites.net` genérico de
Microsoft, no al dominio pedido), esta entrada retoma la lista de fallos sin
investigar: de los tres que quedaban (`browser_permissions` x2, `chat`,
`floating_menu`), los dos primeros resultaron **no reproducibles** --
`test_browser_permissions.py` y `test_chat.py` corrieron limpios varias veces
seguidas sin un solo fallo, así que lo que haya estado fallando ya no está
presente. El que sí reprodujo de forma perfectamente estable, siempre con el
mismo valor exacto, fue `floating_menu`:
`test_menu_permanece_cerca_del_borde_superior_al_scrollear` esperaba
`bounding_box()["y"] < 50` tras scrollear 2000px, y el valor real es
**69.984375px**, siempre, en cinco corridas con distintas cantidades de scroll
(500, 1000, 2000, 3000 y 5000px) medidas con un script de Playwright suelto,
sin pytest de por medio. No es flakiness: es que la posición del menú *antes*
de scrollear también cambió, de los 32px que documentaba una versión anterior
de este test a **99.375px** hoy -- el layout de la página ganó elementos por
encima del `#menu` (el bloque `#flash-messages`, vacío pero presente, entre
otros) que no estaban cuando se escribió el umbral original. El menú sigue
tan "flotante" como siempre -- sin la librería, a 99.375px de scroll
restaría 2000 y terminaría en -1901px, bien afuera del viewport -- solo que
su posición de reposo pegado arriba ya no es menor a 50px sino un valor
mayor, también estable. Se actualizó el umbral a `< 100` y se corrigieron
los números del comentario (y los de la nota correspondiente en "Decisiones y
bugs encontrados" más arriba) para que documenten la realidad medida en vez
de un valor que quedó viejo. Los 4 tests de `test_floating_menu.py` se
corrieron tres veces seguidas sin un solo fallo. También se corrió la suite
completa de `DesafiosPlaywright` (471 tests): los únicos 2 fallos fueron
`test_digest_auth.py::test_sin_credenciales_la_navegacion_no_cuelga_y_devuelve_401`
y `test_credenciales_incorrectas_tambien_devuelven_401`, y no cuentan como
hallazgo nuevo -- este sandbox no tiene la revisión de Chromium que pide
Playwright 1.61.0 (`chromium_headless_shell-1228`), así que la corrida usó
`/opt/pw-browsers/chromium` (revisión 1243) como sustituto temporal vía un
`conftest.py` local, borrado antes de este commit; `digest_auth` es
justamente el caso que la entrada anterior de este tipo documentó como
dependiente *de la versión exacta de Chromium*, así que una build distinta
volviendo a tirar `net::ERR_HTTP_RESPONSE_CODE_FAILURE` en vez de un 401
normal es un artefacto de ese sustituto, no una regresión real del sitio ni
de este cambio. Ningún otro test se vio afectado. Queda `browser_permissions`
y `chat` fuera de la lista de fallos pendientes (no reprodujeron), y el
índice `/frames` sigue como único resto real del pool de
`the-internet.herokuapp.com`.

**`test_bookings.py`: el archivo más viejo de `RestfulBookerTest` no seguía la
convención que ya tenían sus hermanos.** Repasado el pool completo antes de
escribir nada (los 76 links reales del menú de `the-internet.herokuapp.com`
contra los 73 slugs que ya tiene `DesafiosPlaywright`, confirmando que sigue
sin quedar ninguno real salvo el índice `/frames` ya descartado), y sin acceso
hoy de nuevo a `uitestingplayground.com` (mismo certificado genérico de
`*.azurewebsites.net`), esta entrada toma el camino de "mejora" en vez de caso
nuevo. `test_filtros.py` y `test_auth_errores.py` ya factorizan la creación de
una reserva en una única función `crear_reserva()` del propio archivo;
`test_bookings.py` -- el primero de los tres, nunca actualizado después --
seguía repitiendo a mano el mismo diccionario de 8 líneas en 6 de sus 11 tests.
Se agregó esa misma función (parametrizada en lo que de verdad varía entre
tests: nombre, precio, fechas, depósito y necesidades) y se reescribieron esos
6 tests para usarla. De paso, dos hallazgos menores: `import pytest` nunca se
usaba en el archivo (no hay un solo `@pytest.mark` ni fixture propia definida
ahí), y `test_reserva_patch` -- mal nombrado, parecía una variación de
`test_patch_reserva` dos líneas arriba -- en realidad probaba otra cosa por
completo: un PATCH sin cookie de token, que tiene que dar 403 igual que ya
prueban `test_put_sin_token_responde_403` y `test_put_con_token_invalido...`
en `test_auth_errores.py` para PUT. Se renombró a
`test_patch_sin_token_responde_403` para que el nombre diga lo que el test
confirma, y se le sacó la reserva completa que armaba sin usar (solo hacía
falta un id cualquiera para intentar el PATCH). La suite completa (29 tests)
se corrió tres veces seguidas sin un solo fallo. No se tocaron
`test_filtros.py` ni `test_auth_errores.py`: cada archivo de esta carpeta
define su propio `crear_reserva()` a propósito, con la forma que necesita
cada uno -- subirlos a un helper común en `conftest.py` hubiera sido forzar
una abstracción compartida donde el repo ya eligió, de forma consistente,
tres funciones chicas y locales.

**`browser_permissions` y `chat`: dos de dos fallos reales de Chromium, no flakiness
del sandbox.** Repasado el pool completo antes de escribir nada otra vez (sigue sin
quedar ningún real salvo el índice `/frames`, y hoy tampoco hubo problema de acceso a
`uitestingplayground.com`, pero ya no queda ningún caso suyo sin cubrir), esta entrada
corrió la suite completa de `DesafiosPlaywright` como punto de partida: **3 fallos**
sobre 471 tests, los dos mismos archivos que una entrada anterior (la de
`floating_menu`) había marcado como "no reprodujo, puede ser flakiness vieja". Tres
corridas más seguidas de esos dos archivos solos confirmaron que esta vez sí son
estables -- 2 ó 3 de 3 fallando siempre con el mismo mensaje, nunca al azar -- así que
se investigó cada uno a fondo en vez de volver a anotarlos como pendientes.

`test_chat.py::test_controles_estan_deshabilitados_hasta_conectar_y_unirse` esperaba
que el botón de unirse estuviera deshabilitado justo después de `page.goto()`, antes
de que el WebSocket terminara de conectar. Confirmado con un script de Playwright
suelto, sin pytest de por medio, corrido 5 veces seguidas: en este sandbox el
handshake del WebSocket siempre termina *antes* de que `page.goto()` devuelva el
control -- `#status` ya dice "Connected" y `#join` ya está habilitado en el primer
chequeo posible. No es que el estado "Connecting" no exista (el propio servidor lo
manda primero), es que acá es más rápido que cualquier aserción hecha después de
navegar. La solución no fue estirar un timeout ni inventar un `wait_for_timeout`:
`page.route_web_socket()` (soportado desde Playwright 1.48, confirmado disponible en
el 1.61.0 que fija `requirements.txt`) deja interceptar el handshake real y demorar a
mano el único paso de `connect_to_server()`, sin tocar ningún mensaje que vaya a pasar
por la conexión real -- confirmado con el mismo script suelto, 3 de 3 corridas viendo
"Connecting" / `join` deshabilitado en el chequeo inmediato. Se aplicó esa ruta
únicamente en este test (los otros cinco de `test_chat.py` no la necesitan, ya pasan
por `esperar_conectado()` antes de mirar nada).

`test_browser_permissions.py` tenía dos fallos con la misma causa de fondo: el propio
comentario del archivo decía que `writeText()` ("Copy") no exige ningún permiso de
Chromium, y que un intento fallido de `readText()` ("Paste") sin permiso resolvía la
tabla a "denied" solo, como efecto colateral. Confirmado a mano contra el sitio real
con un script de Playwright suelto (sin otorgar nada): "Copy" ahora falla con "Copy
failed: NotAllowedError", y otorgar sólo el permiso `clipboard-write` (nunca
`clipboard-read`, que sigue sin hacer falta) alcanza para que pase a "Copied: ..." --
tres corridas seguidas, mismo resultado las tres. "Paste" sigue fallando igual que
antes (`NotAllowedError`, eso no cambió), pero la tabla ya no se mueve de "prompt" a
"denied" por ese intento fallido: queda en "prompt", sin que nadie la haya tocado --
confirmado también con tres corridas sueltas. Los dos son cambios reales de una
versión más nueva de Chromium (más estricta exigiendo el permiso de escritura, y que
ya no resuelve permisos como side effect de un intento fallido), no nada de este
sandbox ni de este repo. Se renombraron los dos tests para que el nombre diga lo que
pasa ahora (`test_copiar_al_portapapeles_necesita_clipboard_write_no_clipboard_read`,
`test_pegar_sin_el_permiso_otorgado_falla_y_el_estado_sigue_en_prompt`) y se
actualizaron sus aserciones y comentarios. Los 12 tests de `test_browser_permissions.py`
más los 6 de `test_chat.py` se corrieron tres veces seguidas sin un solo fallo. También
se corrió la suite completa de `DesafiosPlaywright` (471 tests) dos veces seguidas al
final: las dos, sin un solo fallo -- no queda ningún resto pendiente de investigar por
ahora. De paso, se completaron ocho anotaciones de tipo que faltaban en handlers
locales de diálogo (cinco en `test_alerts.py`, dos en `test_class_attribute.py`) y en
un callback de `page.on("response", ...)` (uno en `test_broken_images.py`),
encontradas recorriendo el AST de cada archivo de las cinco suites de Python en
busca de funciones sin anotar su tipo de retorno.

**`DesafiosPlaywright/conftest.py`: se centralizaron los 29 fixtures de página que
seguían duplicados archivo por archivo.** `UiTestingPlaygroundTest/conftest.py` ya
había pasado por este mismo refactor hace varias entradas; `DesafiosPlaywright` --la
suite más grande del repo, con 76 archivos de test-- nunca lo tuvo, así que cada uno
de sus ~29 casos "navegar y devolver el Page Object" (`checkboxes_page`, `hovers_page`,
`windows_page`, etc.) seguía copiado y pegado en su propio archivo. Se movieron todos a
`conftest.py`, incluido el comentario que explicaba por qué `/autocomplete` navega con
`?delay=50`. Quedaron deliberadamente afuera los fixtures que hacen algo más que
"navegar y construir" -- `browser_context_args` propio de `test_geolocation.py` y de
`test_secure_file_download.py`, el contexto a medida de `test_locale.py`, y los que
esperan una conexión real (`chat_page`, `websocket_page`) o fijan un viewport
(`responsive_page`) -- porque centralizarlos aplicaría ese comportamiento a toda la
suite en vez de a un solo archivo. La migración destapó una colisión de nombres real:
`test_form_validation.py` y `test_large_form.py` definían cada uno su propio fixture
llamado igual, `form_page`, apuntando a dos Page Objects distintos -- invisible
mientras cada uno vivía aislado en su archivo, hubiera roto en silencio al compartir
`conftest.py` (el segundo pisa al primero y ningún test de `test_form_validation.py`
notaría que está recibiendo un `LargeFormPage`). Se renombró el de `test_large_form.py`
a `large_form_page` antes de mover nada. Limpiados también los imports de `BASE_URL` y
`Page` que quedaron sin uso en cada archivo migrado, confirmado archivo por archivo con
`pyflakes` en vez de a ojo. La suite completa (471 tests) se corrió dos veces seguidas
después del cambio, sin un solo fallo.

**`TestX`: los tres tests de login más viejos del repo seguían con el código previo a
todas las convenciones de este archivo.** Recorriendo el árbol completo antes de
escribir nada (el pool real de las cuatro fuentes sigue agotado salvo el índice
`/frames`), `Test_Login.py`, `Test_Login_Error.py` y `Test_Login_Username.py`
resultaron ser los únicos tres archivos de test de todo el repo con el nombre en
PascalCase en vez de `test_snake_case.py`, y el escaneo por AST que ya había revisado
las otras cinco suites de Python en busca de funciones sin tipo de retorno nunca había
tocado `TestX` en esa pasada. Los tres compartían el mismo patrón: `import pytest` sin
usar, el parámetro `page` sin anotar, ninguna función con `-> None`, y un login armado
a mano (`LoginPage(page)`, `login.navigate()`, `login.login(...)`) en vez de la fixture
`login_as` que `conftest.py` ya ofrece desde una entrada anterior -- la misma fixture
que ya usan `test_logout.py` y `test_usuario_bloqueado.py` para el mismo flujo de
login. Se consolidaron los tres en un único `test_login.py` (un archivo por feature,
como ya hace el resto de `TestX`), tipado, usando `login_as` y aserciones con
`expect()` en vez de comparar strings a mano contra `inner_text()`. Los 3 tests se
corrieron dos veces seguidas sin un solo fallo. También se corrió la suite completa de
`TestX` (41 tests) dos veces seguidas: la primera con un fallo aislado en
`test_performance_glitch_user_el_delay_es_intermitente_no_constante` (el propio test ya
documenta que el delay es intermitente, ~70% de las corridas, no el 100%), la segunda
sin ningún fallo -- confirmando que es la flakiness real y ya conocida del sitio, no una
regresión de este cambio.

**`test_broken_images.py`: el único archivo de `DesafiosPlaywright` que seguía repitiendo
"goto + instanciar" a mano después de la migración a `conftest.py`.** Repasado el árbol
completo antes de escribir nada (el pool real de las cuatro fuentes sigue agotado salvo
el índice `/frames`, ya descartado), correr `pyflakes` sobre todo el repo -- salvo
`IspbossTest/`, fuera de alcance -- encontró dos hallazgos reales: un import de
`Locator` sin usar en `UiTestingPlaygroundTest/UploadPage.py` (quedó del tipado de una
entrada anterior, ningún método del archivo lo necesita) y una variable local
`broken_images_page` en `test_broken_images.py` asignada y nunca leída en
`test_el_src_de_cada_imagen_determina_si_responde_200_o_404`. Investigando esa segunda
antes de borrarla sola: el archivo entero había quedado afuera de la migración de los
~29 fixtures "navegar y construir" a `DesafiosPlaywright/conftest.py` de la entrada
anterior, así que sus tres tests seguían instanciando `BrokenImagesPage(page)` a mano.
Se agregó la fixture `broken_images_page` a `conftest.py` y se migraron los dos tests
que sí siguen el patrón simple; el tercero (`test_el_src_de_cada_imagen...`) no puede
usarla porque necesita registrar el listener `page.on("response", ...)` *antes* del
`goto()` para no perderse las respuestas de las imágenes que el navegador dispara
apenas arranca a parsear el HTML -- se documentó esa razón en un comentario en vez de
dejar la excepción sin explicar, y se borró la variable muerta que ya no hacía falta
ahí. Se sacó también el import de `Locator` en `UploadPage.py`. `pyflakes` sobre todo
el repo (salvo `IspbossTest/`) volvió a correr limpio después de los dos cambios.
`test_broken_images.py` se corrió tres veces seguidas sin un solo fallo. También se
corrió la suite completa de `DesafiosPlaywright` (471 tests): 5 fallos, ninguno en los
archivos tocados por este cambio -- los 2 de `test_digest_auth.py` son el mismo
artefacto ya documentado del sustituto de Chromium que usa este sandbox (ver la entrada
de `floating_menu` más arriba), y de los otros 3 (`test_advanced_iframes.py` x2,
`test_browser_permissions.py` x1) solo `test_pegar_sin_el_permiso_otorgado_falla_y_el_
estado_sigue_en_prompt` reprodujo de forma estable en una segunda corrida de esos tres
archivos solos -- los de `advanced_iframes` no, cada corrida falló en un test distinto,
así que es flakiness real del sitio. Queda ese fallo de `browser_permissions` anotado
para la próxima entrada de este tipo, ya que la entrada anterior sobre este mismo
archivo lo había dejado pasando limpio.

**La tabla de "Qué cubre" llevaba varias entradas sin actualizarse: dos de sus números
ya no reflejaban el repo real.** Recorrido el árbol completo antes de escribir nada (el
pool real de las cuatro fuentes sigue agotado, con el índice `/frames` ya descartado, y
`pyflakes` sobre todo el repo salvo `IspbossTest/` no encontró ningún hallazgo nuevo:
las dos entradas anteriores ya habían dejado esto limpio), se recontaron con
`pytest --collect-only` los nueve números de la tabla en vez de confiar en los que ya
estaban escritos -- el mismo motivo por el que una entrada anterior encontró páginas
sin cubrir recorriendo el menú real de `the-internet.herokuapp.com` en lugar de la
lista guardada. Siete de los nueve coincidían, pero dos se habían quedado atrás de
entradas que sumaron tests sin tocar esta tabla: `DesafiosPlaywright` figuraba con 437
y tiene 471 (la diferencia son los tests de `/slow` y `/iframes_advanced`, agregados
después de la última vez que se actualizó la tabla), y `TestX` figuraba con 38 y tiene
41 (la diferencia es `test_visual_user.py`, el sexto usuario de prueba, agregado en la
misma situación). El total general de "708 casos de prueba" del párrafo inicial sumaba
los nueve números viejos de la tabla, así que también quedó desactualizado: pasa a 776,
la suma real de `IspbossTest` (3) + `DesafiosPlaywright` (471) + `UiTestingPlaygroundTest`
(155) + `TestX` (41) + `ReqResTest` (30) + `RestfulBookerTest` (29) + `ApiTest` (15) +
`postman/` (22) + `practica/` (10). Los otros siete números de la tabla, y el conteo de
`postman/` (11 requests de la colección, corridos dos veces en CI -- con y sin
environment -- de ahí el 22) se confirmaron correctos y no se tocaron.

**`entry_ad`: una race real de cookies que no se pudo cerrar de forma determinística,
y `practica/`: los únicos ocho métodos del repo (fuera de `IspbossTest/`) sin tipar.**
Antes de escribir nada, de nuevo recorrido el árbol completo (pool de las cuatro
fuentes sigue agotado, `/frames` como único resto ya descartado) y corrida la suite
completa de `DesafiosPlaywright` (471 tests): 2 fallos, `test_chat.py::test_avisa_
cuando_alguien_se_va` y `test_entry_ad.py::test_reiniciar_nunca_reactiva_el_anuncio`.
El de `chat` no reprodujo en tres corridas sueltas de ese archivo solo -- la misma
pinta de flakiness bajo carga que ya quedó descartada para `browser_permissions` y
`chat` en una entrada anterior, solo que esta vez en otro test del mismo archivo. El
de `entry_ad` sí reprodujo de forma estable (2 de 3 corriendo el archivo solo), y la
investigación encontró una causa real y nueva: clickear `#restart-ad` no dispara solo
el `$.post('/entry-ad')` roto que ya documentaba el comentario de ese test, dispara
**cuatro** cosas a la vez que compiten por la misma cookie de sesión (un rolling
session de Rack, que se reescribe y refirma en cada respuesta) -- ese POST roto, un
segundo POST a `/entry_ad` (el bueno) porque el click en un link fuera de `.modal`
burbujea hasta `$('body').on('click', dismissedAd)`, la navegación por default del
propio link (`href=""` sin `preventDefault()`) y el `location.reload()` que programa
el handler. Confirmado con scripts de Playwright sueltos, sin pytest, mirando el log
de red de cada corrida. Se probó reemplazar los `wait_for_timeout` fijos del test por
`page.wait_for_load_state("networkidle")` (después del click y después del segundo
`goto()`) con la hipótesis de que bastaba con esperar a que las cuatro terminaran: en
una primera tanda de 10 corridas sueltas con ese cambio salió 10 de 10 sin fallar, pero
una segunda tanda -- con pytest, el archivo completo, y después 20 corridas sueltas de
ese único test -- volvió a mostrar el mismo fallo entre 1 de 4 y 4 de 20 veces. Es
decir, `networkidle` reduce la frecuencia pero no la elimina: el problema no es que
falte esperar, es que el navegador ya mandó las cuatro solicitudes casi en simultáneo
antes de que exista nada que esperar, y cuál de las cuatro respuestas termina de
aplicarse último depende de timing de red real, no de nada que un cliente pueda forzar
desde afuera sin bloquear alguna de las cuatro a propósito (lo que cambiaría el
comportamiento real que el test quiere observar). No se encontró una forma
determinística de cerrar esto en el tiempo de esta entrada, así que **se abandonó el
intento sobre `entry_ad`** sin tocar el archivo -- queda esta nota en vez de un fix a
medias, y el hallazgo en sí (la race de cuatro solicitudes concurrentes por un solo
click) es nuevo y real, documentado acá para no perderlo.

Pasando al segundo caso: recorrido con un script por AST los directorios que las
entradas de tipado anteriores nunca habían tocado (`ApiTest`, `ReqResTest`,
`RestfulBookerTest`, `practica/`) -- los primeros tres ya estaban completamente
tipados, pero `practica/` tenía ocho funciones y métodos sin ningún tipo: los tres
validadores de `ejercicio4.py`, los dos métodos de `SistemaAbonados` en `ejercicio6.py`,
`validar_dni` de `ejercicio2.py`, y los tres métodos de `LoginPage` en
`RepasoPlaywright/` (que tampoco tenía el import de `Page` ni heredaba ninguna
convención de tipado del resto del repo). Se completaron los ocho, más las siete
funciones de test de `practica/EjerciciosPython/test_abonados.py` y
`test_endpoint_funciona.py` y las dos de `RepasoPlaywright/test_login.py`, que
tampoco anotaban su `-> None`. `pyflakes` sobre todo el repo (salvo `IspbossTest/`)
corrió limpio después del cambio. Los 10 tests de `practica/` (8 de `pytest` +
2 de Playwright) se corrieron dos veces seguidas sin un solo fallo, y los seis
scripts sueltos de `EjerciciosPython/` (`ejercicio1.py` a `ejercicio6.py`, que no son
tests sino ejemplos que imprimen por consola) se ejecutaron a mano las mismas dos
veces para confirmar que el output no cambió.

**`mypy` nunca se había corrido sobre este repo -- solo `pyflakes` y escaneos por AST
en busca de anotaciones faltantes, ninguno de los dos detecta un tipo mal usado.**
Con el pool de las cuatro fuentes todavía agotado (`/frames` como único resto ya
descartado, y confirmado de nuevo hoy con un script suelto que el propio `/iframe`
-- el WYSIWYG que varias entradas venían dejando afuera por si quedaba de solo
lectura -- es el mismo editor de TinyMCE de un solo iframe que ya cubre
`test_tinymce.py` sobre `/tinymce`, no uno anidado dentro de otro: no hay caso nuevo
ahí, solo el mismo cubierto con otra URL), correr `mypy --ignore-missing-imports`
por primera vez sobre cada carpeta (una por una, porque sin `__init__.py` dos
`GeolocationPage.py` de carpetas distintas colisionan como "mismo módulo" si se las
pasa juntas) encontró 41 errores reales en `DesafiosPlaywright` -- varios no son
ruido de tipado estricto sino accesos sin guardia a valores que la propia librería
marca como opcionales. Se investigaron y corrigieron dos focos concretos, dejando el
resto anotado para no perder el rastro:

`DesafiosPlaywright/base_page.py` -- el loader dinámico que carga
`shared/base_page.py` por ruta absoluta para que las ocho suites de Python no
colisionen de nombre -- nunca confirmaba que `importlib.util.spec_from_file_location`
hubiera encontrado el archivo antes de usar `_spec.loader`: en la práctica siempre lo
encuentra (la ruta es relativa al propio archivo, no depende de nada externo), pero
el tipo real de la función es `ModuleSpec | None`, y de ahí cuelga literalmente cada
test del repo que importa `BasePage`. Se agregó un `assert` explícito en vez de un
cast silencioso, para que un cambio futuro que sí rompa esa ruta falle con un mensaje
claro en vez de un `AttributeError` críptico.

El segundo foco fue el mismo patrón repetido en cuatro archivos de test:
`page.goto()` devuelve `Response | None` (puede ser `None` en navegaciones sin
documento, como un cambio de hash), y `test_status_codes.py`,
`test_forgot_password.py` y `test_network_console.py` leían `.status`, `.url` o
`.headers` de esa respuesta sin confirmarlo antes -- en los tres casos funciona
porque la navegación real siempre devuelve un documento, pero el tipo no lo
garantiza. `test_digest_auth.py` tenía el mismo problema además con
`page.context.browser`, que también es `Browser | None` (una `BrowserContext`
creada por `launch_persistent_context()` no tiene un `Browser` dueño, aunque la de
este test sí). Se agregaron los `assert` correspondientes en los cinco lugares, sin
tocar ninguna aserción existente. `mypy` sobre los cinco archivos corrió limpio
después del cambio, y también `pyflakes`. Los tests de esos cuatro archivos (25 en
total) se corrieron dos veces seguidas: 21 en verde las dos veces, y los mismos 2
fallos ya documentados en la entrada de `floating_menu` (`test_digest_auth.py`
contra el sustituto de Chromium que usa este sandbox, revisión 1243 en vez de la
1228 que pide Playwright 1.61.0, vía un `conftest.py` local con
`browser_type_launch_args` apuntando a `/opt/pw-browsers/chromium`, borrado antes de
este commit) -- ninguna regresión nueva.

Quedan 56 errores más sin tocar para una próxima entrada de este tipo, todos del
mismo tipo de hallazgo (acceso sin guardia a un valor opcional, o un tipo pasado
donde la librería espera otro) y no simple ruido:
`PointerEventsPage.py`/`HorizontalSliderPage.py`/`FloatingMenuPage.py` y sus tests
(`bounding_box()` también devuelve `FloatRect | None`, el mismo patrón que
`base_page.py` pero con coordenadas en vez de un loader), `test_responsive.py`
(`set_viewport_size()` quiere un `ViewportSize`, no cualquier `dict`), los `json=`
de `requests` en `ApiTest`/`RestfulBookerTest` (esperan un alias `JsonType` más
estricto que `dict[str, object]`), y 15 errores más en `UiTestingPlaygroundTest`
(el mismo patrón de `bounding_box()`, más `get_attribute()` y `text_content()`
devolviendo `str | None` sin guardia en `test_select.py`, `test_nbsp.py`,
`test_verify_text.py` y `test_dynamic_id.py`).

**Segunda entrada de `mypy`, con el pool de las cuatro fuentes todavía agotado** (se
confirmó de nuevo contra el sitio real que no quedan páginas nuevas en
the-internet.herokuapp.com ni en uitestingplayground.com, y que los items de
SauceDemo y de ReqRes/Restful Booker que seguía listando el pool de esta rutina
también están cubiertos ya): se corrigieron los 56 errores que había quedado
documentados arriba, más 3 nuevos que `mypy` no había señalado hasta ahora porque
nunca se había corrido sobre `TestX`.

`PointerEventsPage.py`, `HorizontalSliderPage.py` y `FloatingMenuPage.py`
tenían el mismo patrón sin guardia que el loader de `base_page.py`, pero con
`bounding_box()` en vez de `spec_from_file_location`: esa llamada también
devuelve `FloatRect | None` (puede dar `None` si el elemento no tiene layout
en ese instante), y las tres lo indexaban directo. Se agregaron los `assert`
correspondientes y se tipó `_mover_mouse_al_centro` con `FloatRect` en vez de
un `dict` genérico. `test_responsive.py` tenía el mismo problema dos veces --
`bounding_box()` sin guardia dentro de dos generadores -- más
`set_viewport_size()` recibiendo un `dict` plano en vez de `ViewportSize`;
se resolvió con una función `_x()` que hace el assert una sola vez y
tipando las dos constantes de viewport.

`test_context_menu.py` no era un caso de `Optional`: el `func-returns-value`
que marcaba `mypy` era por el truco de armar una tupla
`(mensajes.append(...), dialog.accept())` dentro del propio lambda del
listener de `dialog` para hacer dos cosas con una sola expresión -- funciona
en runtime porque Python evalúa la tupla igual, pero `list.append()` no
devuelve nada útil y usarlo ahí no tiene sentido para el tipo. Se cambió a
una función con nombre que hace las dos cosas como dos statements, en los dos
tests que repetían el patrón.

`TestX/base_page.py` -- el mismo loader dinámico de `shared/base_page.py` que
ya se había corregido en `DesafiosPlaywright`, copiado en esta suite sin el
`assert` -- tenía los tres errores idénticos (`mypy` nunca se había corrido
sobre `TestX` hasta esta entrada). Se aplicó el mismo fix. Por el mismo motivo
se corrigió `UiTestingPlaygroundTest/base_page.py`, que tenía la copia exacta.

`ApiTest/test_api_post.py`, `test_api_put.py` y `RestfulBookerTest/test_bookings.py`
pasaban un diccionario con valores de distinto tipo (`str` e `int`, y en
`test_bookings.py` también un `dict` anidado) como `json=` de `requests` sin
anotar la variable: sin una anotación explícita, `mypy` infiere el tipo más
amplio que encuentra (`dict[str, object]`), que el alias `JsonType` de
`requests` no acepta. Se anotaron las variables (`dict[str, str | int]` en
`ApiTest`, `dict[str, Any]` en `test_bookings.py` por el anidamiento) en vez
de tocar los valores reales que se mandan.

`UiTestingPlaygroundTest/ScrollbarsPage.py` tenía el mismo caso que
`FloatingMenuPage.py`: dos métodos tipados `-> dict | None` que en realidad
devuelven `FloatRect | None`. `test_scrollbars.py`, `test_visibility.py`
(dos veces) y `test_geolocation.py` leían un `bounding_box()` o un
`get_attribute()` sin guardia; `test_verify_text.py` lo mismo con
`text_content()`. `test_select.py` tenía dos casos distintos: un
`texto_crudo_de_la_opcion()` sin guardia, y un test que a propósito le pasa
un `Pattern` compilado a `select_option(label=...)` para confirmar que
Playwright lo rechaza con `TypeError` en runtime -- ahí no hay nada que
guardar, porque el error es el punto del test, así que se marcó con
`# type: ignore[arg-type]` en vez de forzar un tipo que no es el que se
quiere probar. `test_dynamic_id.py` repetía el guardia faltante en dos
lugares con `id_actual()`. `test_nbsp.py` tenía el mismo patrón una vez más.

`mypy --ignore-missing-imports` corre limpio ahora sobre las nueve carpetas
del repo con código propio (`DesafiosPlaywright`, `UiTestingPlaygroundTest`,
`TestX`, `ApiTest`, `RestfulBookerTest`, `ReqResTest`, `practica/EjerciciosPython`,
`practica/RepasoPlaywright` y `shared`) -- no queda ningún error pendiente de
esta serie. `pyflakes` también corre limpio sobre las carpetas tocadas. Los
15 archivos de test afectados, incluidos los que no se tocaron pero dependen
de un Page Object que sí cambió (75 tests: 28 en `DesafiosPlaywright`, 34 en
`UiTestingPlaygroundTest`, 2 en `ApiTest`, 11 en `RestfulBookerTest`) corrieron
dos veces seguidas en verde. Las suites completas de `DesafiosPlaywright`
(471 tests) y `UiTestingPlaygroundTest` (155 tests) corrieron una vez más
cada una para confirmar que el cambio no afectó nada fuera de los archivos
tocados: 468 y 155 en verde respectivamente, con los mismos 3 fallos ya
documentados en `DesafiosPlaywright` (2 de `digest_auth` + 1 de
`browser_permissions`, ambos por el sustituto de Chromium de este sandbox) y
ninguno nuevo. `TestX` (41 tests) corrió una vez completa: 39 o 40 en verde
según la corrida, con los dos fallos ya conocidos y documentados en sus
propias entradas (`performance_glitch_user`, intermitente por diseño, y la
imagen distorsionada de `visual_user`, sensible al renderizado del sustituto
de Chromium) -- ninguno en los archivos de este commit, que no tocó ningún
test de `TestX`, solo su `base_page.py`.

**`mypy` y `pyflakes` corrían limpios en el repo, pero solo porque alguien se
acordaba de correrlos a mano antes de cada commit.** Con el pool de las cuatro
fuentes agotado otra vez (se volvió a confirmar contra the-internet.herokuapp.com,
uitestingplayground.com, SauceDemo y ReqRes/Restful Booker), nada en la integración
continua impedía que un cambio futuro reintrodujera un acceso sin guardia a un
`Optional` -- como los que se vinieron corrigiendo en las dos entradas anteriores --
sin que nadie lo notara hasta la próxima pasada manual. Se sumó un trabajo `lint` al
workflow de GitHub Actions (`.github/workflows/tests.yml`) que corre `mypy
--ignore-missing-imports .` y `pyflakes .` por separado en cada una de las carpetas
con código propio (la misma lista que ya corre tests: `DesafiosPlaywright`,
`UiTestingPlaygroundTest`, `TestX`, `ApiTest`, `RestfulBookerTest`, `ReqResTest`,
`practica/EjerciciosPython`, `practica/RepasoPlaywright` y `shared`), una por carpeta
y no desde la raíz, por el mismo motivo documentado arriba para el trabajo de tests:
mezclar módulos de distintas carpetas rompe la resolución de mypy (`TestX` en
particular falla con "Source file found twice under different module names" si se lo
corre junto con las demás desde la raíz, porque sus tests lo importan como paquete
-- `from TestX.LoginPage import ...` -- mientras que las otras ocho carpetas no).
`IspbossTest` no entra en este trabajo, igual que no entra en el de tests: automatiza
un sistema real de un empleador y no corre en esta integración continua.

Se agregaron `mypy`, `pyflakes` y sus dependencias (`mypy_extensions`, `pathspec`,
`ast-serialize`, `librt`) a `requirements.txt`, con las mismas versiones que ya
venían usándose a mano en este repo, para que el job de lint no dependa de instalar
nada por fuera del archivo que ya usan todos los demás jobs. Antes de commitear se
corrieron `mypy` y `pyflakes` dos veces seguidas en las nueve carpetas, tal como
quedarían en el job nuevo (desde cada carpeta, no desde la raíz): limpio en las dos
corridas, sin ningún hallazgo nuevo. No se tocó ningún archivo de test ni ningún
Page Object -- el cambio es sólo el workflow y el `requirements.txt`.

**`DesafiosPlaywright/conftest.py`: se migraron 14 archivos más del patrón "goto +
instanciar" a mano que había quedado fuera de las dos migraciones anteriores.** Con
el pool de las cuatro fuentes todavía agotado (se volvió a confirmar contra
the-internet.herokuapp.com, uitestingplayground.com, SauceDemo y ReqRes/Restful
Booker, página por página, antes de tocar nada), se repasó el árbol completo de
`DesafiosPlaywright` buscando los archivos que seguían sin usar `conftest.py`: la
migración de los 29 fixtures de página de hace varias entradas, y la de
`broken_images_page` que le siguió, nunca llegaron a `test_add_remove_elements.py`,
`test_advanced_shadow_dom.py`, `test_canvas.py`, `test_exit_intent.py`,
`test_floating_menu.py`, `test_form_authentication.py`, `test_horizontal_slider.py`,
`test_infinite_scroll.py`, `test_inputs.py`, `test_javascript_alerts.py`,
`test_jqueryui_menu.py`, `test_key_presses.py`, `test_shadow_dom.py`, `test_svg.py` ni
`test_tinymce.py` -- los 14 seguían con el mismo `page.goto(f"{BASE_URL}/...")` +
`XPage(page)` copiado en cada una de sus funciones.

Se sumaron 15 fixtures a `conftest.py` (una por Page Object, más el caso de abajo).
Los tests que además necesitan el objeto `page` real -- por `page.once("dialog",
...)`, `page.wait_for_timeout()`, `page.expect_navigation()`/`expect_download()`,
`page.url`, `page.evaluate()` o `page.get_by_text()` -- lo siguen recibiendo como
segundo parámetro junto con el Page Object, el mismo patrón que ya usan
`test_windows.py`, `test_responsive.py` y `test_spa.py` desde la migración original.
Quedaron deliberadamente afuera de esta tanda `test_accessibility_issues.py` (navega
a `/accessibility_issues` y a `/accessibility_issues?fixed=true` según el test),
`test_status_codes.py` y `test_subdirectories.py` (cada test parametriza una URL
distinta), `test_dynamic_content.py` y `test_dynamic_loading.py` (cada test arma su
propia URL, con querystring o un sufijo numérico distinto), `test_disappearing_elements.py`
y `test_notification_message.py` (navegan a la misma URL varias veces dentro de un
mismo test, en un loop, para forzar un estado al azar) y `test_redirector.py` (un
solo test de los cuatro del archivo usa el Page Object; una fixture ahí no evitaría
ninguna duplicación real) -- ninguno encaja en el patrón simple de "navegar una vez y
devolver la página".

La migración destapó una colisión de nombres como la de `form_page` en la entrada
original: `test_advanced_shadow_dom.py` y `test_shadow_dom.py` usaban, cada uno en su
propio archivo, la misma variable local `shadow_dom_page` para dos Page Objects
distintos (`AdvancedShadowDomPage` y `ShadowDomPage`). Se renombró la fixture y todos
los usos del primero a `advanced_shadow_dom_page` antes de tocar `conftest.py`, para
no repetir en silencio el mismo bug que ya se había encontrado con `form_page`.
También se limpiaron los imports de `BASE_URL` y `Page` que quedaron sin uso en los
archivos que no volvieron a necesitarlos, confirmado con `pyflakes` en vez de a ojo.

Los 96 tests de los 15 archivos migrados se corrieron dos veces seguidas: 96 en verde
las dos veces (contra el mismo `conftest.py` local con `browser_type_launch_args`
apuntando a `/opt/pw-browsers/chromium` que ya documentan las entradas de
`floating_menu` y de `mypy`, borrado antes de este commit). `mypy
--ignore-missing-imports .` y `pyflakes .` sobre toda la carpeta corrieron limpios
después del cambio. Quedan los ocho archivos de arriba, más los que ya estaban
documentados como excluidos a propósito desde la migración original (`geolocation`,
`locale`, `chat`, `websocket`, `responsive`, `secure_file_download`), para una futura
entrada de este mismo tipo si alguna vez conviene revisarlos de nuevo.

**`DesafiosPlaywright/conftest.py`: una fixture más que se había quedado afuera de
todas las migraciones anteriores, `test_dialog.py`.** Con el pool de las cuatro
fuentes agotado otra vez (vuelto a confirmar página por página contra
the-internet.herokuapp.com -- que además resultó ser el mismo sitio que
`bonigarcia.dev/selenium-webdriver-java/` listaba como "Frames": un simple menú con
dos links a `/nested_frames` y `/iframe`, ambos ya cubiertos, no un caso nuevo -- y
contra uitestingplayground.com, SauceDemo y ReqRes/Restful Booker), se repasó de
nuevo el árbol de `DesafiosPlaywright` buscando archivos sin fixture propia.
`test_dialog.py` no estaba en ninguna de las dos listas de exclusión documentadas
arriba (ni "navega distinto por test" ni "hace algo más que navegar"): sus 9 tests
repetían, sin ninguna excepción, el mismo `page.goto(f"{BASE_URL}/dialog")` +
`NativeDialogPage(page)` -- un caso más limpio incluso que
`test_accessibility_issues.py`, que si tiene dos tests con una URL distinta.

Se sumó la fixture `dialog_page` a `conftest.py` y se migraron los 9 tests. Los dos
que además necesitan `page` real para `page.keyboard.press("Escape")` lo siguen
pidiendo, pero a través de `dialog_page.page` en vez de un segundo parámetro de
fixture -- el mismo patrón que ya usa `test_css_selectors.py` en
`UiTestingPlaygroundTest`, y uno menos para que pytest resuelva por test. Los 9
tests se corrieron tres veces seguidas en verde (contra el mismo `conftest.py` local
de siempre, borrado antes de este commit), y después la carpeta completa: 467 en
verde de 471, con las 4 fallas de siempre y ya documentadas en este mismo README
(`digest_auth` con un 401 que a veces no llega por la red del sandbox, y el permiso
de `clipboard-read` que Chromium cambió) -- ninguna nueva, ninguna en
`test_dialog.py`. `mypy --ignore-missing-imports .` y `pyflakes .` sobre toda la
carpeta, limpios.

Quedan sin esta fixture, confirmado con el mismo repaso: `test_cookie_consent.py`,
`test_typos.py`, `test_tables.py` y `test_challenging_dom.py`, entre otros -- la
migración se frena acá a propósito, un archivo por entrada, para poder correr y leer
cada tanda sin apurar el chequeo.

**`DesafiosPlaywright/conftest.py`: la fixture de `test_cookie_consent.py` que
seguía en la lista de pendientes de la entrada anterior.** Con el pool de las
cuatro fuentes todavía agotado (se volvió a confirmar contra
the-internet.herokuapp.com, uitestingplayground.com, SauceDemo y ReqRes/Restful
Booker antes de tocar nada), tocaba el siguiente archivo de la cola documentada
arriba. Los 8 tests de `test_cookie_consent.py` repetían, sin ninguna excepción,
el mismo `page.goto(f"{BASE_URL}/cookie_consent")` + `CookieConsentPage(page)` --
ninguno navega a una URL distinta ni hace algo más que eso antes de operar sobre
la página, así que encaja en el patrón simple igual que `dialog_page` en la
entrada anterior.

Se sumó la fixture `cookie_consent_page` a `conftest.py`, en su lugar alfabético
entre `context_menu_page` y `custom_dropdown_page`, y los 8 tests pasaron a
recibirla como parámetro en vez de repetir las dos líneas. Ningún locator ni
ninguna aserción cambió. Los 8 tests se corrieron tres veces seguidas en verde
(contra el mismo `conftest.py` local con `browser_type_launch_args` apuntando a
`/opt/pw-browsers/chromium`, documentado en las entradas de `floating_menu` y
`mypy`, borrado antes de este commit), y después la carpeta completa: 462 en
verde de 471, con fallas solo en archivos que este cambio no tocó
(`test_digest_auth.py`, ya documentado arriba como intermitente contra la red de
este sandbox, y `test_chat.py`/`test_browser_permissions.py` con la misma clase
de inestabilidad de WebSocket y de permisos del navegador en esta corrida
puntual) -- ninguna falla nueva, ninguna en `test_cookie_consent.py`. `mypy
--ignore-missing-imports .` y `pyflakes .` sobre toda la carpeta, limpios.

Quedan sin esta fixture, confirmado con el mismo repaso: `test_typos.py`,
`test_tables.py` y `test_challenging_dom.py`, entre otros -- la migración sigue
frenándose a propósito, un archivo por entrada.

**`DesafiosPlaywright/conftest.py`: la fixture de `test_challenging_dom.py`,
siguiente en la cola documentada arriba -- y un hallazgo real sobre por qué
`test_typos.py` no entra en esta migración.** Con el pool de las cuatro fuentes
agotado otra vez (confirmado contra `the-internet.herokuapp.com`: el índice
`/frames` sigue devolviendo 200 pero solo linkea a su propio CSS y a sitios
externos, nada nuevo; `uitestingplayground.com` sigue sin responder, la misma
conexión caída que ya documentan varias entradas anteriores; y SauceDemo y
ReqRes/Restful Booker sin cambios), tocaba revisar los tres archivos que había
dejado anotados la entrada de `cookie_consent_page`.

`test_typos.py` resultó no encajar: de sus 6 tests, 3 navegan una sola vez
(`page.goto` + instanciar, el patrón simple), pero los otros 3
(`test_el_typo_aparece_al_azar_en_recargas`, `test_la_variante_sin_typo_tambien_
aparece_al_azar`, `test_no_aparecen_variantes_desconocidas_en_varias_recargas`)
navegan en un loop dentro del mismo test para forzar las dos variantes al
azar -- el mismo patrón ya excluido a propósito en `test_disappearing_elements.py`
y `test_notification_message.py`. Migrar solo la mitad del archivo a una fixture
que navega una vez dejaría la otra mitad igual de duplicada y dividiría el
archivo en dos estilos distintos sin necesidad real, así que se lo deja afuera
por completo, igual que a sus dos parientes.

`test_challenging_dom.py` sí encaja limpio: sus 7 tests (12 casos con el
`parametrize` de columnas) repetían, sin ninguna excepción, el mismo
`page.goto(f"{BASE_URL}/challenging_dom")` + `ChallengingDomPage(page)`. Se sumó
la fixture `challenging_dom_page` a `conftest.py`, en su lugar alfabético entre
`canvas_page` y `checkboxes_page`, y se migraron los 7 tests. Los dos que además
necesitan el objeto `page` real -- `page.reload()` en
`test_los_ids_de_los_botones_cambian_al_recargar` y `expect(page).to_have_url(...)`
en `test_click_en_un_boton_no_navega_a_otra_pagina` -- lo siguen pidiendo como
segundo parámetro, el mismo patrón que ya usan `test_windows.py` y
`test_responsive.py` desde la migración original. Se sacó el import de `Page`
que quedó sin uso donde ningún test del archivo lo necesitaba ya, confirmado
con `pyflakes` en vez de a ojo.

Los 12 casos de `test_challenging_dom.py` se corrieron tres veces seguidas en
verde (contra el mismo `conftest.py` local con `browser_type_launch_args`
apuntando a `/opt/pw-browsers/chromium`, documentado en las entradas de
`floating_menu` y `mypy`, borrado antes de este commit), y después la carpeta
completa: 468 en verde de 471, con las mismas 3 fallas de siempre y ya
documentadas en este mismo README (`digest_auth` x2 contra el sustituto de
Chromium de este sandbox, y el permiso de `clipboard-read` que Chromium
cambió) -- ninguna nueva, ninguna en `test_challenging_dom.py`. `mypy
--ignore-missing-imports .` y `pyflakes .` sobre toda la carpeta, limpios.

Quedan sin esta fixture, confirmado con el mismo repaso: `test_tables.py`
(cada test navega con `wait_until="networkidle"` en vez del default, y la
mayoría también espera a que `tablesorter` esté listo antes de operar --
candidato real para una fixture propia, pero con un matiz que amerita su
propia entrada) y `test_typos.py`, ahora excluido a propósito junto con
`test_disappearing_elements.py` y `test_notification_message.py`.

**`DesafiosPlaywright/conftest.py`: la fixture de `test_tables.py`, el candidato
que había quedado anotado en la entrada anterior con un matiz propio.** Sus 5
tests repetían el mismo `page.goto(f"{BASE_URL}/tables", wait_until="networkidle")`
+ `TablesPage(page)`, pero a diferencia de los archivos ya migrados no todos
necesitan lo mismo después de navegar: la Tabla 1 no tiene `tablesorter`
enganchado, así que el primer test puede leer sus celdas apenas carga, mientras
que los otros cuatro ordenan una columna de la Tabla 2 y necesitan confirmar
antes, con `esperar_que_tablesorter_este_listo()`, que el plugin ya terminó de
engancharse -- ni el evento `load` ni `networkidle` lo garantizan por sí solos.
Se sumó la fixture `tables_page` a `conftest.py`, en su lugar alfabético entre
`svg_page` y `tinymce_page`, con el `wait_until="networkidle"` del `goto()`
documentado ahí mismo; el matiz en sí -- qué tests necesitan además el chequeo
de `tablesorter` -- se dejó explícito en cada test en vez de escondido dentro de
la fixture, para no forzar esa espera sobre el único test que no la necesita.

Los 5 tests se corrieron tres veces seguidas en verde (contra el mismo
`conftest.py` local con `browser_type_launch_args` apuntando a
`/opt/pw-browsers/chromium`, documentado en las entradas de `floating_menu` y
`mypy`, borrado antes de este commit), y después la carpeta completa (471
tests): 468 en verde, con las mismas 3 fallas de siempre y ya documentadas en
este mismo README (`digest_auth` x2 contra el sustituto de Chromium de este
sandbox, y el permiso de `clipboard-read` que Chromium cambió) -- ninguna
nueva, ninguna en `test_tables.py`. `mypy --ignore-missing-imports .` y
`pyflakes .` sobre toda la carpeta, limpios. Queda `test_typos.py` como único
resto documentado de esta migración, ya excluido a propósito.

**`DesafiosPlaywright/conftest.py`: la fixture de `test_frames.py`, el archivo
que agregó la entrada anterior sobre la página de navegación `/frames`.** Con
el pool de las cuatro fuentes agotado otra vez (confirmado de nuevo contra
the-internet.herokuapp.com, uitestingplayground.com, SauceDemo y ReqRes/Restful
Booker antes de tocar nada), este archivo había quedado nuevo sin pasar por la
migración que viene centralizando el patrón "goto + instanciar" en el resto de
la carpeta. Sus 3 tests repetían, sin ninguna excepción, el mismo
`page.goto(f"{BASE_URL}/frames")` + `FramesPage(page)` -- el mismo patrón simple
que ya tienen `dialog_page`, `cookie_consent_page`, `challenging_dom_page` y
`tables_page` en las últimas entradas de esta serie.

Se sumó la fixture `frames_page` a `conftest.py`, en su lugar alfabético entre
`form_page` y `hovers_page`, y se migraron los 3 tests. Los dos que además
necesitan el objeto `page` real -- `page.expect_navigation()` y
`expect(page).to_have_url(...)` -- lo siguen pidiendo como segundo parámetro,
el mismo patrón que ya usan `test_windows.py` y `test_responsive.py` desde la
migración original. Los 3 tests se corrieron tres veces seguidas en verde
(contra el mismo `conftest.py` local con `browser_type_launch_args` apuntando
a `/opt/pw-browsers/chromium`, documentado en las entradas de `floating_menu` y
`mypy`, borrado antes de este commit), y después la carpeta completa (474
tests): 471 en verde, con las mismas 3 fallas de siempre y ya documentadas en
este mismo README (`digest_auth` x2 contra el sustituto de Chromium de este
sandbox, y el permiso de `clipboard-read` que Chromium cambió) -- ninguna
nueva, ninguna en `test_frames.py`. `mypy --ignore-missing-imports .` y
`pyflakes .` sobre toda la carpeta, limpios.

**`DesafiosPlaywright/conftest.py`: la fixture de `test_ab_testing.py`, un
archivo que había quedado fuera de la cola documentada porque nunca se lo
revisó, no porque no encajara.** Con el pool de las cuatro fuentes agotado
otra vez (confirmado contra the-internet.herokuapp.com, uitestingplayground.com,
SauceDemo y ReqRes/Restful Booker antes de tocar nada) y la migración de
`test_typos.py`, `test_disappearing_elements.py` y `test_notification_message.py`
ya cerrada a propósito como "no encaja", esta entrada repasó archivo por
archivo los que seguían instanciando un Page Object a mano en vez de pedir una
fixture, en vez de asumir que la cola corta documentada arriba era la lista
completa. `test_ab_testing.py` no estaba en esa cola, pero 3 de sus 4 tests
repetían, sin ninguna excepción, el mismo `page.goto(f"{BASE_URL}/abtest")` +
`ABTestingPage(page)` -- el mismo patrón simple ya migrado en `frames_page` y
el resto de esta serie. El cuarto test
(`test_el_experimento_deja_cookies_propias_de_optimizely`) no instancia el
Page Object en absoluto (solo lee cookies del contexto), así que se dejó
como estaba; y el de split real (`test_el_split_muestra_las_dos_variantes_...`)
abre sus propios contextos nuevos en un loop, el mismo motivo por el que
`geolocation`, `chat`, `websocket` y `responsive` quedaron afuera desde la
migración original -- tampoco se tocó.

Se sumó la fixture `ab_testing_page` a `conftest.py`, en su lugar alfabético
antes de `add_remove_page` (el primero de todo el archivo), y se migraron los
3 tests que encajaban. Los 4 tests de `test_ab_testing.py` se corrieron tres
veces seguidas en verde (contra el mismo `conftest.py` local con
`browser_type_launch_args` apuntando a `/opt/pw-browsers/chromium`, documentado
en las entradas de `floating_menu` y `mypy`, borrado antes de este commit), y
después la carpeta completa (474 tests): 471 en verde, con las mismas 3
fallas de siempre y ya documentadas en este mismo README (`digest_auth` x2
contra el sustituto de Chromium de este sandbox, y el permiso de
`clipboard-read` que Chromium cambió) -- ninguna nueva, ninguna en
`test_ab_testing.py`. `mypy --ignore-missing-imports .` y `pyflakes .` sobre
toda la carpeta, limpios. El repaso completo encontró otros candidatos que
tampoco estaban en la cola original (`test_basic_auth.py`, `test_digest_auth.py`,
`test_browser_permissions.py`, `test_entry_ad.py`, `test_redirector.py`,
`test_network_console.py`, `test_two_factor_login.py`, entre otros) con el
mismo patrón de un solo `goto` fijo repetido; quedan para revisar uno por uno
en las próximas entradas de este tipo.

**`DesafiosPlaywright/conftest.py`: la fixture de `test_two_factor_login.py`,
el primero de la lista de candidatos sin revisar que dejó la entrada
anterior.** Con el pool de las cuatro fuentes agotado otra vez (confirmado
contra the-internet.herokuapp.com, uitestingplayground.com, SauceDemo y
ReqRes/Restful Booker antes de tocar nada), tocaba revisar uno por uno los
candidatos que había dejado anotados la entrada de `test_ab_testing.py`:
`test_basic_auth.py`, `test_digest_auth.py`, `test_browser_permissions.py`,
`test_entry_ad.py`, `test_redirector.py`, `test_network_console.py` y
`test_two_factor_login.py`.

`test_network_console.py` resultó ya resuelto: sus tests ya piden
`network_console_page` como fixture (4 de 5; el quinto, el de la violación de
CSP, necesita instanciar el Page Object a mano con el `page` nativo antes de
armar el listener de `console` que el resto no usa), así que no había nada
que migrar ahí. `test_basic_auth.py` y `test_redirector.py` no encajan: en
los dos, la mayoría de los tests pega directo con `requests` (para no colgar
el navegador esperando un diálogo nativo que nunca va a responder, en el
primer caso, o porque la aserción es sobre un header HTTP y no sobre nada
visible en pantalla, en el segundo) y solo uno de cada archivo instancia el
Page Object -- migrar ese test suelto a una fixture que el resto del archivo
no usaría hubiera dividido cada archivo en dos estilos sin necesidad real,
el mismo criterio que ya excluyó a `test_typos.py` en una entrada anterior.
`test_digest_auth.py` y `test_browser_permissions.py` quedan sin tocar por
otro motivo: son justo los dos archivos con fallas conocidas y ya
documentadas en este mismo README (`digest_auth` depende de la revisión
exacta de Chromium que trae este sandbox, y `browser_permissions` del
cambio de Chromium en el permiso `clipboard-read`), así que mezclar ese
refactor con esos dos no hubiera dejado una corrida limpia para confirmar
que el cambio en sí no rompió nada.

`test_two_factor_login.py` sí encajó limpio: 5 de sus 7 tests repetían, sin
ninguna excepción, el mismo `page.goto(f"{BASE_URL}/two_factor")` +
`TwoFactorLoginPage(page)` antes de operar. Los otros 2
(`test_acceso_directo_a_secure_sin_sesion_redirige_a_two_factor` y
su gemelo de `/code`) navegan directo a una URL distinta y nunca instancian
el Page Object, así que se dejaron como estaban -- el mismo criterio que ya
usaron `test_ab_testing.py` y `test_challenging_dom.py` con sus propios
tests fuera de patrón. Se sumó la fixture `two_factor_page` a `conftest.py`,
en su lugar alfabético entre `toasts_page` y `virtual_list_page`, y se
migraron los 5 tests que encajaban; los 5 siguen pidiendo `page` como
segundo parámetro porque todos hacen `expect(page).to_have_url(...)` sobre
el objeto real, el mismo patrón que ya usan `windows_page` y `frames_page`.

Los 7 tests de `test_two_factor_login.py` se corrieron tres veces seguidas
en verde (contra el mismo `conftest.py` local con `browser_type_launch_args`
apuntando a `/opt/pw-browsers/chromium`, documentado en las entradas de
`floating_menu` y `mypy`, borrado antes de este commit), y después la
carpeta completa (474 tests): 470 en verde, con 4 fallas -- las mismas 3 de
siempre y ya documentadas en este README (`digest_auth` x2 contra el
sustituto de Chromium de este sandbox, y el permiso de `clipboard-read` que
Chromium cambió) más una nueva y aislada, `test_entry_ad.py::test_reiniciar_
nunca_reactiva_el_anuncio`, que corrida sola (y el archivo completo) pasó
limpio tres veces seguidas -- el mismo patrón que ya documentó la entrada de
`digest_auth` sobre `entry_ad`: flakiness real del sitio bajo la carga de
correr las 474 pruebas seguidas, no una regresión de este cambio. Ninguna
falla nueva en `test_two_factor_login.py`. `mypy --ignore-missing-imports .`
y `pyflakes .` sobre toda la carpeta, limpios.

Quedan sin esta fixture, confirmado con el mismo repaso: `test_basic_auth.py`
y `test_redirector.py` (ya excluidos a propósito, no encajan) y
`test_digest_auth.py`/`test_browser_permissions.py` (pendientes de tocar
junto con la investigación de sus fallas conocidas, no por este patrón).

**`RestfulBookerTest/test_filtros.py`: la última duplicación real de limpieza
de reservas que quedaba fuera del fixture `reservas_creadas`.** Pool de las
cuatro fuentes agotado otra vez (mismo repaso contra the-internet.herokuapp.com,
uitestingplayground.com, SauceDemo y ReqRes/Restful Booker), así que esta
entrada mira otra suite en vez de seguir con los candidatos de
`DesafiosPlaywright` que dejó anotados la entrada de `test_two_factor_login.py`.
`test_filtros.py` era, de las tres suites de API, la única que todavía
borraba sus reservas a mano: tenía su propia función `eliminar_reserva(booking_id, token)`
y repetía el mismo bloque `try/finally` en 4 de sus 5 tests, un patrón
anterior al fixture `reservas_creadas` que ya centraliza exactamente esta
limpieza en `test_bookings.py` y `test_contrato_schema.py` del mismo
`conftest.py`. No es la misma decisión que ya tomó la entrada de
`test_bookings.py` sobre `crear_reserva()` -- esa función arma el cuerpo del
`POST` y cada archivo la necesita con una forma distinta a propósito, así que
sigue local a cada uno -- acá se trata del `DELETE` de teardown, que es
idéntico en los tres archivos y ya tenía un único lugar centralizado sin usar.
Se sacó `eliminar_reserva` por completo, se cambió el parámetro `token: str`
de los 4 tests por `reservas_creadas: list[int]` (que ya depende de `token`
puertas adentro) y cada uno ahora hace `reservas_creadas.append(booking_id)`
después de crear, sin ningún `try/finally` propio -- el mismo patrón exacto
que ya usan `test_crear_reserva` y `test_reserva_creada_cumple_el_contrato`.
El único test que no cambió es `test_filtrar_sin_coincidencias_devuelve_200_con_lista_vacia`,
que nunca creó ninguna reserva. Los 5 tests de `test_filtros.py` se corrieron
tres veces seguidas en verde, y después la carpeta completa de
`RestfulBookerTest` (32 tests): también en verde, sin ninguna falla.
`mypy --ignore-missing-imports .` y `pyflakes .` sobre toda la carpeta,
limpios.

**`UiTestingPlaygroundTest/test_dynamic_table.py`: el único test del archivo
que todavía instanciaba `DynamicTablePage` a mano, cuando la fixture
`dynamic_table_page` ya existía en `conftest.py` y los otros dos tests del
mismo archivo ya la usaban.** Pool de las cuatro fuentes agotado otra vez
(mismo repaso contra the-internet.herokuapp.com, uitestingplayground.com,
SauceDemo y ReqRes/Restful Booker), y con la cola de `DesafiosPlaywright`
reducida a los dos archivos ya excluidos a propósito (`test_basic_auth.py`,
`test_redirector.py`) y los dos pendientes de su propia investigación de
fallas (`test_digest_auth.py`, `test_browser_permissions.py`), esta entrada
repasó el resto de las suites de UI en vez de forzar esos dos. El repaso de
`UiTestingPlaygroundTest` encontró tres archivos con instanciación manual
(`test_client_delay.py`, `test_dynamic_table.py`, `test_shadow_dom.py`), pero
solo `test_dynamic_table.py` encajaba: sus otros dos tests
(`test_el_orden_de_las_columnas_cambia_entre_recargas` y
`test_la_fila_de_chrome_cambia_de_posicion_entre_recargas`) ya reciben
`dynamic_table_page` como fixture, mientras que `test_cpu_de_chrome_coincide_con_el_label`
seguía con el mismo `DynamicTablePage(page)` + `page.goto(...)` suelto, una
inconsistencia dentro del propio archivo en vez de una exclusión real. Los
otros dos candidatos no encajan: `test_client_delay.py` necesita registrar
el listener `page.on("request", ...)` antes de navegar, y la última prueba
de `test_shadow_dom.py` necesita lo mismo con `page.on("pageerror", ...)` --
el mismo motivo, ya documentado varias entradas atrás, por el que
`test_network_console.py` dejó uno de sus cinco tests afuera.

Se cambió `test_cpu_de_chrome_coincide_con_el_label` para que reciba
`dynamic_table_page` como parámetro en vez de instanciar el Page Object a
mano; el `page.goto(f"{BASE_URL}/dynamictable")` dentro del loop de 5
recargas se dejó igual, porque ahí es donde la página necesita recargarse
de verdad (el de la fixture solo cubre la primera carga). Los 3 tests del
archivo se corrieron tres veces seguidas en verde (contra el mismo
`conftest.py` local con `browser_type_launch_args` apuntando a
`/opt/pw-browsers/chromium`, documentado en las entradas de `floating_menu`
y `mypy`, borrado antes de este commit), y después la carpeta completa de
`UiTestingPlaygroundTest` (155 tests): también en verde, sin ninguna falla.
`mypy --ignore-missing-imports .` y `pyflakes .` sobre toda la carpeta,
limpios.

**`TestX/test_logout.py`: el primer test del archivo repetía a mano lo que la
fixture `inventory_as` ya resuelve.** Pool de las cuatro fuentes agotado otra vez
(mismo repaso contra the-internet.herokuapp.com, uitestingplayground.com, SauceDemo
y ReqRes/Restful Booker), y con los candidatos ya anotados de `DesafiosPlaywright` y
`UiTestingPlaygroundTest` reducidos a los excluidos a propósito o pendientes de su
propia investigación, esta entrada repasó `TestX` en busca del mismo patrón de
instanciación manual. `test_logout_vuelve_a_la_pantalla_de_login` usaba `login_as`
y después repetía `page.wait_for_url("**/inventory.html")` seguido de
`InventoryPage(page)` a mano -- exactamente lo que ya hace la fixture
`inventory_as` de `conftest.py`, que los otros dos tests de `test_logout.py` y los
de `test_checkout_completo.py` ya usan. El único motivo por el que el test no la
usaba directamente era necesitar el objeto `LoginPage` de antes del login para
verificar sus campos después del logout -- pero esos locators (`login_button`,
`username_input`) son del DOM, no del momento en que se instanció el Page Object,
así que alcanza con crear un `LoginPage(page)` nuevo recién después de cerrar
sesión, cuando la pantalla de login ya volvió a estar visible. Se cambió el
parámetro de `login_as` a `inventory_as` y se movió la instanciación de
`LoginPage` después de `inventory.cerrar_sesion()`. Los 3 tests de
`test_logout.py` se corrieron tres veces seguidas en verde (contra un
`browser_type_launch_args` local apuntando a `/opt/pw-browsers/chromium`, el mismo
mecanismo documentado en entradas anteriores, borrado antes de este commit), y
después la carpeta completa de `TestX` (45 tests): 45 en verde en la primera y la
tercera corrida, con una sola falla aislada en la segunda
(`test_visual_user.py::test_visual_user_la_imagen_de_detalle_de_la_mochila_queda_distorsionada`,
ya documentada en este README como sensible al renderizado del sustituto de
Chromium de este sandbox, no un archivo que haya tocado este commit).
`mypy --ignore-missing-imports .` y `pyflakes .` sobre toda la carpeta, limpios.

**`ApiTest/test_albums.py`: el recurso `/albums` de JSONPlaceholder, el último
de los seis que quedaba sin ningún test.** Pool de las cuatro fuentes
agotado otra vez (mismo repaso contra the-internet.herokuapp.com,
uitestingplayground.com, SauceDemo y ReqRes/Restful Booker) y con los
candidatos de fixtures ya anotados en `DesafiosPlaywright`, `UiTestingPlaygroundTest`
y `TestX` reducidos a los excluidos a propósito o pendientes de su propia
investigación, esta entrada volvió a `ApiTest`: la entrada de `test_comments.py`
ya había dejado anotado que `/albums` y `/photos` nunca se habían tocado, y de
los dos, `/albums` es el que tiene identidad propia (`/photos` es casi
siempre su contraparte anidada, `GET /albums/<id>/photos`, así que probarlo
de ese lado cubre ambos a la vez con datos reales en vez de inventados).

Se agregó `ApiTest/test_albums.py` con 12 tests: un álbum individual
(verificado contra la API real antes de escribirlo, los tres campos exactos
de `/albums/1`), un id inexistente con el mismo 404 de cuerpo vacío que ya
documentan `/todos` y `/comments`, el filtro por `userId` (10 álbumes por
usuario, confirmado contra la API en vivo) y por un usuario inexistente
(200 con lista vacía), `userId` combinado con `id` para acotar a la
intersección, la ruta anidada `GET /albums/1/photos` (50 fotos) comparada
en vivo contra `GET /photos?albumId=1` -- mismo patrón que ya usa
`test_comments.py` para `/posts/<id>/comments` vs. `/comments?postId=<id>` --,
un álbum inexistente por esa misma ruta anidada (200 con lista vacía, a
diferencia del 404 de pedir el álbum directo), y el mismo patrón de
`POST`/`PATCH`/`DELETE` sin persistencia que ya tienen `/posts`, `/todos` y
`/comments` (`POST` siempre responde `id: 101`, el álbum 101 que sigue al
100 que JSONPlaceholder ya tiene creados). Los 12 tests se corrieron tres
veces seguidas en verde, solos, y después la suite completa de `ApiTest`
(58 tests): también en verde, sin ninguna falla. `mypy --ignore-missing-imports .`
sobre toda la carpeta, limpio.

**`ApiTest/test_users.py`: el único de los seis recursos de JSONPlaceholder
que seguía sin su propio archivo.** Pool de las cuatro fuentes agotado otra
vez (mismo repaso contra the-internet.herokuapp.com -- las 76 páginas de su
propio listado, sin excepción --, uitestingplayground.com, SauceDemo y
ReqRes/Restful Booker), así que esta entrada volvió a JSONPlaceholder:
`test_api.py` ya tocaba `/users` desde el principio, pero solo con `name` y
`email` de tres usuarios conocidos, nunca con un archivo propio que lo
tratara con la misma profundidad que ya tienen `/todos`, `/comments` y
`/albums`.

Se agregó `ApiTest/test_users.py` con 15 tests (confirmados contra la API
real con `curl` antes de escribir ninguna aserción): los objetos anidados
`address` (con `geo` adentro) y `company` completos de `/users/1`, que
`test_api.py` nunca llegaba a mirar; el filtro por `username` y por `email`
(exacto e inexistente, 200 con lista vacía); `username` combinado con el
`id` correcto (mantiene el resultado) y con uno incorrecto (intersección
vacía, no un filtro que la API ignora); las tres rutas anidadas que
JSONPlaceholder expone bajo un usuario -- `/users/<id>/posts` (10),
`/users/<id>/albums` (10) y `/users/<id>/todos` (20), cada una comparada en
vivo contra el filtro por `userId` del recurso correspondiente, algo que
ningún otro recurso de este repo tiene (son tres rutas hijas distintas, no
una sola como `/albums/<id>/photos`); esas mismas tres rutas para un
usuario inexistente (200 con lista vacía en las tres, parametrizado); y el
mismo patrón de `POST`/`PATCH`/`DELETE` sin persistencia que ya tienen
`/posts`, `/todos`, `/comments` y `/albums`, con un detalle que ningún otro
recurso tiene: `/users` es el único con solo 10 semillas en vez de 100, así
que el `id` fake que inventa su `POST` es 11, no el 101 de todos los demás.
Los 15 tests se corrieron tres veces seguidas en verde, solos, y después la
suite completa de `ApiTest` (73 tests): también en verde, sin ninguna
falla. `mypy --ignore-missing-imports .` y `pyflakes .` sobre toda la
carpeta, limpios.

**`DesafiosPlaywright/conftest.py`: la fixture de `test_responsive.py`, uno de
los seis archivos que la migración original había dejado afuera a propósito
(`geolocation`, `locale`, `chat`, `websocket`, `responsive`,
`secure_file_download`), anotado desde esa misma entrada como candidato para
"una futura entrada de este mismo tipo si alguna vez conviene revisarlos de
nuevo".** Pool de las cuatro fuentes agotado otra vez (confirmado de nuevo,
página por página, contra las 76 de the-internet.herokuapp.com, las de
uitestingplayground.com, SauceDemo y ReqRes/Restful Booker) y con JSONPlaceholder
también agotado desde la entrada de `/users` (los seis recursos tienen ya su
propio archivo), tocaba revisar ese grupo de seis en vez de asumir que todos
compartían el mismo motivo real para quedar afuera.

De los seis, `secure_file_download` ya tenía su fixture centralizada
(`secure_download_page`) desde antes -- solo conserva local el
`browser_context_args` de las credenciales, igual que `basic_auth` y
`digest_auth`, algo que ninguna fixture de página puede resolver. `locale`
sigue documentando en el propio archivo por qué pisar `browser_context_args`
rompería a sus otros tests. `chat` y `websocket` ya tienen cada uno su propia
fixture local (`chat_page`, `websocket_page`), pero no son un simple "goto +
instanciar": las dos esperan a que la conexión en tiempo real quede lista
antes de devolver la página, así que centralizarlas sin ese paso dejaría a
cada test esperando a mano otra vez. `geolocation` tampoco encaja todavía:
sus dos tests están parametrizados por coordenada a través de
`browser_context_args`, y una fixture de página centralizada no cambiaría
nada real ahí -- queda anotado para una futura entrada si conviene revisarlo
aparte.

`responsive` sí encajaba limpio: sus 7 tests repetían, sin ninguna excepción,
`page.set_viewport_size(VIEWPORT_DESKTOP)` + `page.goto(f"{BASE_URL}/responsive")`
+ `ResponsivePage(page)` -- el mismo patrón simple que ya tienen `dialog_page`,
`cookie_consent_page`, `challenging_dom_page`, `tables_page`, `frames_page`,
`ab_testing_page` y `two_factor_page`, con el viewport fijo como único paso de
más, documentado en la fixture misma. Se sumó `responsive_page` a
`conftest.py`, en su lugar alfabético entre `readonly_page` y
`secure_download_page`, y se migraron los 7 tests. El viewport de desktop
(1280×800) quedó además como constante local en el propio archivo, porque un
test (`test_el_layout_cambia_de_desktop_a_mobile_y_vuelta_sin_recargar`)
necesita volver a él a mano después de pasar por mobile -- mover ese valor a
la fixture lo hubiera dejado sin forma de referenciarlo desde el test.

Los 7 tests de `test_responsive.py` se corrieron dos veces seguidas en verde
(contra un `conftest.py` local con `browser_type_launch_args` apuntando a
`/opt/pw-browsers/chromium`, el mismo mecanismo documentado en entradas
anteriores, borrado antes de este commit), y después la carpeta completa
(474 tests): 471 en verde, con las mismas 3 fallas de siempre y ya
documentadas en este mismo README (`digest_auth` x2 contra el sustituto de
Chromium de este sandbox, y el permiso de `clipboard-read` que Chromium
cambió) -- ninguna nueva, ninguna en `test_responsive.py`. `mypy
--ignore-missing-imports .` y `pyflakes .` sobre toda la carpeta, limpios.
Quedan `geolocation`, `locale`, `chat` y `websocket` sin esta fixture,
confirmado con el mismo repaso -- los cuatro por un motivo real y ya
explicado arriba, no por falta de revisión.

**`ApiTest/test_photos.py`: `/photos`, el único de los seis recursos de
JSONPlaceholder que seguía sin su propio archivo.** Pool de las cuatro
fuentes agotado otra vez (mismo repaso completo contra las 76 páginas de
the-internet.herokuapp.com, uitestingplayground.com, SauceDemo y
ReqRes/Restful Booker, sin ningún caso nuevo), así que esta entrada volvió
a JSONPlaceholder. La entrada de `test_albums.py` había decidido en su
momento no darle un archivo propio a `/photos` porque `GET
/albums/<id>/photos` ya lo ejercitaba con datos reales -- pero esa ruta
anidada nunca prueba `/photos` directo: ni un id individual, ni el filtro
por `albumId` desde el lado de `/photos` en vez de `/albums`, ni
`POST`/`PATCH`/`DELETE` sobre el recurso en sí. Con `/users`, `/todos`,
`/comments` y `/albums` ya con archivo propio, `/photos` quedaba como el
único de los seis sin el mismo tratamiento.

Se agregó `ApiTest/test_photos.py` con 10 tests (confirmados contra la API
real con `curl` antes de escribir ninguna aserción): una foto individual
con sus cinco campos exactos (`albumId`, `id`, `title`, `url`,
`thumbnailUrl`), un id inexistente con el mismo 404 de cuerpo vacío que ya
documentan los otros cinco recursos, el filtro por `albumId` (50 fotos por
álbum, el mismo número que la ruta anidada de `test_albums.py` ya
confirmaba, pero ahora pedido directo a `/photos`) y por un álbum
inexistente (200 con lista vacía), `albumId` combinado con `id` para
acotar a la intersección, y el mismo patrón de `POST`/`PATCH`/`DELETE` sin
persistencia que ya tienen los otros cinco recursos -- con una diferencia
real que había que confirmar y no asumir: `/photos` ya trae 5000 fotos
seedeadas (50 por álbum × 100 álbumes), así que el id que inventa su
`POST` es 5001, no el 101 que usan `/albums` o `/posts`. Los 10 tests se
corrieron tres veces seguidas en verde, solos, y después la suite completa
de `ApiTest` (83 tests): también en verde, sin ninguna falla.

**`DesafiosPlaywright/conftest.py`: la fixture de `test_forgot_password.py`,
un candidato que ninguna entrada anterior había migrado ni descartado por
nombre.** Pool de las cuatro fuentes agotado otra vez (repaso completo
contra las 76 páginas de the-internet.herokuapp.com, uitestingplayground.com,
SauceDemo y ReqRes/Restful Booker) y con los seis recursos de JSONPlaceholder
también con archivo propio desde `/photos`, tocaba repasar de nuevo el árbol
de `DesafiosPlaywright` en busca de algo que ninguna entrada anterior hubiera
cubierto. Las migraciones de fixtures ya hechas (la original, la de 14
archivos más y la de `test_responsive.py`) nombran explícitamente, archivo
por archivo, todo lo que dejaron afuera a propósito (`accessibility_issues`,
`status_codes`, `subdirectories`, `dynamic_content`, `dynamic_loading`,
`disappearing_elements`, `notification_message`, `redirector`,
`geolocation`, `locale`, `chat`, `websocket`, `secure_file_download`) -- y
`test_forgot_password.py` no está en ninguna de esas listas ni en la de
archivos ya migrados: quedó afuera por omisión, no por un motivo real como
los de arriba.

Tres de sus cuatro tests repetían, sin ninguna excepción,
`forgot_password_page = ForgotPasswordPage(page)` + `page.goto(f"{BASE_URL}/forgot_password")`
-- el mismo patrón simple que ya tienen `tables_page`, `frames_page` y
`responsive_page`. El cuarto test no usaba el Page Object, solo
`page.locator("#email")` después del mismo `goto()`: se migró igual a la
fixture y se cambió esa única aserción para leer `forgot_password_page.email`
en vez de reconstruir el locator a mano contra `page`, ya que la fixture
expone el mismo atributo. Se sumó `forgot_password_page` a `conftest.py`, en
su lugar alfabético entre `floating_menu_page` y `form_authentication_page`.

Los 4 tests de `test_forgot_password.py` se corrieron tres veces seguidas en
verde (contra un `conftest.py` local con `browser_type_launch_args`
apuntando a `/opt/pw-browsers/chromium`, el mismo mecanismo ya documentado en
entradas anteriores, borrado antes de este commit), y después la carpeta
completa (474 tests): 471 en verde, con las mismas 3 fallas de siempre y ya
documentadas en este mismo README (`digest_auth` x2 contra el sustituto de
Chromium de este sandbox, y el permiso de `clipboard-read` que Chromium
cambió) -- ninguna nueva, ninguna en `test_forgot_password.py`. `mypy
--ignore-missing-imports .` y `pyflakes .` sobre toda la carpeta, limpios.

**`DesafiosPlaywright/conftest.py`: la fixture de `test_entry_ad.py`, otro
candidato que ninguna entrada anterior había migrado ni descartado por
nombre.** Pool de las cuatro fuentes agotado otra vez (repaso completo
contra las 76 páginas de the-internet.herokuapp.com, uitestingplayground.com,
SauceDemo y ReqRes/Restful Booker) y con los seis recursos de JSONPlaceholder
también agotados, se repasó de nuevo el árbol de `DesafiosPlaywright` en
busca de un archivo que no apareciera en ninguna de las listas de exclusión
ya documentadas (`accessibility_issues`, `status_codes`, `subdirectories`,
`dynamic_content`, `dynamic_loading`, `disappearing_elements`,
`notification_message`, `redirector`, `geolocation`, `locale`, `chat`,
`websocket`, `secure_file_download`) ni en la de archivos ya migrados.
`test_entry_ad.py` no estaba en ninguna de las dos: quedó afuera por omisión,
el mismo motivo real que ya tuvo `test_forgot_password.py` en la entrada
anterior, no por navegar distinto en cada test.

De sus cinco tests, cuatro repetían `entry_ad_page = EntryAdPage(page)` +
`page.goto(f"{BASE_URL}/entry_ad")` como primer paso; el quinto
(`test_reiniciar_pega_a_un_endpoint_que_no_existe`) nunca navega, pega
directo con `page.request.post()`, así que se dejó tal cual. Se sumó la
fixture `entry_ad_page` a `conftest.py`, en su lugar alfabético entre
`dynamic_controls_page` y `exit_intent_page`, y se migraron los cuatro
tests restantes. Dos de ellos necesitan además navegar una segunda vez
dentro del mismo test (para confirmar que el anuncio cerrado no reaparece ni
se reactiva) -- ese segundo `page.goto()` se dejó igual, a través de
`entry_ad_page.page` en vez de un segundo parámetro de fixture, el mismo
patrón que ya usa `test_dialog.py` con `page.keyboard.press()`.

Los 5 tests de `test_entry_ad.py` se corrieron tres veces seguidas en verde
(contra un `conftest.py` local con `browser_type_launch_args` apuntando a
`/opt/pw-browsers/chromium`, el mismo mecanismo ya documentado en entradas
anteriores, borrado antes de este commit), y después la carpeta completa
(474 tests): 470 en verde, con 4 fallas -- las mismas 3 de siempre y ya
documentadas en este README (`digest_auth` x2 y el permiso de
`clipboard-read`) más una nueva, `test_advanced_iframes.py::test_los_tres_iframes_comparten_un_unico_message_log_y_el_ultimo_mensaje_pisa_al_anterior`.
Investigada aparte: corriendo solo ese archivo tres veces seguidas falló un
test distinto cada vez (`test_un_click_dentro_del_iframe_sandboxeado_llega_al_padre_por_postmessage`,
el mismo de arriba, y ninguno la tercera vez) -- flakiness real de los tres
iframes compitiendo por el mismo `#message-log` compartido bajo carga, no
una regresión de este cambio ni de ningún archivo que haya tocado. Ninguna
falla nueva en `test_entry_ad.py`. `mypy --ignore-missing-imports .` y
`pyflakes .` sobre toda la carpeta, limpios.

**`mypy --disallow-untyped-defs` en la integración continua** (pool de las cuatro
fuentes confirmado de nuevo contra los sitios reales: the-internet.herokuapp.com
tiene hoy 73 ejemplos en su propia portada y los 73 están cubiertos uno por uno en
`DesafiosPlaywright`; uitestingplayground.com tiene 29 y los 29 están en
`UiTestingPlaygroundTest`; SauceDemo y ReqRes/Restful Booker, igual). Las dos
entradas anteriores de `mypy` revisaron el repo dos veces en busca de errores con
`mypy --ignore-missing-imports .`, pero esa bandera por sí sola no exige que una
función tenga *algún* type hint: una función sin ningún tipo declarado, ni en
parámetros ni en el retorno, mypy simplemente la deja de revisar en vez de
marcarla como error. El repo venía con tipado completo igual, por convención
seguida a mano en los ~850 tests, pero nada en la integración continua lo exigía
-- un test nuevo sin anotar podía pasar lint en silencio.

Corriendo `--disallow-untyped-defs` sobre las nueve carpetas con código propio
(`DesafiosPlaywright`, `UiTestingPlaygroundTest`, `TestX`, `ApiTest`,
`RestfulBookerTest`, `ReqResTest`, `practica/EjerciciosPython`,
`practica/RepasoPlaywright` y `shared`) apareció un único caso, en
`DesafiosPlaywright/test_jqueryui_menu.py`: el parámetro `tmp_path` de
`test_click_en_pdf_dispara_una_descarga_real_del_navegador` sin anotar (es un
fixture nativo de pytest, así que nunca había hecho falta tipearlo a mano en
ningún otro archivo de la suite). Se anotó como `Path` y se agregó el import.

Con ese único caso corregido, la bandera se agregó al paso de `mypy` del job
`lint` en `.github/workflows/tests.yml`, para las nueve carpetas -- de ahora en
más, una función sin tipar en cualquiera de ellas rompe la integración continua
en vez de pasar desapercibida. `test_jqueryui_menu.py` (7 tests) corrió dos veces
seguidas en verde, y `mypy --ignore-missing-imports --disallow-untyped-defs .`
corre limpio en las nueve carpetas.

**Tres `print()` de debug sueltos y un `Any` que tapaba el tipo real de una
fixture.** Pool de las cuatro fuentes confirmado agotado una vez más (73
páginas de the-internet.herokuapp.com, 29 de uitestingplayground.com,
SauceDemo y ReqRes/Restful Booker, todas ya cubiertas), así que el repaso del
día fue sobre el código existente de las dos suites de API con autenticación
por token. `ReqResTest/test_users.py` tenía dos `print(f"Token recibido:
...")` en `test_obtener_token` y `test_usar_token` -- no son asserts, no
aportan nada a la corrida ni al reporte de CI, solo quedaron de cuando se
escribieron esos tests a mano. `RestfulBookerTest/test_bookings.py` tenía el
mismo `print()` suelto en su propio `test_usar_token`. Los tres se borraron.

De paso, `test_usar_token(obtener_token: Any)` en `ReqResTest/test_users.py`
tipaba el parámetro como `Any` pese a que la fixture `obtener_token` de
`conftest.py` declara su retorno como `str` -- el `--disallow-untyped-defs`
que exige la integración continua no lo detecta, porque `Any` sigue siendo
una anotación válida: exige que *haya* un tipo, no que sea el correcto. Se
cambió a `obtener_token: str`, el mismo tipo que ya usa el `token: str`
equivalente en `RestfulBookerTest/test_bookings.py`, y se borró el `from
typing import Any` que quedó sin otro uso en el archivo. Ningún assert
cambió. Se corrieron `test_users.py` (15 tests) y la suite completa de ReqRes
(36 tests) dos veces seguidas, más `test_bookings.py` (11 tests) de Restful
Booker dos veces seguidas: mismos resultados en los tres casos. `mypy
--ignore-missing-imports --disallow-untyped-defs .` y `pyflakes .` sobre
ambas carpetas, limpios.

**`DesafiosPlaywright/conftest.py`: la fixture de `test_upload.py`, un archivo de un
solo test que ninguna entrada anterior había migrado ni descartado por nombre.** Pool
de las cuatro fuentes agotado otra vez (repaso completo contra las 76 páginas de
the-internet.herokuapp.com, uitestingplayground.com, SauceDemo y ReqRes/Restful
Booker, sin ningún caso nuevo), así que esta entrada volvió a repasar el árbol de
`DesafiosPlaywright` buscando un archivo que no apareciera en ninguna de las listas
de exclusión ya documentadas (`accessibility_issues`, `status_codes`,
`subdirectories`, `dynamic_content`, `dynamic_loading`, `disappearing_elements`,
`notification_message`, `redirector`, `geolocation`, `locale`, `chat`, `websocket`,
`secure_file_download`, `typos`, `basic_auth`, `digest_auth`,
`browser_permissions`) ni en la de archivos ya migrados. `test_upload.py` no estaba
en ninguna de las dos: su único test repetía, sin ninguna excepción, el mismo
`upload_page = UploadPage(page)` + `page.goto(f"{BASE_URL}/upload")` antes de operar
-- el mismo patrón simple ya migrado en `forgot_password_page` y `entry_ad_page`.

Se sumó la fixture `upload_page` a `conftest.py`, en su lugar alfabético entre
`two_factor_page` y `virtual_list_page`, y se migró el único test del archivo, que
ahora la recibe como parámetro en vez de instanciar el Page Object a mano. Ningún
locator ni ninguna aserción cambió.

El test de `test_upload.py` se corrió tres veces seguidas en verde (contra un
`conftest.py` local con `browser_type_launch_args` apuntando a
`/opt/pw-browsers/chromium`, el mismo mecanismo ya documentado en entradas
anteriores, borrado antes de este commit), y después la carpeta completa (474
tests): 471 en verde, con las mismas 3 fallas de siempre y ya documentadas en este
mismo README (`digest_auth` x2 contra el sustituto de Chromium de este sandbox, y
el permiso de `clipboard-read` que Chromium cambió) -- ninguna nueva, ninguna en
`test_upload.py`. `mypy --ignore-missing-imports --disallow-untyped-defs .` y
`pyflakes .` sobre toda la carpeta, limpios.

**`DesafiosPlaywright/conftest.py`: la fixture de `test_javascript_error.py`, para el
único de sus cuatro tests que no necesita un listener puesto antes de navegar.** Pool
de las cuatro fuentes agotado otra vez (repaso completo contra las 76 páginas de
the-internet.herokuapp.com, uitestingplayground.com, SauceDemo y ReqRes/Restful
Booker, sin ningún caso nuevo), así que esta entrada volvió a repasar `DesafiosPlaywright`
buscando un archivo fuera de la lista de exclusión ya documentada y de los ya
migrados. `test_javascript_error.py` tiene cuatro tests: los primeros tres registran
`page.on("pageerror", ...)` o `page.on("console", ...)` *antes* de `page.goto()` a
propósito -- el error del propio `<body onload>` de la página se dispara dentro del
evento "load" que `goto()` ya espera, así que un listener puesto después de ese punto
lo pierde, el mismo motivo documentado en `test_network_console.py` y en el único test
que `test_dynamic_table.py` había dejado afuera de su propia fixture. Solo el cuarto
test, `test_el_error_del_onload_no_impide_que_el_contenido_se_vea`, no registra ningún
listener: repetía, sin ninguna excepción, el mismo `JavascriptErrorPage(page)` +
`page.goto(f"{BASE_URL}/javascript_error")` que ya migraron `upload_page` y
`entry_ad_page`.

Se sumó la fixture `javascript_error_page` a `conftest.py`, en su lugar alfabético
entre `inputs_page` y `key_presses_page`, y se migró ese único test, que ahora la
recibe como parámetro en vez de instanciar el Page Object y navegar a mano. Los otros
tres tests del archivo quedan exactamente igual, por el mismo motivo que los excluye
de la fixture. Ningún locator ni ninguna aserción cambió.

Los 4 tests de `test_javascript_error.py` se corrieron tres veces seguidas en verde
(contra el mismo `conftest.py` local con `browser_type_launch_args` apuntando a
`/opt/pw-browsers/chromium`, documentado en entradas anteriores, borrado antes de
este commit), y después la carpeta completa (474 tests): 471 en verde, con las
mismas 3 fallas de siempre y ya documentadas en este mismo README (`digest_auth` x2
contra el sustituto de Chromium de este sandbox, y el permiso de `clipboard-read`
que Chromium cambió) -- ninguna nueva, ninguna en `test_javascript_error.py`. `mypy
--ignore-missing-imports --disallow-untyped-defs .` y `pyflakes .` sobre toda la
carpeta, limpios.

**`DesafiosPlaywright/conftest.py`: la fixture de `test_visual_differences.py`, para
el único de sus siete tests que no depende de un query param distinto por caso.**
Pool de las cuatro fuentes agotado otra vez (repaso completo contra las 76 páginas
de the-internet.herokuapp.com, uitestingplayground.com, SauceDemo y ReqRes/Restful
Booker, sin ningún caso nuevo), así que esta entrada volvió a repasar
`DesafiosPlaywright` buscando un archivo fuera de la lista de exclusión ya
documentada (`accessibility_issues`, `status_codes`, `subdirectories`,
`dynamic_content`, `dynamic_loading`, `disappearing_elements`,
`notification_message`, `redirector`, `geolocation`, `locale`, `chat`, `websocket`,
`secure_file_download`, `typos`, `basic_auth`, `digest_auth`, `browser_permissions`)
y de los ya migrados. `test_visual_differences.py` tiene siete tests: seis navegan a
`/visual_diff` con un query param distinto en cada uno (`shift`, `color`, `font`,
`hide_logo`, `typo`, cada uno parametrizado o no según el caso) para activar un
cambio visual puntual de la tarjeta -- el mismo motivo real que ya excluyó a
`dynamic_loading` (rutas `/1` y `/2` distintas) y a `live_updates` (`count` e
`interval` distintos por test), no una omisión. Solo el primero,
`test_la_tarjeta_base_no_tiene_ningun_cambio_activado`, navega a la URL base sin
ningún parámetro, para confirmar que la tarjeta arranca sin ningún cambio activado:
repetía, sin ninguna variación, el mismo `VisualDifferencesPage(page)` +
`page.goto(f"{BASE_URL}/visual_diff")` que ya migraron `upload_page`,
`entry_ad_page` y el único test de `javascript_error_page`.

Se sumó la fixture `visual_differences_page` a `conftest.py`, en su lugar
alfabético entre `virtual_list_page` y `windows_page`, y se migró ese único test,
que ahora la recibe como parámetro en vez de instanciar el Page Object y navegar a
mano. Los otros seis tests del archivo quedan exactamente igual, por el mismo
motivo que los excluye de la fixture. Ningún locator ni ninguna aserción cambió.

El test migrado se corrió tres veces seguidas en verde, solo (contra un
`conftest.py` local con `browser_type_launch_args` apuntando a
`/opt/pw-browsers/chromium`, el mismo mecanismo ya documentado en entradas
anteriores, borrado antes de este commit), y después `test_visual_differences.py`
completo (16 tests, con los seis parametrizados): también en verde. La carpeta
completa (474 tests) dio 470 en verde con 4 fallas -- las mismas 3 de siempre y ya
documentadas en este README (`digest_auth` x2 contra el sustituto de Chromium de
este sandbox, y el permiso de `clipboard-read` que Chromium cambió) más la
flakiness ya documentada de `test_advanced_iframes.py` compitiendo por
`#message-log` bajo carga -- ninguna nueva, ninguna en `test_visual_differences.py`.
`mypy --ignore-missing-imports --disallow-untyped-defs .` y `pyflakes .` sobre toda
la carpeta, limpios.

**`ReqResTest`: fixture `session` (`requests.Session`), mismo patrón que `ApiTest`
y `RestfulBookerTest`.** Pool de las cuatro fuentes agotado otra vez, y repasado
`DesafiosPlaywright` completo sin encontrar ningún archivo fuera de la lista de
exclusión documentada ni de los ya migrados. De las tres suites de API, ReqRes era
la única que seguía llamando a `requests.get/post/put/patch/delete` suelto en cada
request -- el mismo problema que ya se había resuelto en `ApiTest` y, hace dos
entradas, en `RestfulBookerTest` -- abriendo una conexión TCP nueva por request en
vez de reusar una conexión keep-alive contra la misma API.

Se sumó la fixture `session` a `conftest.py`, igual a las otras dos suites, y se
migraron las 23 funciones de test de los seis archivos (`test_api_key.py`,
`test_colors.py`, `test_contrato_schema.py`, `test_delay.py`,
`test_pagination.py`, `test_users.py`) más la fixture `obtener_token` del propio
`conftest.py`, para recibir y usar el fixture en vez de llamar al módulo
`requests` directo. Ningún locator, assertion ni header por defecto cambió: la
fixture `headers` (el `x-api-key`) sigue viajando igual que antes.

Verificando con tres corridas seguidas apareció un hallazgo real, no causado por
esta migración: `test_delay_devuelve_los_mismos_datos_que_sin_delay` comparaba el
cuerpo completo de dos respuestas esperando igualdad exacta, pero el campo
`"support"` (un bloque de promoción) rota al azar entre pedidos -- confirmado
contra el sitio real con `curl` puro, sin ninguna sesión de por medio, pidiendo la
misma URL seis veces seguidas y viendo cambiar la url/texto de ese campo en una de
ellas. No tiene ninguna relación con el parámetro `?delay`, así que comparar el
cuerpo completo incluyéndolo hacía flaky este test en una fracción real de
corridas. Se lo corrigió para descartar `"support"` de los dos lados antes de
comparar el resto, y confirmar aparte que sigue teniendo la forma esperada
(`url` con el prefijo conocido, `text` no vacío).

La corrida inmediatamente después de ese fix dio las 36 funciones en verde.
Corridas siguientes de la suite completa, y de pruebas sueltas repetidas durante
esta misma verificación, empezaron a fallar con 429 y
`"error":"rate_limit_exceeded"` -- la propia API confirma en el cuerpo el límite
real de 250 requests/día de la x-api-key de demo (la misma que ya documenta
`test_api_key.py`), agotado por la suma de corridas repetidas de esta
verificación más los `curl` sueltos para confirmar lo de `"support"`, no por
ningún defecto del código: los headers de la respuesta 429
(`x-ratelimit-remaining: 0`, `resets_at` a la medianoche UTC) lo confirman como
cupo diario, no como error propio. `mypy --ignore-missing-imports
--disallow-untyped-defs .` y `pyflakes .` sobre la carpeta, limpios antes y
después del fix.

**`shared/api_fixtures.py`: la fixture `session` de `ApiTest`, `RestfulBookerTest`
y `ReqResTest`, antes triplicada, ahora en un solo lugar.** Pool de las cuatro
fuentes agotado otra vez (repasados los 76 ejemplos de the-internet.herokuapp.com
uno por uno contra el árbol de `DesafiosPlaywright`, sin ningún nombre afuera;
`uitestingplayground.com` no respondió hoy -- el `curl` del dominio real corta con
un error de certificado TLS en vez de servir ninguna página, el mismo síntoma que
ya quedó anotado en la entrada de `forgot_password` como sitio caído o migrado, no
como bloqueo de este sandbox; SauceDemo y ReqRes/Restful Booker, cubiertos). Las
tres entradas anteriores habían migrado `ApiTest`, `RestfulBookerTest` y
`ReqResTest`, cada una por separado, al mismo fixture `session` de
`requests.Session()` -- las tres copias quedaron con el cuerpo idéntico
(`with requests.Session() as sesion: yield sesion`), el mismo problema que ya
había resuelto `shared/base_page.py` para las tres suites de UI (`DesafiosPlaywright`,
`UiTestingPlaygroundTest`, `TestX`) hace varias entradas.

Se creó `shared/api_fixtures.py` con esa única definición, y los tres `conftest.py`
ahora la reexportan con `importlib.util.spec_from_file_location` apuntando a
`Path(__file__).resolve().parent.parent / "shared" / "api_fixtures.py"` -- el mismo
mecanismo, carácter por carácter, que ya usan `DesafiosPlaywright/base_page.py`,
`UiTestingPlaygroundTest/base_page.py` y `TestX/base_page.py` para reexportar
`BasePage`. Hace falta por el mismo motivo que ahí: cada suite corre con su propia
carpeta en `sys.path` (ver `.github/workflows/tests.yml`), no son un paquete común,
así que un `from shared.api_fixtures import session` directo no resolvería. En
`ReqResTest/conftest.py` el import de `Iterator` quedó sin otro uso tras sacar la
definición local del fixture y se borró; en `ApiTest/conftest.py` y
`RestfulBookerTest/conftest.py` no hizo falta tocar ningún otro import. Ningún
fixture que dependía de `session` (`token`, `reservas_creadas` en
`RestfulBookerTest`; `obtener_token` en `ReqResTest`) cambió de firma ni de
comportamiento: siguen recibiendo el mismo objeto `requests.Session`, ahora
construido en un solo lugar.

Las tres suites (`ApiTest` 83 tests, `RestfulBookerTest` 32, `ReqResTest` 36) se
corrieron dos veces seguidas cada una, todas en verde, sin ningún 429 de la
x-api-key de demo de ReqRes esta vez. `pyflakes` y `mypy --ignore-missing-imports
--disallow-untyped-defs` sobre las nueve carpetas con código propio, limpios.

**`mypy` más estricto en la integración continua: seis banderas nuevas, cero
cambios de código.** Pool de las cuatro fuentes confirmado agotado una vez más,
contra los sitios reales: the-internet.herokuapp.com tiene hoy 76 ejemplos en su
propia portada (subieron 3 desde la última vez que se los contó, en la entrada de
`shared/api_fixtures.py`) y los 76 siguen 1 a 1 en `DesafiosPlaywright`, repasados
por nombre de archivo contra el HTML real de la home, sin ningún faltante ni
ningún test de más; `uitestingplayground.com` devolvió esta vez un 503 al
pedirlo (antes había sido un error de certificado TLS, misma imposibilidad de
confirmarlo desde este sandbox contra el sitio real, causa distinta) pero
`UiTestingPlaygroundTest` ya cubre, archivo por archivo, el mismo pool de 29
casos documentado hace varias entradas; SauceDemo y ReqRes/Restful Booker,
repasados contra sus propios test files, sin ningún endpoint nuevo.

El job `lint` de `.github/workflows/tests.yml` venía corriendo `mypy
--ignore-missing-imports --disallow-untyped-defs` desde la entrada de esa
bandera. Esa combinación exige que toda función tenga algún tipo declarado, pero
no mira más allá: una llamada sin tipar hecha desde una función que sí lo está,
un `# type: ignore` que dejó de hacer falta, un `cast()` redundante o una rama
que el propio mypy puede probar que nunca se ejecuta pasan todos en silencio. Se
probaron seis banderas adicionales (`--disallow-untyped-calls`,
`--check-untyped-defs`, `--disallow-untyped-decorators`, `--warn-redundant-casts`,
`--warn-unused-ignores`, `--warn-unreachable`), corriendo `mypy` dos veces
seguidas sobre las nueve carpetas con código propio (`DesafiosPlaywright`,
`UiTestingPlaygroundTest`, `TestX`, `ApiTest`, `RestfulBookerTest`, `ReqResTest`,
`practica/EjerciciosPython`, `practica/RepasoPlaywright`, `shared`): las nueve ya
las cumplían sin necesitar ningún cambio de código, a diferencia de la entrada
original de `--disallow-untyped-defs`, que sí había encontrado un parámetro sin
anotar. (Se probó también `--disallow-any-generics`, que sí encontró 12 casos
reales -- `dict` y `tuple` sin sus parámetros de tipo, en ocho archivos: siete de
`DesafiosPlaywright` y uno de `UiTestingPlaygroundTest` -- pero arreglarlos no es
un cambio chico de config como este, así que queda anotado acá para una entrada
propia en vez de mezclarlo con esta.)

Se agregaron las seis banderas al paso de `mypy` del job `lint`. De ahora en más,
una llamada sin tipar a una función que sí lo está, un `type: ignore` de más o un
`cast()` redundante rompen la integración continua en vez de pasar
desapercibidos, igual que ya pasaba con una función entera sin anotar desde la
entrada de `--disallow-untyped-defs`. `mypy --ignore-missing-imports
--disallow-untyped-defs --disallow-untyped-calls --check-untyped-defs
--disallow-untyped-decorators --warn-redundant-casts --warn-unused-ignores
--warn-unreachable .` corre limpio en las nueve carpetas, confirmado dos veces
seguidas antes de este commit.

**`mypy --disallow-any-generics`: los 12 casos que quedaron anotados en la entrada
anterior, arreglados.** Pool de las cuatro fuentes confirmado agotado de nuevo: los
76 ejemplos de the-internet.herokuapp.com siguen 1 a 1 en `DesafiosPlaywright`, los
29 de `uitestingplayground.com` (hoy alcanzable por HTTP, a diferencia de las dos
últimas veces) siguen 1 a 1 en `UiTestingPlaygroundTest`, y SauceDemo y
ReqRes/Restful Booker no sumaron ningún endpoint nuevo. Los 12 casos eran todos
`dict` o `tuple` sin sus parámetros de tipo (`[K, V]` / `[T, ...]`), repartidos en
ocho archivos: seis fixtures `browser_context_args` que pisan la de
`pytest-playwright` (`test_basic_auth.py`, `test_digest_auth.py`,
`test_secure_file_download.py`, `test_geolocation.py` -- esta última también en el
propio `coordenadas_simuladas`), dos parámetros `valores` de tests parametrizados
(`test_form_validation.py`, `test_large_form.py`), cuatro firmas con el `tuple` de
ocho strings de cada caso de `test_locale.py`, y el retorno de
`GeolocationPage.error_crudo_de_get_current_position()` en
`UiTestingPlaygroundTest`.

Cada uno se tipó con el genérico más preciso que el propio código permite en vez de
uno de relleno: `dict[str, object]` para los `browser_context_args`, que
realmente mezclan valores de tipos distintos (`str`, `dict` anidado) entre los
distintos tests que los pisan; `tuple[float, float]` ya estaba puesto a mano en
`coordenadas_simuladas` y solo hacía falta repetirlo en la firma que lo recibe;
`dict[str, str]` en `test_large_form.py`, porque sus dos casos (`CASOS_BLOQUEADOS`)
solo tienen valores string; un alias `CasoDeLocale = tuple[str, str, str, str, str,
str, str, str]` en `test_locale.py`, para no repetir un tuple de ocho elementos en
las cuatro firmas que lo reciben; y `dict[str, Any]` -- el mismo patrón que ya usa
`RestfulBookerTest/test_bookings.py` -- en los dos casos donde un tipo preciso no
alcanzaba: `test_form_validation.py` desempaqueta `valores` con `**valores` contra
`FormValidationPage.completar()`, que mezcla parámetros `str` y uno `bool`, así que
cualquier unión de tipos concreta choca con mypy al desempaquetarla como kwargs; y
`GeolocationPage.error_crudo_de_get_current_position()` arma su diccionario de
retorno con ramas de forma distinta (`{ok, lat, lon}` contra `{ok, code, message}`)
según si `getCurrentPosition()` resuelve o rechaza, así que tampoco hay un tipo de
valor único y honesto para sus claves.

Se agregó `--disallow-any-generics` al paso de `mypy` del job `lint`, que ahora
corre con las siete banderas de la entrada anterior más esta octava sobre las
nueve carpetas, confirmado limpio dos veces seguidas antes de este commit. De
ahora en más, un `dict` o `tuple` sin sus parámetros de tipo rompe la integración
continua igual que ya pasaba con una función sin anotar o una llamada sin tipar.
Las dos suites de UI afectadas (`DesafiosPlaywright`, los siete archivos tocados;
`UiTestingPlaygroundTest`, `test_geolocation.py`) se corrieron dos veces seguidas
después del cambio, las dos en verde (60 tests y 5 tests respectivamente) -- es un
cambio de anotaciones de tipo únicamente, ningún `.py` cambió de comportamiento en
runtime.

**`mypy --warn-return-any`: encontró un bug de verdad disfrazado de nada -- `self.page`
venía sin tipo en las tres suites de UI desde el refactor de `shared/base_page.py`.**
Pool de las cuatro fuentes confirmado agotado de nuevo, contra los sitios reales: los
76 ejemplos de `the-internet.herokuapp.com` (mismo número que la entrada anterior)
siguen 1 a 1 en `DesafiosPlaywright`, los 29 de `uitestingplayground.com` siguen 1 a 1
en `UiTestingPlaygroundTest`, y SauceDemo y ReqRes/Restful Booker no sumaron ningún
endpoint nuevo. Se probaron dos banderas más de `mypy --strict`: `--strict-equality`
(cero hallazgos, ninguna comparación del repo mezcla tipos que no puedan ser iguales)
y `--warn-return-any` (una función que devuelve `Any` desde algo tipado más preciso
pasa en silencio sin ella). Esta segunda encontró **84 casos** la primera vez que se
probó -- con un detalle que casi hace descartar el hallazgo entero: corrida sin
`playwright` instalado de verdad en este sandbox, `--ignore-missing-imports` trata
todo `playwright.sync_api` como `Any`, así que cualquier `self.page.lo-que-sea(...)`
devuelve Any por esa sola razón y el resultado es puro ruido. Confirmado el motivo
con un repro de una línea (`reveal_type` sobre un import sin instalar vs. con
`pip install -r requirements.txt` corrido de verdad primero), y repetido el chequeo
con el paquete real: **60 casos siguieron ahí**, ya no explicables por un import
roto.

De esos 60, investigar de a uno en vez de tiparlos todos con `cast()` a ciegas
encontró la causa real de más de la mitad: `reveal_type(BasePage)` sobre el import
normal de `base_page.py` (cualquiera de las tres suites de UI) da **`Any`**, no la
clase real -- mypy no puede seguir el `importlib.util.spec_from_file_location` con
el que ese archivo reexporta `shared/base_page.py` (ver su propio docstring), así
que la clase entera, y por herencia cualquier `self.page` de cualquier Page Object
de `DesafiosPlaywright`, `UiTestingPlaygroundTest` y `TestX`, queda sin tipo para
mypy aunque en runtime sea exactamente la `Page` de Playwright que siempre fue. El
refactor que centralizó `BasePage` hace varias entradas (para borrar la copia y
pega de una clase de tres líneas en las tres suites) abrió sin que nadie lo viera
este punto ciego de tipado, invisible hasta hoy porque ninguna bandera anterior
miraba el tipo de retorno de una función ya anotada -- sólo si tenía anotación o
no.

La solución no fue tocar `base_page.py` (reexporta bien en runtime, el problema es
sólo que mypy no puede seguirlo) sino agregarle un `.pyi` al lado: un stub de tipos
que mypy lee en vez del `.py` real, con la misma forma exacta que ya tiene
`shared/base_page.py` (`page: Page` más su `__init__`). Python ignora los `.pyi`
por completo al ejecutar -- nunca corren, así que el mecanismo de reexportación con
`importlib` sigue intacto en runtime -- pero mypy sí los usa para resolver tipos, y
con él puesto `reveal_type(BasePage)` pasó a dar la clase real. Se agregó el mismo
`base_page.pyi` a las tres suites (`DesafiosPlaywright`, `UiTestingPlaygroundTest`,
`TestX`): bajó los 60 casos a 29, con `TestX` (los tres que tenía) en cero.

El propio cambio destapó un bug real que ninguna corrida de tests había atrapado:
con `self.page` ya tipado, `UiTestingPlaygroundTest/test_scroll_to_click.py` pasó a
marcar `scroll_to_click_page.page.viewport_size["height"]` como un índice sobre
`ViewportSize | None` -- `viewport_size` puede ser `None` según el propio stub de
Playwright (contexto sin viewport fijo), y el test lo indexaba directo, sin el
mismo `assert ... is not None` que dos líneas antes sí se le exige a
`bounding_box()`. Nunca falló en la práctica porque el viewport por default de
Playwright siempre trae uno, pero era el mismo tipo de suposición no verificada que
el propio test comenta estar evitando con `caja`. Se agregó el `assert` que
faltaba, mismo patrón que el de al lado -- con eso resuelto (no es un `Any` que
tiparle a nada, es un chequeo que faltaba), quedaron 28 casos reales de `Any` por
tipar.

Los 28 casos restantes (16 en `DesafiosPlaywright`, 7 en `UiTestingPlaygroundTest`,
4 en `RestfulBookerTest`, 1 en `ReqResTest`) no eran el mismo bug: son `evaluate()` /
`evaluate_all()` / `eval_on_selector()` de Playwright y `response.json()` de
`requests`, que devuelven `Any` por diseño -- el contenido de una página o de un
JSON es dinámico, ninguna librería podría tiparlo más preciso sin mentir. Se
envolvió cada uno con `cast()` al tipo exacto que la función ya declaraba
(`cast(int, ...)`, `cast(bool, ...)`, `cast(list[str], ...)`, el alias
`CasoDeLocale` ya existente para el `request.param` de `test_locale.py`, el
`bookingid`/`token` de las tres funciones `crear_reserva()` y los dos fixtures
`token`/`obtener_token` de `RestfulBookerTest` y `ReqResTest`, etc.), nunca a un
tipo más laxo "para que pase": documenta lo que el código ya asume que ese `Any`
va a ser, en vez de dejarlo sin marcar.

Se agregaron `--strict-equality --warn-return-any` al paso de `mypy` del job `lint`.
Las tres suites de UI (`DesafiosPlaywright` 474 tests, `UiTestingPlaygroundTest` 155,
`TestX` 45) y las dos de API tocadas (`RestfulBookerTest` 32, `ReqResTest` 36) se
corrieron dos veces seguidas cada una después de todos los cambios, todas en verde
-- la única diferencia de comportamiento real en runtime es el `assert` agregado en
`test_scroll_to_click.py`; los `.pyi` y los `cast()` son anotaciones de tipo puras.
`mypy` con las diez banderas y `pyflakes`, limpios en las nueve carpetas. De paso,
tres conteos de la tabla "Qué cubre" habían quedado desactualizados desde la última
vez que alguien los recalculó a mano (`DesafiosPlaywright` 471→474,
`RestfulBookerTest` 29→32, `TestX` 41→45, confirmados con
`pytest --collect-only` en vez de a ojo): se corrigieron junto con el total.

**`mypy --strict` completo en la integración continua: las cuatro banderas que
faltaban, cero cambios de código.** Pool de las cuatro fuentes confirmado agotado
una vez más, contra los sitios reales: `the-internet.herokuapp.com` sigue con los
mismos 76 ejemplos de la entrada anterior, repasados 1 a 1 contra `DesafiosPlaywright`
sin ningún faltante ni ninguno de más; `uitestingplayground.com` volvió a devolver
un error de certificado TLS al pedirlo desde este sandbox -- el mismo problema
puntual de entradas anteriores, no un cambio del lado del sitio -- pero
`UiTestingPlaygroundTest` ya cubre, archivo por archivo, los 29 casos documentados
hace varias entradas; SauceDemo y ReqRes/Restful Booker, repasados contra sus
propios test files, sin ningún endpoint nuevo.

El job `lint` venía corriendo nueve de las trece banderas que agrupa el atajo
`mypy --strict` (ver entradas anteriores), escritas una por una en vez de usar
ese atajo. Las cuatro que faltaban eran `--disallow-subclassing-any`,
`--disallow-incomplete-defs`, `--no-implicit-reexport` y `--extra-checks`. Se
probaron las cuatro juntas, corriendo `mypy` dos veces seguidas sobre las nueve
carpetas con código propio (`DesafiosPlaywright`, `UiTestingPlaygroundTest`,
`TestX`, `ApiTest`, `RestfulBookerTest`, `ReqResTest`, `practica/EjerciciosPython`,
`practica/RepasoPlaywright`, `shared`): cero hallazgos en las nueve, las dos veces.

`--no-implicit-reexport` era la que más parecía poder encontrar algo real: tres
suites de UI (`DesafiosPlaywright`, `UiTestingPlaygroundTest`, `TestX`) reexportan
`BasePage` con `importlib.util.spec_from_file_location` en vez de un `import`
común (ver la entrada de `shared/base_page.py`), y esa bandera existe justo para
marcar un nombre importado que no se vuelve a exportar explícitamente. Pero
`--no-implicit-reexport` solo revisa declaraciones `import ...` / `from ... import
...` estáticas -- el mecanismo con `importlib` no pasa por ninguna de las dos, así
que no hay nada que la bandera pueda ver ahí. Tampoco encontró nada en los
`conftest.py` de `ApiTest`/`RestfulBookerTest`/`ReqResTest`, que reexportan
`session` de `shared/api_fixtures.py` por el mismo mecanismo.

Se agregaron las cuatro banderas al paso de `mypy` del job `lint`, que con esto
queda corriendo exactamente el conjunto completo de `mypy --strict` -- trece
banderas -- más `--ignore-missing-imports` (necesaria porque este sandbox no
siempre tiene `playwright` instalado de verdad al correr mypy a mano) y
`--warn-unreachable`, que no es parte de `--strict` pero ya se había agregado
hace varias entradas. Es un cambio puramente de configuración de CI: ninguna
línea de código Python se tocó, así que no hizo falta volver a correr las
suites de tests -- sí se corrió `mypy` dos veces seguidas sobre las nueve
carpetas después del cambio, limpio en las nueve las dos veces.

**`DesafiosPlaywright/conftest.py`: la fixture de `test_typos.py`, el último archivo
con el patrón manual que quedaba sin revisar de esta serie.** Pool de las cuatro
fuentes confirmado agotado una vez más contra los sitios reales (`the-internet.herokuapp.com`
repasado página por página contra los 76 casos ya documentados, sin ningún
faltante), se repasó qué archivos de `DesafiosPlaywright` seguían sin fixture
propia después de las migraciones anteriores (29 fixtures originales + 14 +
`dialog_page` + `cookie_consent_page` + `challenging_dom_page` + `tables_page` +
`frames_page` + `ab_testing_page` + `two_factor_page` + `responsive_page` +
`forgot_password_page` + `entry_ad_page` + `upload_page` + `javascript_error_page`
+ `visual_differences_page`): `test_typos.py` nunca había entrado a ninguna
tanda, y no encajaba del todo en ninguna de las dos listas de exclusión ya
documentadas -- tres de sus siete tests navegan una sola vez y arman el Page
Object sin tocar nada más (`test_titulo_y_parrafo_introductorio_son_fijos`,
`test_el_html_roto_resuelve_en_dos_parrafos_reales`,
`test_el_parrafo_variable_es_uno_de_los_dos_textos_conocidos`), pero los otros
cuatro no: tres recargan en un loop buscando una variante al azar (mismo patrón
ya excluido de `/notification_message` y `/disappearing_elements`) y uno no usa
`page` en absoluto, solo compara los dos strings constantes carácter por
carácter.

Se agregó la fixture `typos_page` a `conftest.py` (import de `TyposPage`
incluido) y se migraron únicamente los tres tests que navegan una sola vez; los
otros cuatro siguen recibiendo `page` sin cambios, porque una fixture no evita
ninguna duplicación real ahí. Los 7 tests de `test_typos.py` se corrieron tres
veces seguidas en verde (contra el mismo `conftest.py` local con
`browser_type_launch_args` apuntando a `/opt/pw-browsers/chromium` que ya
documentan varias entradas anteriores, borrado antes de este commit). También
se corrió la carpeta completa dos veces seguidas: la primera, 3 fallos
(`test_digest_auth.py` x2 y `test_browser_permissions.py` x1, los mismos ya
documentados y causados por el sustituto de Chromium de este sandbox); la
segunda, 4 fallos -- los mismos tres más uno aislado de
`test_advanced_iframes.py`, que una entrada anterior ya había caracterizado
como flakiness real del sitio (cada corrida falla en un test distinto del
archivo). Ninguno de los dos corridas tocó `test_typos.py` ni ningún otro
archivo de este commit. `mypy --ignore-missing-imports .` y `pyflakes .` sobre
toda la carpeta, limpios. No queda ningún archivo de `DesafiosPlaywright` sin
revisar en esta serie de migraciones: los que siguen sin fixture propia
(`test_accessibility_issues.py`, `test_status_codes.py`,
`test_subdirectories.py`, `test_dynamic_content.py`, `test_dynamic_loading.py`,
`test_disappearing_elements.py`, `test_notification_message.py`,
`test_redirector.py`, `geolocation`, `locale`, `chat`, `websocket` y
`secure_file_download` por su `browser_context_args` propio) ya están
documentados arriba como exclusiones a propósito, no pendientes.

**`pytest.raises(Exception)` en dos archivos: una aserción tan amplia que un bug no
relacionado la hubiera dejado pasar igual.** Pool de las cuatro fuentes confirmado
agotado una vez más contra los sitios reales (`the-internet.herokuapp.com` repasado
contra sus 76 casos, `uitestingplayground.com` contra sus 29, SauceDemo contra sus 6
usuarios, ReqRes/Restful Booker contra lo que quedaba anotado de paginación, filtros
y contratos de schema: ningún caso real sin cubrir en ninguna de las cuatro). Se
probó `ruff check --select ALL` sobre las nueve carpetas con código propio como
segunda opinión de lint, sin agregarlo al repo: con todas las reglas activas marca
miles de preferencias de estilo (orden de imports, longitud de línea, falta de
docstrings) que no vale la pena perseguir, pero con la regla puntual `B017`
(`flake8-bugbear`, "assert raised exception is too broad") encontró cuatro casos
reales en `DesafiosPlaywright`: tres en `test_readonly_inputs.py` y uno en
`test_dynamic_controls.py`, todos con la misma forma, `with pytest.raises(Exception):`
alrededor de un `.fill()` o un `.click()` con `timeout` corto para confirmar que
Playwright rechaza una acción sobre un campo `readonly`/`disabled` o un botón
bloqueado durante un delay. El problema no es que el assert falle: es que, al capturar
`Exception` (la base de la que heredan prácticamente todos los errores de Python,
incluyendo `AttributeError` o `TypeError`), el test pasa igual de "verde" si el
timeout nunca ocurre y lo que se dispara en cambio es un error no relacionado -- un
typo en el selector del Page Object, por ejemplo. Reproducido a mano antes de tocar
nada: un `with pytest.raises(Exception): raise AttributeError("typo en el selector")`
en un test suelto pasa sin quejarse, exactamente como pasaría si la acción hubiera
tirado el timeout esperado. Confirmado también qué tipo concreto lanza Playwright en
este caso (`reveal_type` más una prueba directa): `playwright.sync_api.TimeoutError`,
subclase de `playwright.sync_api.Error`, no de ningún otro error de Python. Se
angostaron los cuatro `pytest.raises(Exception)` a `pytest.raises(PlaywrightTimeoutError)`
(`from playwright.sync_api import TimeoutError as PlaywrightTimeoutError`, con alias
para no tapar el `TimeoutError` nativo de Python), así el assert vuelve a probar lo
que el test dice probar -- que la acción expiró por no ser accionable -- y no
cualquier excepción que pase por ahí. Las 12 tests de los dos archivos corrieron tres
veces seguidas en verde. `mypy` (con el conjunto completo de `--strict` que ya corre
en CI) y `pyflakes` sobre los dos archivos, limpios. No se agregó `ruff` al lint de
la integración continua: encontrar estos cuatro casos no alcanza todavía para
justificar sumar una herramienta más al pipeline, a diferencia de cada bandera de
`mypy` de entradas anteriores, que sí se agregaron una por una porque quedaban
corriendo para siempre. Queda anotado como candidato para revisar si en algún
momento se vuelve a correr `ruff --select B017` contra el resto de las carpetas.

**El resto de los `pytest.raises(Exception, match=...)` y `except Exception` que la
entrada anterior dejó anotados: catorce casos más, en diez archivos.** La entrada
anterior angostó cuatro `pytest.raises(Exception)` sin `match` -- los únicos que
`ruff --select B017` puede ver, porque esa regla de `flake8-bugbear` deja de marcar
la excepción amplia en cuanto el assert lleva un `match`, aunque el tipo real siga
sin acotarse -- y quedó anotado revisar el resto a mano. Grep sobre las nueve
carpetas con código propio (fuera de `IspbossTest` y `practica`) encontró catorce
casos más, repartidos en diez archivos de `DesafiosPlaywright` y
`UiTestingPlaygroundTest`, con la misma forma de fondo: diez
`pytest.raises(Exception, match="Timeout")` alrededor de un `.click()`/`.fill()` con
timeout corto contra un control bloqueado, y cuatro más -- dos
`pytest.raises(Exception, match=...)` y dos `except Exception as error:` -- alrededor
de un selector inválido, un elemento obsoleto tras reconstruir una lista, y un
`contenteditable` al que se lo trata como si tuviera `.value`. El `match` ya reduce
el riesgo práctico (una excepción sin relación necesitaría además coincidir con el
texto exacto), pero no evita que `ruff` deje de ver el problema, ni deja en el tipo
lo que cada test ya sabe por el mensaje que espera.

Confirmado con `reveal_type` más una prueba directa, igual que la entrada anterior:
los diez casos de "Timeout" lanzan `playwright.sync_api.TimeoutError`; los otros
cuatro lanzan `playwright.sync_api.Error`, su clase base, no una subclase más
específica -- una falla de selector, un nodo desconectado del DOM o un
`contenteditable` sin `.value` no recorren el mismo camino que un timeout de
actionability, así que agruparlos bajo un único tipo hubiera sido tan impreciso como
no tiparlos. Se angostaron los diez primeros a `pytest.raises(PlaywrightTimeoutError)`
sin `match` (mismo alias que ayer, `from playwright.sync_api import TimeoutError as
PlaywrightTimeoutError`) y los otros cuatro a `PlaywrightError` --
`pytest.raises(PlaywrightError, match=...)` o `except PlaywrightError as error:`
(`from playwright.sync_api import Error as PlaywrightError`) -- conservando el
`match` en estos últimos porque `Error` sigue agrupando formas de fallo bien
distintas entre sí.

Las dos suites completas se corrieron de punta a punta en verde --
`UiTestingPlaygroundTest` (155 tests) y `DesafiosPlaywright` (474 tests) -- más los
diez archivos tocados corridos aparte dos veces más cada uno, sin un solo fallo en
ninguna corrida: ninguno de los fallos ya conocidos y anotados en entradas
anteriores (`browser_permissions`, `chat`, `floating_menu`, `forgot_password`,
`digest_auth`) apareció esta vez. `mypy` (el conjunto completo de `--strict` que ya
corre en CI) y `pyflakes` sobre las dos carpetas, limpios. `ruff --select B017`
vuelve a dar limpio sobre las nueve carpetas, igual que antes de este cambio -- la
regla nunca iba a marcar estos catorce casos porque todos llevaban `match`, así que
quedó confirmado a mano en vez de con la herramienta.

**`ApiTest/test_contrato_schema.py`: `/albums` y `/photos`, los dos únicos recursos de
JSONPlaceholder sin su propio contrato de schema.** Pool de las cuatro fuentes
confirmado agotado de nuevo contra los sitios reales (`the-internet.herokuapp.com`
repasado contra sus 73 casos listados en el menú más los 3 que quedan fuera de él
(`basic_auth`, `digest_auth`, `2fa`), `uitestingplayground.com` contra sus 29, los
seis usuarios de SauceDemo, y ReqRes/Restful Booker/JSONPlaceholder contra paginación,
filtros y contratos: ningún caso real sin cubrir). De los seis recursos de
JSONPlaceholder, `test_contrato_schema.py` ya tenía esquema para `/users`, `/posts`,
`/todos` y `/comments`, pero no para `/albums` ni `/photos` -- sus propios archivos
(`test_albums.py`, `test_photos.py`) verifican el JSON de un recurso individual
comparándolo entero contra un dict literal, que prueba ese id puntual pero no deja
una forma reusable para validar cualquier otra respuesta del mismo recurso.

Se agregaron `SCHEMA_ALBUM` (`userId`, `id`, `title`) y `SCHEMA_PHOTO` (`albumId`,
`id`, `title`, `url`, `thumbnailUrl`), verificados contra `GET /albums/1` y
`GET /photos/1` reales antes de escribirlos, y cuatro tests: uno de contrato por
recurso (`test_album_individual_cumple_el_contrato`,
`test_foto_individual_cumple_el_contrato`) y uno que confirma que cada esquema
rechaza un documento inválido -- `userId` como string en el álbum, mismo caso que ya
prueba `SCHEMA_USUARIO`, y una foto sin el campo `url`, mismo patrón que el "avatar
sin url" de ReqRes -- para no confiar en un esquema que por error aceptara cualquier
cosa. Los 14 tests de `test_contrato_schema.py` y la carpeta completa de `ApiTest`
(87 tests) corrieron tres veces seguidas en verde. `mypy` (el conjunto completo de
`--strict` que ya corre en CI) y `pyflakes` sobre la carpeta, limpios.

## Instalación

```bash
git clone https://github.com/matitrova/QaTest.git
cd QaTest

python3 -m venv venv
source venv/bin/activate      # Mac/Linux
venv\Scripts\activate         # Windows

pip install -r requirements.txt
python3 -m playwright install chromium
```

Cada suite se corre desde su carpeta, como muestran los comandos de arriba. La
integración continua hace lo mismo: ver [`.github/workflows/tests.yml`](.github/workflows/tests.yml).

## Autor

**Matías Trovato** — QA con cuatro años como responsable de calidad de un sistema de
facturación en producción, hoy automatizando con Python, Playwright y Pytest.
[GitHub](https://github.com/matitrova)
