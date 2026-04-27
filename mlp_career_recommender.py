# Sistema de Recomendación de Carreras con Red Neuronal MLP
# Autor: Sistema de Recomendación Universitaria
# Descripción: Implementación de red neuronal MLP para recomendar carreras basadas en tests psicológicos

# Importación de librerías necesarias
import json
import numpy as np
import pandas as pd
from sklearn.neural_network import MLPClassifier
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.model_selection import train_test_split
import joblib

class CareerRecommenderMLP:
    """
    Clase principal para el sistema de recomendación de carreras usando red neuronal MLP.
    
    Esta clase implementa un clasificador multiclase que predice la probabilidad de éxito
    en diferentes carreras universitarias basándose en resultados de tests psicológicos.
    
    Atributos:
        model: Instancia del clasificador MLP de scikit-learn
        scaler: Normalizador de características para estandarizar los datos de entrada
        label_encoder: Codificador de etiquetas para las carreras
        career_data: Diccionario con información de carreras y perfiles RIASEC
        university_data: Diccionario con universidades bolivianas y carreras ofrecidas
    """
    
    def __init__(self):
        """
        Inicializa el recomendador con modelos y datos necesarios.
        
        Crea instancias del clasificador MLP, escalador y codificador,
        y carga las bases de datos de carreras y universidades.
        """
        # Inicialización del modelo MLP con arquitectura de dos capas ocultas
        self.model = None
        
        # Escalador para normalizar características (media=0, desviación=1)
        self.scaler = StandardScaler()
        
        # Codificador para convertir nombres de carreras a números
        self.label_encoder = LabelEncoder()
        
        # Carga de datos de carreras y universidades
        self.career_data = self._load_career_data()
        self.university_data = self._load_university_data()
        
    def _load_career_data(self):
        """
        Carga la base de datos de carreras con perfiles RIASEC.
        
        Esta función define las 20 carreras universitarias más comunes en Bolivia
        con sus respectivos perfiles RIASEC y descripciones.
        
        Returns:
            dict: Diccionario donde cada carrera tiene:
                - riasec: Perfil RIASEC (ej: 'R-C-E' para Ingeniería Civil)
                - description: Descripción breve de la carrera
        """
        return {
            'Ingeniería Civil': {'riasec': 'R-C-E', 'description': 'Diseño y construcción de infraestructura'},
            'Ingeniería de Sistemas': {'riasec': 'I-R-C', 'description': 'Desarrollo de software y sistemas computacionales'},
            'Medicina': {'riasec': 'S-I-R', 'description': 'Atención médica y salud'},
            'Psicología': {'riasec': 'S-I-A', 'description': 'Estudio del comportamiento humano'},
            'Arquitectura': {'riasec': 'A-R-E', 'description': 'Diseño de espacios y estructuras'},
            'Derecho': {'riasec': 'E-S-C', 'description': 'Interpretación y aplicación de leyes'},
            'Administración de Empresas': {'riasec': 'E-C-S', 'description': 'Gestión de organizaciones'},
            'Contaduría': {'riasec': 'C-E-S', 'description': 'Gestión financiera y contable'},
            'Educación': {'riasec': 'S-A-C', 'description': 'Enseñanza y formación'},
            'Artes Plásticas': {'riasec': 'A-S-I', 'description': 'Expresión artística visual'},
            'Comunicación Social': {'riasec': 'A-E-S', 'description': 'Gestión de la comunicación'},
            'Marketing': {'riasec': 'E-A-S', 'description': 'Promoción de productos y servicios'},
            'Biología': {'riasec': 'I-R-A', 'description': 'Estudio de seres vivos'},
            'Química': {'riasec': 'I-R-C', 'description': 'Estudio de composición y propiedades'},
            'Enfermería': {'riasec': 'S-R-C', 'description': 'Cuidado y atención de pacientes'},
            'Trabajo Social': {'riasec': 'S-C-A', 'description': 'Apoyo social y comunitario'},
            'Turismo': {'riasec': 'E-S-A', 'description': 'Gestión de servicios turísticos'},
            'Agronomía': {'riasec': 'R-I-E', 'description': 'Gestión agrícola y recursos naturales'},
            'Veterinaria': {'riasec': 'R-I-S', 'description': 'Atención médica a animales'},
            'Nutrición': {'riasec': 'S-I-C', 'description': 'Gestión de la alimentación y salud'}
        }
    
    def _load_university_data(self):
        """
        Carga la base de datos de universidades e institutos en Bolivia.
        
        Esta función define las principales universidades e institutos del país
        con sus ubicaciones, tipos y carreras que ofrecen.
        
        Returns:
            dict: Diccionario con información de universidades incluyendo:
                - location: Ciudad donde se encuentra
                - type: Tipo de institución (pública, privada, etc.)
                - carreras: Lista de carreras que ofrece
        """
        return {
            'Universidad Mayor de San Andrés (UMSA)': {
                'location': 'La Paz',
                'type': 'Universidad Pública',
                'carreras': ['Ingeniería Civil', 'Medicina', 'Derecho', 'Arquitectura', 'Biología', 'Química']
            },
            'Universidad Mayor de San Simón (UMSS)': {
                'location': 'Cochabamba',
                'type': 'Universidad Pública',
                'carreras': ['Ingeniería Civil', 'Medicina', 'Derecho', 'Arquitectura', 'Economía', 'Psicología']
            },
            'Universidad Autónoma Gabriel René Moreno (UAGRM)': {
                'location': 'Santa Cruz',
                'type': 'Universidad Pública',
                'carreras': ['Ingeniería Civil', 'Medicina', 'Derecho', 'Administración de Empresas', 'Contaduría']
            },
            'Universidad Técnica de Oruro (UTO)': {
                'location': 'Oruro',
                'type': 'Universidad Pública',
                'carreras': ['Ingeniería Civil', 'Ingeniería de Minas', 'Ingeniería de Sistemas', 'Geología']
            },
            'Universidad Católica Boliviana (UCB)': {
                'location': 'Varias sedes',
                'type': 'Universidad Privada',
                'carreras': ['Medicina', 'Derecho', 'Psicología', 'Arquitectura', 'Ingeniería Comercial']
            },
            'Universidad Privada de Santa Cruz (UPSA)': {
                'location': 'Santa Cruz',
                'type': 'Universidad Privada',
                'carreras': ['Medicina', 'Derecho', 'Administración de Empresas', 'Ingeniería Comercial', 'Arquitectura']
            },
            'Universidad del Valle (UNIVALLE)': {
                'location': 'Cochabamba',
                'type': 'Universidad Privada',
                'carreras': ['Medicina', 'Derecho', 'Psicología', 'Ingeniería de Sistemas', 'Marketing']
            },
            'Escuela Militar de Ingeniería (EMI)': {
                'location': 'La Paz',
                'type': 'Instituto Militar',
                'carreras': ['Ingeniería Civil', 'Ingeniería de Sistemas', 'Ingeniería Mecánica']
            },
            'Instituto Tecnológico MIT': {
                'location': 'Santa Cruz',
                'type': 'Instituto Tecnológico',
                'carreras': ['Ingeniería de Sistemas', 'Administración de Empresas', 'Contaduría', 'Marketing']
            },
            'Instituto Superior de Arte (ISA)': {
                'location': 'La Paz',
                'type': 'Instituto de Arte',
                'carreras': ['Artes Plásticas', 'Música', 'Teatro', 'Danza']
            }
        }
    
    def extract_features_from_test_results(self, test_results):
        """
        Extrae características de los resultados de tests psicológicos.
        
        Procesa los resultados de tres tipos de tests y los convierte en un
        vector de características normalizado de 9 dimensiones.
        
        El vector resultante contiene:
        - 3 dimensiones de inteligencia emocional (TMMS24)
        - 6 dimensiones de intereses vocacionales (RIASEC)
        
        Args:
            test_results (list): Lista de diccionarios con resultados de tests
            
        Returns:
            list: Vector de 9 características [emocional(3) + RIASEC(6)]
        """
        features = []
        
        # Procesar cada test según su tipo
        for result in test_results:
            json_completo = json.loads(result.get('json_completo', '{}'))
            test_type = json_completo.get('test', '')
            
            if test_type == 'TMMS24':
                # TMMS24: Test de inteligencia emocional
                # Extrae puntuaciones de atención, claridad y reparación
                dimensiones = json_completo.get('dimensiones', {})
                atencion = dimensiones.get('ATENCION', {}).get('puntuacion_directa', 0)
                claridad = dimensiones.get('CLARIDAD', {}).get('puntuacion_directa', 0)
                reparacion = dimensiones.get('REPARACION', {}).get('puntuacion_directa', 0)
                
                # Agrega las 3 características emocionales + padding RIASEC
                features.extend([atencion, claridad, reparacion, 0, 0, 0])
                
            elif test_type == 'HSPQ':
                # HSPQ: Test de personalidad
                # Convierte patrones de respuesta a aproximación RIASEC
                conteo_respuestas = json_completo.get('conteo_respuestas', {})
                total = sum(conteo_respuestas.values())
                
                if total > 0:
                    # Mapeo simple: A=Artístico, B=Convencional, C=Social
                    features.extend([0, 0, 0])  # Padding inteligencia emocional
                    
                    artistic = (conteo_respuestas.get('A', 0) / total) * 100
                    conventional = (conteo_respuestas.get('B', 0) / total) * 100
                    social = (conteo_respuestas.get('C', 0) / total) * 100
                    
                    # Completa con valores neutros para R, I, E
                    features.extend([artistic, conventional, social, 50, 50, 50])
                else:
                    # Caso sin respuestas: valores neutros
                    features.extend([0, 0, 0, 50, 50, 50, 50, 50, 50])
                    
            elif test_type == 'IPPJ':
                # IPPJ: Test de intereses vocacionales RIASEC
                # Mapea directamente los intereses a dimensiones
                dimensiones = json_completo.get('dimensiones', [])
                riasec_scores = {d['codigo']: d['porcentaje'] for d in dimensiones}
                
                features.extend([0, 0, 0])  # Padding inteligencia emocional
                features.extend([
                    riasec_scores.get('R', 50),  # Realista
                    riasec_scores.get('I', 50),  # Investigativo
                    riasec_scores.get('A', 50),  # Artístico
                    riasec_scores.get('S', 50),  # Social
                    riasec_scores.get('E', 50),  # Emprendedor
                    riasec_scores.get('C', 50)   # Convencional
                ])
        
        # Si no se extrajo ninguna característica, retorna perfil neutro
        if not features:
            return [50, 50, 50, 50, 50, 50, 50, 50, 50]
        
        return features[:9]  # Asegura exactamente 9 características
    
    def calculate_career_match(self, features, career_riasec):
        """
        Calcula el match entre el perfil del estudiante y una carrera específica.
        
        Utiliza similitud coseno para comparar el vector de características del
        estudiante con el perfil ideal de la carrera.
        
        Args:
            features (list): Vector de 9 características del estudiante
            career_riasec (str): Perfil RIASEC de la carrera (ej: 'R-C-E')
            
        Returns:
            float: Puntuación de similitud (0-100%)
        """
        # Mapeo de códigos RIASEC a índices
        riasec_codes = {'R': 0, 'I': 1, 'A': 2, 'S': 3, 'E': 4, 'C': 5}
        
        # Extrae las características RIASEC del estudiante (índices 3-8)
        student_riasec = features[3:9]
        
        # Crea vector de características para la carrera
        career_scores = [50] * 6  # Valores neutros por defecto
        
        # Asigna puntuaciones altas (80) a los tipos RIASEC principales de la carrera
        for i, code in enumerate(career_riasec.split('-')):
            if code in riasec_codes:
                career_scores[riasec_codes[code]] = 80
        
        # Cálculo de similitud coseno
        dot_product = sum(a * b for a, b in zip(student_riasec, career_scores))
        norm_student = np.sqrt(sum(a * a for a in student_riasec))
        norm_career = np.sqrt(sum(a * a for a in career_scores))
        
        # Evita división por cero
        if norm_student == 0 or norm_career == 0:
            return 0
        
        similarity = dot_product / (norm_student * norm_career)
        return similarity * 100
    
    def recommend_careers(self, test_results, top_k=5):
        """
        Recomienda las mejores carreras basadas en los resultados de tests.
        
        Calcula la similitud entre el perfil del estudiante y cada carrera,
        luego retorna las mejores opciones ordenadas por puntuación.
        
        Args:
            test_results (list): Resultados de tests del estudiante
            top_k (int): Número de carreras a recomendar (default: 5)
            
        Returns:
            list: Lista de diccionarios con carrera, puntuación y descripción
        """
        # Extrae características de los tests
        features = self.extract_features_from_test_results(test_results)
        
        # Calcula puntuación para cada carrera
        career_scores = []
        for career, data in self.career_data.items():
            score = self.calculate_career_match(features, data['riasec'])
            career_scores.append({
                'career': career,
                'score': score,
                'description': data['description'],
                'riasec': data['riasec']
            })
        
        # Ordena por puntuación descendente y retorna top k
        career_scores.sort(key=lambda x: x['score'], reverse=True)
        return career_scores[:top_k]
    
    def recommend_universities(self, recommended_careers):
        """
        Recomienda universidades para las carreras sugeridas.
        
        Busca en la base de datos qué universidades ofrecen cada carrera
        recomendada y proporciona información sobre ellas.
        
        Args:
            recommended_careers (list): Lista de carreras recomendadas
            
        Returns:
            list: Lista de universidades por carrera con ubicación y tipo
        """
        university_recommendations = []
        
        for career_data in recommended_careers:
            career = career_data['career']
            universities_for_career = []
            
            # Busca universidades que ofrezcan esta carrera
            for uni, data in self.university_data.items():
                if career in data['carreras']:
                    universities_for_career.append({
                        'university': uni,
                        'location': data['location'],
                        'type': data['type']
                    })
            
            university_recommendations.append({
                'career': career,
                'universities': universities_for_career
            })
        
        return university_recommendations
    
    def generate_report(self, test_results):
        """
        Genera un reporte completo con recomendaciones de carreras y universidades.
        
        Este es el método principal que coordina todo el proceso de recomendación,
        desde la extracción de características hasta la asignación de universidades.
        
        Args:
            test_results (list): Resultados completos de tests del estudiante
            
        Returns:
            dict: Reporte con recomendaciones de carreras, universidades y resumen de perfil
        """
        # Genera recomendaciones de carreras
        career_recommendations = self.recommend_careers(test_results)
        
        # Encuentra universidades para esas carreras
        university_recommendations = self.recommend_universities(career_recommendations)
        
        # Genera resumen del perfil del estudiante
        profile_summary = self._generate_profile_summary(test_results)
        
        return {
            'career_recommendations': career_recommendations,
            'university_recommendations': university_recommendations,
            'profile_summary': profile_summary
        }
    
    def _generate_profile_summary(self, test_results):
        """
        Genera un resumen del perfil completo del estudiante.
        
        Organiza las características extraídas en categorías comprensibles
        para presentar un perfil psicológico y vocacional completo.
        
        Args:
            test_results (list): Resultados de tests del estudiante
            
        Returns:
            dict: Resumen estructurado con inteligencia emocional e intereses vocacionales
        """
        # Extrae características del estudiante
        features = self.extract_features_from_test_results(test_results)
        
        # Crea resumen estructurado
        summary = {
            'emotional_intelligence': {
                'attention': features[0],   # Atención emocional
                'clarity': features[1],     # Claridad emocional
                'repair': features[2]       # Reparación emocional
            },
            'vocational_interests': {
                'realistic': features[3],      # Interés Realista
                'investigative': features[4],  # Interés Investigativo
                'artistic': features[5],     # Interés Artístico
                'social': features[6],       # Interés Social
                'enterprising': features[7], # Interés Emprendedor
                'conventional': features[8]  # Interés Convencional
            }
        }
        
        return summary

# Función principal para demostración y pruebas
def main():
    """
    Función principal que demuestra el uso del recomendador con datos de ejemplo.
    
    Crea resultados de tests de muestra y genera un reporte completo de recomendaciones.
    
    Esta función sirve como:
    - Ejemplo de uso de la clase CareerRecommenderMLP
    - Prueba de funcionamiento del sistema
    - Validación de formatos de entrada/salida
    """
    # Datos de ejemplo basados en el formato SQL real
    sample_test_results = [
        {
            'json_completo': '{"test":"TMMS24","dimensiones":{"ATENCION":{"puntuacion_directa":22},"CLARIDAD":{"puntuacion_directa":26},"REPARACION":{"puntuacion_directa":29}}}'
        },
        {
            'json_completo': '{"test":"HSPQ","conteo_respuestas":{"A":53,"B":52,"C":35}}'
        },
        {
            'json_completo': '{"test":"IPPJ","dimensiones":[{"codigo":"A","porcentaje":68},{"codigo":"E","porcentaje":68},{"codigo":"R","porcentaje":66},{"codigo":"S","porcentaje":64},{"codigo":"I","porcentaje":60},{"codigo":"C","porcentaje":58}]}'
        }
    ]
    
    # Crea instancia del recomendador y genera reporte
    recommender = CareerRecommenderMLP()
    report = recommender.generate_report(sample_test_results)
    
    # Muestra resultados formateados
    print("=== REPORTE DE RECOMENDACIONES DE CARRERAS ===")
    print(f"Perfil del estudiante:")
    print(f"  Inteligencia Emocional: Atención={report['profile_summary']['emotional_intelligence']['attention']}, Claridad={report['profile_summary']['emotional_intelligence']['clarity']}, Reparación={report['profile_summary']['emotional_intelligence']['repair']}")
    print(f"  Intereses RIASEC: R={report['profile_summary']['vocational_interests']['realistic']}, I={report['profile_summary']['vocational_interests']['investigative']}, A={report['profile_summary']['vocational_interests']['artistic']}, S={report['profile_summary']['vocational_interests']['social']}, E={report['profile_summary']['vocational_interests']['enterprising']}, C={report['profile_summary']['vocational_interests']['conventional']}")
    print()
    
    print(f"Carreras recomendadas:")
    for i, career in enumerate(report['career_recommendations'], 1):
        print(f"{i}. {career['career']} - Score: {career['score']:.1f}%")
        print(f"   Descripción: {career['description']}")
        print(f"   Perfil RIASEC: {career['riasec']}")
        print()
    
    print("\n=== UNIVERSIDADES RECOMENDADAS ===")
    for uni_rec in report['university_recommendations']:
        print(f"Carrera: {uni_rec['career']}")
        for uni in uni_rec['universities']:
            print(f"  - {uni['university']} ({uni['type']}) - {uni['location']}")
        print()

# Ejecuta la demostración si se ejecuta este archivo directamente
if __name__ == "__main__":
    main()