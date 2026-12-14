# Tareas-de-lógica-de-programación
Repositorio donde están las tareas de la materia
Nombre del proyecto: Gestor de contraseñas con aplicación web y móvil
Objetivo del proyecto: Desarrollar un gestor de contraseñas con una aplicación web y móvil que permita a una persona almacenar, consultar y generar sus credenciales de acceso de manera cifrada en su propio dispositivo, las mismas que están protegidas por una única contraseña maestra que nunca se almacena. El sistema incorporará evaluación de fortaleza y verificación de filtraciones, desbloqueo biométrico y sincronización manual de la bóveda cifrada entre dispositivos con la finalidad de reducir la reutilización de contraseñas inseguras y su almacenamiento en lugares públicos.
Funcionalidades del sistema: 
Registro de cuenta maestra: El usuario crea una contraseña maestra la primera vez que ingresa a la aplicación, el sistema valida su fortaleza, genera una sal aleatoria, deriva la clave de cifrado y crea una bóveda vacía y cifrada. Esta contraseña no se guarda en ninguna parte.
Inicio de sesión: El usuario accede a su bóveda con su contraseña maestra. Si esta es incorrecta, el sistema permite un número limitado de intentos y después bloquea el acceso.
Desbloqueo con biometría: Es una alternativa al inicio de sesión con contraseña, se puede acceder a la aplicación mediante huella dactilar o reconocimiento facial, apoyándose con los lectores biométricos del dispositivo. Si esto falla el sistema siempre puede solicitar la contraseña maestra. 
Almacenamiento de credenciales: El usuario guarda el servicio, el usuario y la contraseña de cada cuenta. Los datos se cifran antes de guardarse en el almacenamiento local del dispositivo. 
Consulta y copia de credenciales: El usuario busca un servicio y recupera sus datos, que se descifran únicamente durante la sesión activa. La contraseña puede copiarse al portapapeles para usarla sin escribirla.
Generación de contraseñas seguras: El sistema crea contraseñas aleatorias con un generador criptográficamente seguro, permitiendo elegir la longitud y los tipos de caracteres.
Evaluación de fortaleza y verificación de filtraciones: Al guardar una credencial, el sistema evalúa qué tan robusta es la contraseña y, si el usuario lo activa, consulta una API externa para saber si aparece en filtraciones conocidas, sin enviar la contraseña completa. Esta función es opcional.
Sincronización manual de la bóveda: El usuario inicia la sincronización cuando lo decide, por ejemplo con un botón "Sincronizar ahora". El sistema envía una copia ya cifrada al servicio de sincronización y recibe la versión más reciente, de modo que los dispositivos queden alineados sin que el servicio pueda leer el contenido.
Características transversales
Seguridad: cifrado AES-256-GCM, derivación de clave con Argon2 y sal, y cifrado realizado en el dispositivo.
Privacidad: ningún servicio externo recibe datos sin cifrar.
Multiplataforma: misma lógica y mismas reglas de seguridad en la aplicación web y en la móvil.
Usabilidad: una sola contraseña que recordar y acceso rápido mediante biometría.
