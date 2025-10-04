# crear modulo de funciones
def validar_usuario(nombre_usuario):
    # Validar longitud mínima
    if len(nombre_usuario) < 7:
        return "El nombre de usuario debe contener al menos 7 caracteres"

    # Validar longitud máxima
    if len(nombre_usuario) > 12:
        return "El nombre de usuario no puede contener más de 12 caracteres"

    # Validar que sea alfanumérico
    if not nombre_usuario.isalnum():
        return "El nombre de usuario puede contener solo letras y números"

    # Si todo es válido
    return True