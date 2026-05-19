import csv
import os
from datetime import datetime
from typing import List, Dict, Tuple, Optional

# ========================================================================
# MODELOS DE DATOS (POO - Arquitectura Premium)
# ========================================================================

class Usuario:
    def __init__(self, nombre: str, password: str, rol: str = "paciente"):
        self.nombre = nombre
        self.password = password
        self.rol = rol

class Receta:
    def __init__(self, nombre: str, ingredientes: List[str], elaboracion: str, tiempo: str, macros: dict, imagen: str):
        self.nombre = nombre
        self.ingredientes = ingredientes
        self.elaboracion = elaboracion
        self.tiempo = tiempo
        self.macros = macros
        self.imagen = imagen

class Rutina:
    def __init__(self, nombre: str, tipo: str, ejercicios: List[dict], frecuencia: str, intensidad: str, duracion: str, imagen: str):
        self.nombre = nombre
        self.tipo = tipo 
        self.ejercicios = ejercicios
        self.frecuencia = frecuencia
        self.intensidad = intensidad
        self.duracion = duracion
        self.imagen = imagen

# ========================================================================
# CAPA DE PERSISTENCIA (CSV Robust)
# ========================================================================

class SistemaNutricionPro:
    def __init__(self):
        self.archivo_comidas = "historial_comidas.csv"
        self.archivo_macros = "historial_macros.csv"
        self.archivo_calculos = "historial_calculos.csv"
        self.archivo_agua = "historial_agua.csv"
        self.archivo_consultas = "historial_consultas.csv"

    def registrar_diario(self, usuario: str, tipo: str, datos: dict):
        archivos = {"comida": self.archivo_comidas, "macros": self.archivo_macros, "agua": self.archivo_agua, "consulta": self.archivo_consultas}
        archivo = archivos[tipo]
        headers = ["usuario", "fecha"] + list(datos.keys())
        datos["usuario"] = usuario
        datos["fecha"] = datetime.now().strftime("%Y-%m-%d %H:%M")
        
        existe = os.path.exists(archivo)
        with open(archivo, mode='a', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=headers)
            if not existe: writer.writeheader()
            writer.writerow(datos)

    def obtener_historial(self, usuario: str, tipo: str) -> List[dict]:
        archivos = {"comida": self.archivo_comidas, "macros": self.archivo_macros, "agua": self.archivo_agua, "calculos": self.archivo_calculos, "consulta": self.archivo_consultas}
        archivo = archivos.get(tipo)
        if not archivo or not os.path.exists(archivo): return []
        with open(archivo, mode='r', encoding='utf-8') as f:
            return [row for row in csv.DictReader(f) if row['usuario'] == usuario]

    def guardar_calculo(self, usuario: str, datos: dict):
        headers = ["usuario", "fecha", "peso", "altura", "edad", "actividad", "objetivo", "tmb", "macros", "imc"]
        datos["usuario"] = usuario
        datos["fecha"] = datetime.now().strftime("%Y-%m-%d")
        try:
            p, a = float(datos['peso']), float(datos['altura'])/100
            datos['imc'] = round(p / (a*a), 2)
        except: datos['imc'] = 0
        
        existe = os.path.exists(self.archivo_calculos)
        with open(self.archivo_calculos, mode='a', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=headers)
            if not existe: writer.writeheader()
            writer.writerow(datos)

class SistemaAutenticacion:
    def __init__(self):
        self.archivo = "usuarios_v3.csv"
        self.usuarios: Dict[str, Usuario] = {}
        self._cargar_usuarios()
        if "admin" not in self.usuarios:
            self.registrar_usuario("admin", "admin123", "nutriologo")

    def _cargar_usuarios(self):
        if not os.path.exists(self.archivo): return
        with open(self.archivo, mode='r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                self.usuarios[row['nombre']] = Usuario(row['nombre'], row['password'], row['rol'])

    def registrar_usuario(self, nombre: str, password: str, rol: str = "paciente") -> bool:
        if nombre in self.usuarios: return False
        self.usuarios[nombre] = Usuario(nombre, password, rol)
        existe = os.path.exists(self.archivo)
        with open(self.archivo, mode='a', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=["nombre", "password", "rol"])
            if not existe: writer.writeheader()
            writer.writerow({"nombre": nombre, "password": password, "rol": rol})
        return True

    def autenticar(self, nombre: str, password: str) -> Optional[Usuario]:
        u = self.usuarios.get(nombre)
        return u if u and u.password == password else None

# ========================================================================
# CONTENIDO ELITE (10 RECETAS Y 10 RUTINAS ULTRA-DETALLADAS)
# ========================================================================

def obtener_recetario_pro() -> List[Receta]:
    return [
        Receta(
            "Bowl de Salmón Teriyaki Premium", 
            ["150g Salmón fresco", "1/2 taza Quinoa blanca", "1 taza Brócoli al vapor", "2 cdas Salsa Teriyaki baja en sodio", "1 cdta Semillas de sésamo", "Jengibre rallado", "Ajo en polvo"], 
            "1. Enjuaga la quinoa y ponla a cocer con dos partes de agua por una de grano durante 15 min. 2. Sazona el salmón con ajo y jengibre. 3. Sella el salmón en una sartén antiadherente caliente (4 min por cada lado) hasta que esté dorado. 4. Saltea el brócoli rápidamente para que mantenga su color verde vibrante. 5. Sirve la quinoa como base, coloca el salmón encima y acompaña con el brócoli. 6. Baña con la salsa teriyaki y decora con sésamo.", 
            "30 min", {"cal": 480, "p": 38, "c": 42, "g": 16}, "rec_salmon.jpg"
        ),
        Receta(
            "Ensalada Mediterránea de Lujo", 
            ["1 taza Garbanzos cocidos", "1 Pepino europeo", "100g Tomates Cherry", "50g Queso Feta auténtico", "1/4 Cebolla morada", "Aceitunas Kalamata", "Aceite de Oliva Extra Virgen", "Zumo de Limón"], 
            "1. Lava y corta el pepino en medias lunas y los tomates cherry por la mitad. 2. Pica la cebolla finamente. 3. En un bol grande, combina los garbanzos escurridos con los vegetales picados. 4. Añade las aceitunas enteras o troceadas. 5. Desmorona el queso feta por encima. 6. Aliña con una mezcla de aceite de oliva, limón, sal marina y orégano seco. Mezcla suavemente para no romper el queso.", 
            "15 min", {"cal": 340, "p": 14, "c": 38, "g": 18}, "rec_salad.jpg"
        ),
        Receta(
            "Smoothie Bowl de Antocianinas", 
            ["1 taza Yogur Griego (0% azúcar)", "1/2 taza Arándanos azules", "1/2 taza Frambuesas", "1/2 Plátano maduro", "1 cda Semillas de Chía", "Granola artesanal", "Hojas de menta"], 
            "1. Coloca el yogur, los arándanos, las frambuesas y el plátano en la licuadora. 2. Tritura hasta obtener una textura espesa y homogénea (puedes añadir un chorrito de leche de almendra si está muy espeso). 3. Vierte la mezcla en un bol. 4. Decora creando líneas con la granola, la chía y algunas bayas frescas reservadas. 5. Añade la menta para un toque refrescante.", 
            "10 min", {"cal": 290, "p": 20, "c": 35, "g": 6}, "rec_smoothie.jpg"
        ),
        Receta(
            "Tacos Gourmet de Pavo y Aguacate", 
            ["250g Pechuga de pavo molida", "Hojas grandes de Lechuga Francesa", "1 Aguacate Hass", "Cebolla blanca picada", "Chile serrano (opcional)", "Cilantro fresco", "Sal y Pimienta"], 
            "1. En una sartén con un poco de aceite de coco, cocina el pavo molido hasta que pierda el color rosado. 2. Añade la cebolla y el chile, cocinando hasta que estén tiernos. 3. Sazona con sal y pimienta. 4. Lava y desinfecta bien las hojas de lechuga, úsalas como base para el taco. 5. Rellena cada hoja con el pavo caliente. 6. Cubre con láminas generosas de aguacate y cilantro recién picado.", 
            "20 min", {"cal": 310, "p": 32, "c": 12, "g": 15}, "rec_tacos.jpg"
        ),
        Receta(
            "Zoodles al Pesto de Albahaca", 
            ["2 Calabacines grandes", "1/4 taza Piñones tostados", "1 taza Albahaca fresca", "1 diente de Ajo", "30g Queso Parmesano rallado", "Aceite de Oliva"], 
            "1. Usa un espiralizador para crear los fideos de calabacín. 2. Para el pesto: tritura la albahaca, piñones, ajo, parmesano y aceite de oliva hasta tener una pasta. 3. En una sartén grande, saltea los zoodles por solo 2-3 minutos (no más, para evitar que suelten mucha agua). 4. Apaga el fuego e incorpora el pesto, mezclando bien para que el calor residual lo integre. 5. Sirve con un toque extra de piñones.", 
            "15 min", {"cal": 260, "p": 8, "c": 14, "g": 22}, "rec_pasta.jpg"
        ),
        Receta(
            "Overnight Oats Proteico", 
            ["1/2 taza Avena integral", "1 taza Leche de Coco", "1 medida de Proteína en polvo (Vainilla)", "1/2 Manzana verde picada", "Canela en polvo", "Nueces pecanas"], 
            "1. En un tarro de cristal, mezcla la avena, la leche y la proteína hasta que no haya grumos. 2. Añade la canela y la mitad de la manzana. 3. Cierra el tarro y agítalo con fuerza. 4. Deja reposar en el frigorífico durante al menos 6 horas (idealmente toda la noche). 5. Por la mañana, decora con el resto de la manzana y las nueces troceadas. Es un desayuno perfecto para llevar.", 
            "5 min", {"cal": 320, "p": 25, "c": 38, "g": 10}, "rec_oats.jpg"
        ),
        Receta(
            "Omelette de Claras al Vapor", 
            ["4 Claras de huevo", "1 Huevo entero", "50g Espinacas baby", "50g Champiñones laminados", "1 rodaja de Queso de cabra", "Sal y Pimienta"], 
            "1. Bate las claras con el huevo entero. 2. En una sartén antiadherente con una gota de aceite, saltea los champiñones y las espinacas hasta que reduzcan. 3. Vierte la mezcla de huevo sobre los vegetales. 4. Baja el fuego al mínimo y tapa la sartén para que el omelette se cocine con el vapor. 5. Cuando esté casi cuajado, coloca el queso de cabra en el centro y dobla a la mitad. 6. Cocina 1 min más para fundir el queso.", 
            "12 min", {"cal": 230, "p": 28, "c": 5, "g": 12}, "rec_omelette.jpg"
        ),
        Receta(
            "Tilapia al Papillote Mediterráneo", 
            ["1 Filete de Tilapia grande", "1/2 Limón en rodajas", "8 Espárragos trigueros", "Tomillo fresco", "Diente de ajo laminado", "Aceite de Oliva"], 
            "1. Precalienta el horno a 200°C. 2. Corta un trozo grande de papel para hornear. 3. Coloca una base de espárragos, encima el filete de tilapia y sobre este las rodajas de limón y el ajo. 4. Rocía con aceite de oliva y añade el tomillo. 5. Cierra el papel formando un sobre hermético. 6. Hornea durante 15-18 min. El pescado se cocinará en su propio jugo, quedando extremadamente tierno.", 
            "25 min", {"cal": 250, "p": 32, "c": 6, "g": 10}, "rec_tilapia.jpg"
        ),
        Receta(
            "Bowl de Yogur y Omega-3", 
            ["250g Yogur Griego natural", "4 Nueces de California", "1 cda Semillas de Lino molidas", "1 cda Miel de abeja pura", "1/2 taza Frambuesas"], 
            "1. Coloca el yogur frío en un bol de cerámica. 2. Trocea las nueces con las manos para liberar sus aceites. 3. Espolvorea el lino molido (es mejor molido para absorber sus beneficios). 4. Añade las frambuesas frescas. 5. Finaliza con un hilo de miel por toda la superficie. Mezcla solo ligeramente para disfrutar de las texturas separadas.", 
            "5 min", {"cal": 240, "p": 18, "c": 18, "g": 14}, "rec_yogurt.jpg"
        ),
        Receta(
            "Pechugas Caprese al Pesto", 
            ["2 Pechugas de pollo (150g c/u)", "2 Tomates maduros", "1 bola de Mozzarella fresca", "Pesto de albahaca", "Sal y Pimienta"], 
            "1. Haz 3-4 cortes transversales en cada pechuga sin llegar a la base. 2. Rellena cada corte con una rodaja de tomate y una de mozzarella. 3. Unta el pesto generosamente sobre toda la superficie del pollo. 4. Salpimentar al gusto. 5. Hornea a 200°C durante 25-30 min hasta que el pollo esté bien cocido y el queso gratinado. 6. Acompaña con una ensalada verde ligera.", 
            "35 min", {"cal": 410, "p": 45, "c": 8, "g": 22}, "rec_chicken.jpg"
        )
    ]

def obtener_rutinas_pro() -> List[Rutina]:
    return [
        Rutina(
            "Potencia Total (Gym Elite)", "Gym", 
            [
                {"ej": "Sentadilla con Barra Libre", "s": "4", "r": "12", "n": "Mantener espalda recta y bajar hasta 90 grados"},
                {"ej": "Press de Banca Plano", "s": "4", "r": "10", "n": "Bajar la barra al pecho de forma controlada"},
                {"ej": "Peso Muerto Convencional", "s": "3", "r": "10", "n": "Empujar con las piernas, no tirar con la espalda"},
                {"ej": "Dominadas Pronas", "s": "4", "r": "Fallo", "n": "Llevar la barbilla por encima de la barra"},
                {"ej": "Press Militar con Mancuernas", "s": "3", "r": "12", "n": "Extensión completa de brazos arriba"}
            ], 
            "3 veces por semana", "Alta", "65 min", "rut_gym.jpg"
        ),
        Rutina(
            "Core y Estabilidad (Pilates)", "Pilates", 
            [
                {"ej": "The Hundred (El Cien)", "s": "1", "r": "100 batiros", "n": "Bombeo de brazos rítmico con abdomen contraído"},
                {"ej": "Single Leg Stretch", "s": "3", "r": "16 reps", "n": "Cambiar de pierna manteniendo el torso elevado"},
                {"ej": "Criss-Cross (Oblicuos)", "s": "3", "r": "20 reps", "n": "Llevar codo a rodilla contraria con control"},
                {"ej": "The Saw (La Sierra)", "s": "3", "r": "12 reps", "n": "Rotación de columna desde la base"},
                {"ej": "Swan Dive (Cisne)", "s": "3", "r": "10 reps", "n": "Fortalecimiento de la cadena posterior"}
            ], 
            "3 veces por semana", "Media", "50 min", "rut_pilates.jpg"
        ),
        Rutina(
            "HIIT Quema-Grasa (Cardio)", "Cardio", 
            [
                {"ej": "Sprints de Rodillas Arriba", "s": "10", "r": "30 seg", "n": "Máxima intensidad posible"},
                {"ej": "Burpees Completos", "s": "10", "r": "12 reps", "n": "Incluir salto explosivo al final"},
                {"ej": "Mountain Climbers", "s": "5", "r": "45 seg", "n": "Mantener cuerpo en línea recta"},
                {"ej": "Jumping Jacks", "s": "5", "r": "1 min", "n": "Ritmo constante aeróbico"},
                {"ej": "Plancha de Potencia", "s": "3", "r": "45 seg", "n": "Apriete máximo del core"}
            ], 
            "3 veces por semana", "Muy Alta", "40 min", "rut_hiit.jpg"
        ),
        Rutina(
            "Flexibilidad y Conexión (Yoga)", "Pilates", 
            [
                {"ej": "Saludo al Sol A", "s": "5", "r": "Flujo", "n": "Coordinar movimiento con respiración profunda"},
                {"ej": "Guerrero II (Virabhadrasana II)", "s": "3", "r": "1 min p/l", "n": "Mirada al frente y brazos fuertes"},
                {"ej": "Postura del Árbol (Equilibrio)", "s": "3", "r": "1 min p/l", "n": "Enfoque en un punto fijo"},
                {"ej": "Perro Boca Abajo", "s": "3", "r": "1 min", "n": "Alargar toda la espalda y piernas"},
                {"ej": "Savasana (Relajación)", "s": "1", "r": "5 min", "n": "Quietud total del cuerpo y mente"}
            ], 
            "Diario", "Baja", "45 min", "rut_yoga.jpg"
        ),
        Rutina(
            "Natación de Resistencia", "Cardio", 
            [
                {"ej": "Calentamiento Crol", "s": "1", "r": "200m", "n": "Ritmo suave para soltar músculos"},
                {"ej": "Series de Velocidad Crol", "s": "8", "r": "50m", "n": "Descanso de 20 seg entre series"},
                {"ej": "Patada con Tabla", "s": "4", "r": "100m", "n": "Concentrar el esfuerzo en las piernas"},
                {"ej": "Vuelta a la calma (Pecho)", "s": "1", "r": "200m", "n": "Relajación progresiva"}
            ], 
            "2 veces por semana", "Alta", "50 min", "rut_swim.jpg"
        ),
        Rutina(
            "Abdominales de Acero", "Gym", 
            [
                {"ej": "Crunch en Polea Alta", "s": "4", "r": "20 reps", "n": "Sentir la contracción del recto abdominal"},
                {"ej": "Elevación de Piernas Colgado", "s": "4", "r": "12 reps", "n": "Evitar el balanceo del tronco"},
                {"ej": "Plancha Abdominal Clásica", "s": "3", "r": "1.5 min", "n": "Alinear hombros, cadera y tobillos"},
                {"ej": "Rueda Abdominal", "s": "3", "r": "10 reps", "n": "No arquear la espalda baja en la extensión"},
                {"ej": "Russian Twist con Peso", "s": "4", "r": "30 reps", "n": "Giro completo del torso"}
            ], 
            "3 veces por semana", "Alta", "35 min", "rut_abs.jpg"
        ),
        Rutina(
            "Esculpiendo Espalda", "Gym", 
            [
                {"ej": "Remo con Barra", "s": "4", "r": "10 reps", "n": "Llevar la barra al ombligo"},
                {"ej": "Jalón al Pecho", "s": "4", "r": "12 reps", "n": "Retracción escapular al bajar"},
                {"ej": "Remo con Mancuerna", "s": "3", "r": "12 p/l", "n": "Espalda paralela al suelo"},
                {"ej": "Pull-over con Cuerda", "s": "3", "r": "15 reps", "n": "Sentir el estiramiento del dorsal"},
                {"ej": "Hiperextensiones Lumbar", "s": "3", "r": "15 reps", "n": "Movimiento controlado, no impulsivo"}
            ], 
            "2 veces por semana", "Alta", "60 min", "rut_back.jpg"
        ),
        Rutina(
            "Piernas y Glúteos (Día Pesado)", "Gym", 
            [
                {"ej": "Prensa de Piernas Inclunada", "s": "4", "r": "15 reps", "n": "No bloquear las rodillas arriba"},
                {"ej": "Extensión de Cuádriceps", "s": "4", "r": "20 reps", "n": "Sostener 1 seg la contracción arriba"},
                {"ej": "Curl Femoral Tumbado", "s": "4", "r": "12 reps", "n": "Bajar el peso lentamente"},
                {"ej": "Zancadas con Mancuernas", "s": "3", "r": "20 pasos", "n": "Paso largo para enfocar glúteo"},
                {"ej": "Elevación de Talones (Prensa)", "s": "4", "r": "25 reps", "n": "Máximo rango de movimiento"}
            ], 
            "2 veces por semana", "Alta", "70 min", "rut_legs.jpg"
        ),
        Rutina(
            "Cardio LISS Saludable", "Cardio", 
            [
                {"ej": "Caminata con Inclinación", "s": "1", "r": "45 min", "n": "Mantener ritmo cardiaco zona 2"},
                {"ej": "Bicicleta Estática", "s": "1", "r": "20 min", "n": "Resistencia moderada constante"},
                {"ej": "Elíptica", "s": "1", "r": "15 min", "n": "Movimiento fluido sin impacto"}
            ], 
            "Diario", "Baja", "80 min", "rut_hiit.jpg"
        ),
        Rutina(
            "Recuperación Activa", "Pilates", 
            [
                {"ej": "Estiramiento de Cobra", "s": "3", "r": "1 min", "n": "Abrir el pecho y estirar abdomen"},
                {"ej": "Postura del Niño (Child's)", "s": "3", "r": "2 min", "n": "Relajar espalda baja completamente"},
                {"ej": "Gato-Camello", "s": "3", "r": "15 reps", "n": "Movilizar toda la columna vertebral"},
                {"ej": "Estiramiento de Isquios", "s": "3", "r": "1 min p/l", "n": "Puntillas hacia arriba"},
                {"ej": "Respiración Diafragmática", "s": "1", "r": "5 min", "n": "Oxigenación profunda del sistema"}
            ], 
            "Diario", "Baja", "30 min", "rut_relax.jpg"
        )
    ]

def calcular_macros_pro(p: float, a: float, e: int, g: str, act: str, obj: str) -> dict:
    if g == "Masculino": tmb = (10 * p) + (6.25 * a) - (5 * e) + 5
    else: tmb = (10 * p) + (6.25 * a) - (5 * e) - 161
    fac = {"Sedentario": 1.2, "Moderado": 1.55, "Activo": 1.725}; total = tmb * fac.get(act, 1.2)
    if obj == "Perder peso": total -= 500
    elif obj == "Ganar masa": total += 400
    return {"tmb": round(total, 2), "p": round((total*0.3)/4, 1), "c": round((total*0.4)/4, 1), "g": round((total*0.3)/9, 1)}
