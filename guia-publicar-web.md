# Cómo poner WallBlock News en internet (guía fácil)

Hoy la web vive en este enlace, que ya funciona y se actualiza solo cuando yo (o tú, con **✏️ Edit site**) publicamos:

**https://claude.ai/artifact/1N3fGgKfvNYYdRrZh14GGs**

Para tener una dirección propia (por ejemplo `wallblocknews.com`) hay dos caminos. Puedes empezar por el A hoy y pasar al B cuando quieras.

---

## Paso 0 · Comprar el dominio (necesario en los dos caminos)

1. Compra un `.com` en **Cloudflare Registrar** (precio de coste, unos 10 $/año) o en **Namecheap**. Mira que el nombre esté libre y que se escriba fácil en un vídeo: `wallblocknews.com` es corto y claro.
2. Activa la renovación automática y la protección de datos del titular (suele ser gratis).
3. Apunta en un papel el usuario y la contraseña del registrador. Es lo único que no se puede recuperar fácilmente.

---

## Camino A · Redirección al enlace actual (hoy, 10 minutos)

La dirección corta lleva a la web de siempre.

1. En el panel del registrador, busca **Redirect / URL forwarding** del dominio.
2. Destino: `https://claude.ai/artifact/1N3fGgKfvNYYdRrZh14GGs`, tipo **301 permanente**, con y sin `www`.
3. Espera entre 5 minutos y unas horas y prueba `https://tudominio.com`.

**Ventajas:** gratis, sin más cuentas, el botón **✏️ Edit site** sigue funcionando y la web sigue siendo la misma.
**Inconvenientes:** al entrar, la barra del navegador muestra `claude.ai/...` y no tu dominio; Google no posiciona bien las webs que redirigen, así que no vendrá tráfico por buscador. Sirve para poner el dominio en los vídeos y que la gente llegue desde TikTok o Instagram.

---

## Camino B · Alojamiento propio (la opción profesional)

La web se queda en tu dominio (`https://tudominio.com`), con candado, rápida y con buscadores.

1. Crea una cuenta gratis en **Netlify** (o Cloudflare Pages, o GitHub Pages: valen los tres).
2. Yo te preparo la carpeta de la web ya empaquetada (`wallblock-web-copia-28nov.zip` es una copia de ella). En Netlify: **Add new site → Deploy manually** y arrastras la carpeta descomprimida. En un minuto tienes una dirección `algo.netlify.app`.
3. En **Domain management → Add a custom domain** pones tu dominio y sigues las instrucciones (dos registros DNS en el registrador). El candado HTTPS se activa solo.
4. Pon el dominio en la **biografía de TikTok e Instagram** (los enlaces dentro de los vídeos no se pulsan).

**Qué cambia respecto al camino A:**
- El botón **✏️ Edit site** y las funciones que solo existen dentro de claude.ai (por ejemplo el chat de Wallie) **no funcionan fuera de claude.ai**. Las noticias, gráficos, mapas, vídeos, idiomas y el registro por email sí.
- Para cambiar contenido hay dos maneras: me lo dices y lo actualizo yo en el archivo `content.json` y lo vuelvo a subir (hay conector de Netlify en esta cuenta, así que puedo hacerlo directamente), o editas tú `content.json` a mano.
- Gana: dirección propia, buscadores, instalar la web como app con el icono y el nombre de WallBlock, y velocidad.

**Mi recomendación:** empieza por el **A** esta semana para poner el dominio en los vídeos ya, y pasa al **B** cuando quieras que Google traiga visitas. Antes de pasar al B conviene tener el enlace de registro de Brevo puesto (ver `guia-registro-email.md`) y la política de privacidad publicada.

---

## El QR y el dominio en los vídeos

- Sí: poner el dominio en todos los vídeos de TikTok e Instagram es buena idea. Ponlo escrito grande en el último segundo y repite el QR.
- El QR actual abre el enlace de claude.ai. **Cuando tengas dominio, hay que rehacerlo apuntando al dominio** para que no deje de funcionar si algún día cambia el enlace. Dime el dominio y lo hago yo: genero `qr-web-wallblock.png` (con el logo en el centro), `qr-web-wallblock-simple.png` y `qr-web-wallblock.svg` (para imprimir) en la carpeta `marca/`, y actualizo la tarjeta de la web y el final del vídeo de Breaking News.
- Probar siempre el QR con dos móviles distintos antes de publicarlo.

---

## Lista antes de anunciar la web

- [ ] Dominio comprado y funcionando (A o B).
- [ ] Enlace de registro de Brevo en **✏️ Edit site → Signup** (hasta entonces los visitantes no ven el registro).
- [ ] Política de privacidad publicada y enlazada (plantilla en `guia-registro-email.md`).
- [ ] QR rehecho con el dominio y probado.
- [ ] Dominio en la bio de TikTok e Instagram.
- [ ] Revisar un par de noticias y el pie de página de cada idioma que vayas a anunciar.

*Solo informa. No es asesoramiento financiero.*
