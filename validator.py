# validator.py - Versión que maneja CUALQUIER codificación
import json
import sys
from datetime import datetime

def validate_tweet(data):
    """Valida que un tweet tenga los campos requeridos"""
    errors = []
    
    if 'text' not in data:
        errors.append("❌ Falta el campo 'text'")
    elif not isinstance(data['text'], str):
        errors.append("❌ El campo 'text' debe ser un string")
    elif len(data['text']) < 1:
        errors.append("❌ El campo 'text' no puede estar vacío")
    
    if 'datetime_utc' not in data:
        errors.append("❌ Falta el campo 'datetime_utc'")
    else:
        try:
            datetime.fromisoformat(data['datetime_utc'].replace('Z', '+00:00'))
        except ValueError:
            errors.append(f"❌ El campo 'datetime_utc' debe ser una fecha ISO válida: {data['datetime_utc']}")
    
    return errors

def read_json_file(filename):
    """Lee un archivo JSON con detección automática de codificación"""
    # Intenta varias codificaciones
    encodings = ['utf-8-sig', 'utf-8', 'utf-16', 'utf-16le', 'utf-16be', 'latin-1']
    
    for encoding in encodings:
        try:
            with open(filename, 'r', encoding=encoding) as f:
                return json.load(f)
        except (UnicodeDecodeError, json.JSONDecodeError):
            continue
    
    # Si falla todo, intenta leer como binario y limpiar
    with open(filename, 'rb') as f:
        content = f.read()
        # Eliminar BOM si existe
        if content.startswith(b'\xef\xbb\xbf'):
            content = content[3:]
        elif content.startswith(b'\xff\xfe') or content.startswith(b'\xfe\xff'):
            content = content[2:]
        # Intentar decodificar como UTF-8 ignorando errores
        text = content.decode('utf-8', errors='ignore')
        return json.loads(text)

def main():
    if len(sys.argv) < 2:
        print("❌ Uso: python validator.py <archivo.json>")
        sys.exit(1)
    
    try:
        data = read_json_file(sys.argv[1])
        errors = validate_tweet(data)
        
        if errors:
            print("❌ Validación fallida:")
            for error in errors:
                print(f"  {error}")
            sys.exit(1)
        else:
            print("✅ Tweet válido!")
            
    except FileNotFoundError:
        print(f"❌ Archivo no encontrado: {sys.argv[1]}")
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"❌ Error: El archivo no es un JSON válido - {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()