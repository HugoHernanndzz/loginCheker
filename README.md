# loginChecker – Verificador de credenciales en brechas (GUI)

Aplicación de escritorio en **Python + Tkinter** que comprueba si un **correo** ha aparecido en brechas de datos y si una **contraseña** (sin enviarla en claro) ha sido filtrada, utilizando los servicios de **Have I Been Pwned (HIBP)** y **Pwned Passwords**.
Se ha desarrollado con el propósito de actuar como un filtro previo al registro de un usuario en un servicio.
De esta forma, si unas credenciales de acceso resultan vulnerables antes del propio registro, el sistema puede detectarlo y alertar al usuario, permitiendo que utilice unas más seguras.
El objetivo final es mejorar la seguridad de las cuentas desde el momento en que se crean, reduciendo el riesgo de compromisos futuros.

---

## 🛠️ Funcionalidades
- Entrada de **email** y **contraseña** en una ventana Tkinter.
- Consulta de:
    - Brechas asociadas al correo (API HIBP v3).
    - Presencia de la contraseña mediante el método de **k-anonymity** (API Pwned Passwords /range).
- Mensajes de advertencia o confirmación en cuadros de diálogo.  

> [!NOTE]
> El archivo passCheck.py incluye la misma funcionalidad pero solo para la comprobación de contraseñas.

---

## ✅ Requisitos previos
- **Python 3.10+** (recomendado).
- **Paquetes Python**:
    - `requests`
    - `python-dotenv` (no necesario para el passCheck.py)

```bash
pip install -r requirements.txt
```

- **Tkinter**
- **Clave de API de HIBP** (solo para la consulta de brechas por email):
- Conectividad a Internet.

---

## 🧩 Funcionamiento del código
El archivo principal (`loginCheck.py`) se compone de los siguientes bloques:
### 1. Importación y carga de entorno
- Se importan los módulos:
    - `requests` → para realizar las llamadas HTTP a las APIs.
	- `hashlib` → para calcular el hash SHA-1 de la contraseña.
	- `tkinter` y `messagebox` → para construir la interfaz gráfica.
	- `dotenv` y `os` → para cargar la clave API desde el archivo `.env`.
- Se obtiene la clave API (`clienteKey`) desde el archivo `.env`.
### 2. Función principal: `comprobar(usuario, contra)`
Esta función realiza dos comprobaciones principales:
#### 🧱 a) Hash de contraseña (Pwned Passwords)
1. Calcula el hash **SHA-1** de la contraseña y lo divide:
    - Los **5 primeros caracteres** → prefijo (`kAnonimity`).
    - El resto → sufijo (`otraParte`).
2. Envía una petición al endpoint  
    `https://api.pwnedpasswords.com/range/{kAnonimity}`  
    usando el encabezado: 
    
```python
headers = {"Add-Padding": "True"}
```

- **`Add-Padding`**: solicita a la API incluir líneas adicionales aleatorias para **ocultar la longitud real** de la respuesta y reforzar el anonimato.
3. Recorre las respuestas devueltas y compara el sufijo con el hash completo local.  
    Si hay coincidencia, indica cuántas veces se ha encontrado esa contraseña.
#### 🧱 b) Comprobación de correo (HIBP API v3)
Envía una petición a:
`https://haveibeenpwned.com/api/v3/breachedaccount/{usuario}`
con las siguientes cabeceras:

```python
headers = {
    "hibp-api-key": clienteKey,
    "truncateResponse": "False",
    "IncludeUnverified": "true"
}
```

📘 **Significado de cada campo:**

| Cabecera                | Descripción                                                                                                                                                |
| ----------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **`hibp-api-key`**      | Contiene la clave de API personal del usuario, necesaria para autenticar las peticiones al servicio.                                                       |
| **`truncateResponse`**  | Indica si se desea una respuesta resumida.  <br>Con `False`, se devuelven todos los detalles de cada brecha (nombre, fecha, dominios, etc.).               |
| **`IncludeUnverified`** | Permite incluir en la respuesta las brechas no verificadas oficialmente por HIBP. Esto amplía la búsqueda, pero puede contener fuentes aún no confirmadas. |

4. Si el estado es **200 OK**, se recorren las brechas devueltas y se muestran sus nombres y fechas en pantalla.
### 3. Interfaz gráfica (Tkinter)
- Dos campos de entrada (`Entry`) para correo y contraseña.
- Botón **“Comprobar”** que ejecuta `comprobar(email.get(), password.get())`.
- Uso de `messagebox.showwarning()` y `showinfo()` para mostrar resultados.
### 4. Ejecución
El script finaliza con:

```python
ventana.mainloop()
```
que mantiene activa la ventana hasta que el usuario la cierra.

---

## ⚠️ Advertencia importante
> [!WARNING]
> La funcionalidad **`checkEmail`** no ha sido **comprobada en ejecución real**, ya que la API de Have I Been Pwned requiere una **clave de pago** para el endpoint `/breachedaccount/{email}`.
> 
> El código implementa correctamente la estructura de la petición y el manejo esperado de la respuesta, pero **no se ha podido verificar su funcionamiento final** por falta de acceso a una clave API válida.
> 
> Se recomienda probar esta función únicamente si se dispone de una suscripción activa y de una API Key válida de HIBP.

---

## 🧪 Conclusiones
- Este proyecto demuestra cómo **interactuar con APIs seguras** sin exponer datos sensibles.
- Enseña el principio de **k-anonymity** aplicado a contraseñas y buenas prácticas de **seguridad de credenciales**.
- También introduce el uso de **variables de entorno** para gestionar claves de forma responsable.
- Es una práctica muy útil para aprender sobre **seguridad aplicada, interfaces gráficas y peticiones HTTP** en Python.

---
## 🚀 Futuras actualizaciones
Estas son algunas mejoras y ampliaciones previstas para futuras versiones del proyecto:
- Posibilidad de dejar el campo `email` en blanco, eliminando así la necesidad del archivo `passCheck.py`
- **Interfaz más moderna:** rediseño con `customtkinter` o `PyQt` para una apariencia más profesional y adaptativa.
- **Comprobaciones en paralelo:** uso de hilos (`threading`) o asincronía (`asyncio`) para evitar bloqueos en la interfaz mientras se realizan las peticiones.
- **Gestión de errores avanzada:** manejo de excepciones HTTP y mensajes personalizados para casos como `429 Too Many Requests` o fallos de conexión.
- **Integración de barra de progreso o indicador de carga**, mostrando al usuario el estado de la comprobación.
- **Modo oscuro y accesibilidad**, mejorando la legibilidad para todo tipo de usuarios.
- **Soporte multiplataforma ampliado**, con empaquetado ejecutable mediante `PyInstaller` o `cx_Freeze`.
- **Historial local opcional**, permitiendo guardar de forma cifrada los resultados anteriores (sin contraseñas en texto claro).
- **Validación previa de email y contraseña**, verificando el formato antes de enviar peticiones a las APIs.
- **Internacionalización**, permitiendo elegir idioma (por ejemplo, español / inglés) desde la propia interfaz.
- **Posible versión CLI (línea de comandos)**, para entornos sin interfaz gráfica o automatización de comprobaciones.

---

## 🤖 Asistencia de IA
> [!IMPORTANT]
> Parte del contenido de este proyecto (código y documentación) fue desarrollado con asistencia de herramientas de inteligencia artificial.
>
> Todas las decisiones de diseño, integración, pruebas y publicación final fueron realizadas por **Hugo Hernández**.

---

## 👤 Autor
Proyecto de seguridad didáctica para verificación de credenciales con HIBP y Pwned Passwords vía GUI en Python.  
Creado por Hugo Hernández.

---

## 📄 Licencia
Este proyecto está bajo la licencia **MIT**, lo que significa que puedes usar, copiar y modificar el código libremente siempre que mantengas el aviso de copyright original.

Consulta el archivo [LICENSE](./LICENSE) para más detalles.