import os
html_files = [f for f in os.listdir('.') if f.endswith('.html')]
for f in html_files:
    with open(f, 'r', encoding='utf-8') as file:
        content = file.read()
    
    # Reemplazar botón de Iniciar Sesión de la cabecera
    content = content.replace('<button class="btn-login" id="loginBtn" onclick="doLogin()">Iniciar Sesión</button>', '<a href="login.html" class="btn-login" id="loginBtn" style="display:inline-block; text-align:center;">Iniciar Sesión</a>')
    
    # Reemplazar el botón "Iniciar sesion" en las sections como foro.html
    content = content.replace('<button class="btn-primary" onclick="doLogin()">Empezar, Iniciar Sesión Ahora</button>', '<a href="login.html" class="btn-primary" style="display:inline-block; text-align:center;">Empezar, Iniciar Sesión Ahora</a>')

    if f == 'quienes.html':
        old_text = "EnMood nace con la firme vocación de convertirse en la plataforma definitiva de salud mental para la juventud. Entendemos a la perfección tus problemas diarios, tus bajones y tus agobios, porque todos hemos pasado por lo mismo.<br><br>Hemos creado un entorno estimulante, completamente seguro y repleto de recursos de acceso libre y real para apoyarnos mutuamente. Creemos en una comunicación horizontal y cálida. ¡No estás solo en esto!"
        new_text = "Somos un equipo compuesto por universitarios que ha creado EnMood con la firme vocación de desarrollar la plataforma de salud mental que desearíamos haber tenido, focalizada 100% en la juventud y en nosotros los estudiantes. Entendemos a la perfección tus problemas diarios con los estudios, tus bajones y tus agobios, porque literalmente todos hemos pasado por lo mismo hace nada.<br><br>Hemos construido este refugio como un entorno estimulante, completamente seguro y repleto de recursos de acceso libre y real para apoyarnos mutuamente basándonos en nuestras propias vivencias y asesoramiento profesional. Creemos profundamente en una comunicación horizontal y muy cálida. Recuerda estudiante: ¡No estás solo en esto!"
        content = content.replace(old_text, new_text)

    with open(f, 'w', encoding='utf-8') as file:
        file.write(content)
