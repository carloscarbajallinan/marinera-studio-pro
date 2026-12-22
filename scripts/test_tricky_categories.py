import sys
sys.stdout.reconfigure(encoding='utf-8')

print("="*80)
print("TEST DE AUTODIAGNÓSTICO 3: SUITE DE 25 CASOS DE BORDE DE CLASIFICACIÓN")
print("="*80)

def select_prompt_for_category(subfolder_str, file_name=''):
    text = f"{subfolder_str} {file_name}".lower()
    clothing_keywords = [
        'falda', 'faldas', 'blusa', 'blusas', 'vestido', 'vestidos',
        'traje', 'trajes', 'enague', 'enagues', 'enagua', 'enaguas',
        'pantalon', 'pantalones', 'camisa', 'camisas', 'chaleco',
        'poncho', 'polo', 'bobo', 'bobos', 'razo', 'anaco', 'anacos'
    ]
    if any(ck in text for ck in clothing_keywords):
        return "PROMPT_MODA_MODELO", 'MODA_MODELO'
        
    jewelry_keywords = [
        'accesorio', 'accesorios', 'arete', 'aretes', 'escapulario', 'escapularios',
        'collar', 'collares', 'filigrana', 'joya', 'joyas', 'joyeria', 'joyería',
        'prendedor', 'broche', 'tocado', 'sombrero', 'sombreros', 'faja', 'fajas',
        'manto', 'mantos', 'pardo', 'pardos'
    ]
    if any(jk in text for jk in jewelry_keywords):
        return "PROMPT_JOYERIA_ACCESORIOS", 'JOYERIA_ACCESORIO'
        
    return "PROMPT_MODA_MODELO", 'MODA_MODELO'

test_cases = [
    # Moda / Danza (Esperado: MODA_MODELO)
    ("Falda de Ensayo de razo 1 bobo con cinta blanca", "d72049af.jpg", "MODA_MODELO"),
    ("Falda para Ensayo de Razo - Lila con cinta morada", "foto (3).png", "MODA_MODELO"),
    ("Falda Tafeta Licrada de Dos Colores", "8.jpg", "MODA_MODELO"),
    ("Anaco recogido con pliegues", "1.jpg", "MODA_MODELO"),
    ("Blusa amazonas", "1.jpg", "MODA_MODELO"),
    ("Blusa Manga 3/4 Escote Princesa Bruselas Imperial", "2.jpg", "MODA_MODELO"),
    ("Traje mochero con bobos", "1.jpg", "MODA_MODELO"),
    ("Traje Piurano Tradicional Doble Pasacintas", "1.jpg", "MODA_MODELO"),
    ("Enagues de bruselas con brillo", "1.jpg", "MODA_MODELO"),
    ("Camisa de Marinera para Hombre", "1.jpg", "MODA_MODELO"),
    ("Poncho de Lana para Marinera", "1.jpg", "MODA_MODELO"),
    ("Polo de Ensayo para Marinera", "1.jpg", "MODA_MODELO"),
    ("Traje Mórrope de Lambayeque Verde", "1.jpg", "MODA_MODELO"),
    
    # Joyería / Bodegón / Accesorios Aislados (Esperado: JOYERIA_ACCESORIO)
    ("Accesorios / Aretes para Marinera", "1.jpg", "JOYERIA_ACCESORIO"),
    ("Juego de Collar y Aretes para Marinera", "1.jpg", "JOYERIA_ACCESORIO"),
    ("Escapulario para Hombre", "1.jpg", "JOYERIA_ACCESORIO"),
    ("Escapulario para Mujer de Marinera", "1.jpg", "JOYERIA_ACCESORIO"),
    ("Faja de Hilo para Hombre", "1.jpg", "JOYERIA_ACCESORIO"),
    ("Faja de Hilo para Marinera", "1.jpg", "JOYERIA_ACCESORIO"),
    ("Sombrero de Concurso para Marinera", "1.jpg", "JOYERIA_ACCESORIO"),
    ("Sombrero de Ensayo para Marinera", "1.jpg", "JOYERIA_ACCESORIO"),
    ("Sombrero de Mujer para Marinera", "1.jpg", "JOYERIA_ACCESORIO"),
    ("Tocado Látex con Pedrería para Marinera", "1.jpg", "JOYERIA_ACCESORIO"),
    ("Manto de Pava bordado", "1.jpg", "JOYERIA_ACCESORIO"),
    ("Pardos de Hilo", "1.jpg", "JOYERIA_ACCESORIO")
]

passed = 0
for idx, (folder, fname, expected) in enumerate(test_cases, start=1):
    _, modo = select_prompt_for_category(folder, fname)
    is_ok = (modo == expected)
    if is_ok: passed += 1
    status = "✅ OK" if is_ok else "❌ ERROR"
    print(f"[{idx:02d}/25] {status} | '{folder[:45]}' -> {modo} (Esperado: {expected})")

print(f"\nResultado Suite: {passed}/25 casos superados con éxito ({round(passed/25*100, 1)}%)")
