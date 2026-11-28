# Registro por email con Brevo (gratis)

Objetivo: que quien visite la web deje su nombre y email, recibir esos datos en Brevo y enviar desde allí las noticias de última hora. La web no guarda ningún dato: solo abre la página de registro de Brevo.

Plan gratis de Brevo (según su página oficial, nov 2026): 300 emails al día y hasta 100.000 contactos. Si un día tienes más de 300 suscriptores, los envíos se reparten en varios días o hay que pasar a un plan de pago.

## 1. Crear la cuenta y la lista
1. Entra en brevo.com y crea una cuenta gratis.
2. Rellena el remitente: nombre **WallBlock News** y un email tuyo. Brevo puede pedirte validar la dirección o el dominio; sigue sus avisos.
3. Ve a **Contactos → Listas** y crea una lista llamada **WallBlock News · Gratis**.

## 2. Crear el formulario
1. **Marketing → Forms → Sign-up → Create sign-up form → Full page/embedded**.
2. Ponle nombre interno (por ejemplo "Registro web") y activa **Enable Opt-in field**. Así se añaden la casilla de consentimiento y el aviso de protección de datos.
3. Campos: **Email** (obligatorio) y **Nombre** (atributo FIRSTNAME).
4. Texto de la casilla de consentimiento (cámbialo si quieres, pero la casilla no puede ir marcada de antemano):
   > Quiero recibir por email información y noticias de última hora de WallBlock News. Puedo darme de baja cuando quiera. Más información en la política de privacidad.
5. Enlaza la política de privacidad (ver el apartado 5).
6. En **Settings** elige **Double confirmation email** con la plantilla por defecto. Brevo recomienda copiar el texto de consentimiento dentro de ese email de confirmación, porque es la prueba de lo que aceptó cada persona.
7. En **Share**, copia la **URL del formulario**. Esa URL no se puede personalizar. Pulsa **Preview your form** para ver cómo queda y termina con **Done**.

## 3. Conectarlo con la web
1. Abre la web, pulsa **✏️ Edit site → Signup**.
2. Pega la URL en **Sign-up page link**. Déjala tal cual, sin `{name}` ni `{email}`: Brevo no documenta datos precargados en estos formularios.
3. Pulsa **Save & publish**. Desde ese momento la sección aparece para los visitantes.

## 4. Probarlo antes de anunciarlo
1. Apúntate tú con otro email.
2. Comprueba que llega el email de confirmación y que, al confirmar, aparece el contacto en la lista.
3. Envíate una campaña de prueba y comprueba que trae el enlace de baja y la dirección postal en el pie.

## 5. Política de privacidad (plantilla, que la revise tu gestor)
Debe estar publicada en una página con su propio enlace y decir al menos:
- **Responsable:** [tu nombre o empresa, NIF, dirección, email de contacto].
- **Qué datos:** nombre y email.
- **Para qué:** enviarte información y noticias de WallBlock News por email.
- **Base legal:** tu consentimiento (la casilla del formulario).
- **Quién los trata por nosotros:** Brevo, nuestro proveedor de envío de emails.
- **Cuánto tiempo:** hasta que te des de baja.
- **Tus derechos:** acceso, rectificación, supresión, oposición, limitación y portabilidad, escribiendo a [email]. Puedes reclamar ante la autoridad de protección de datos (en España, la AEPD).
- **Baja:** enlace al pie de cada email.

Cuando la tengas publicada, pega su enlace en **Privacy policy link** (misma pestaña *Signup*) y aparecerá bajo el botón.

## 6. Cómo enviar
1. En Brevo: **Campaigns → Email → Create**, elige la lista y pega el contenido.
2. El contenido de cada envío (resumen y última hora, con fuentes y sin consejos de inversión) lo puedo redactar yo cada día; tú lo pegas y envías, o lo dejamos programado más adelante.
3. Máximo 300 envíos al día en el plan gratis.

## 7. Premium más adelante
Cuando veas cuánta gente se apunta, decidimos si Premium (última hora por Telegram) pasa a ser de pago y a qué precio. Hasta entonces, en la web figura como "próximamente" y sin precio.
