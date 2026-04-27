# Sistema de Recomendación de Carreras Simplificado
# Autor: Sistema de Recomendación Universitaria
# Descripción: Implementación ligera sin dependencias de scikit-learn

# Importación de librerías básicas
import json
import numpy as np

class SimpleCareerRecommender:
    """
    Clase para recomendación de carreras usando similitud coseno sin MLP.
    
    Esta versión simplificada no requiere scikit-learn y utiliza cálculo de
    similitud coseno para comparar perfiles de estudiantes con carreras.
    
    Atributos:
        career_data: Diccionario con carreras y perfiles RIASEC
        university_data: Diccionario con universidades bolivianas
    """
    def __init__(self):
        """
        Inicializa el recomendador sin dependencias externas.
        
        Carga las bases de datos de carreras y universidades.
        Esta versión no requiere entrenamiento ni modelos complejos.
        """
        self.career_data = self._load_career_data()
        self.university_data = self._load_university_data()
        
    def _load_career_data(self):
        """
        Carga la base de datos de carreras con perfiles RIASEC.
        
        Define las 20 carreras más comunes en Bolivia con sus perfiles
        RIASEC y descripciones detalladas.
        
        Returns:
            dict: Diccionario con carreras, perfiles RIASEC y descripciones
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
        
        Define las principales instituciones educativas del país con
        información de ubicación, tipo y carreras ofrecidas.
        
        Returns:
            dict: Diccionario con información de universidades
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
        vector de características de 9 dimensiones sin normalización.
        
        El vector resultante contiene:
        - 3 dimensiones de inteligencia emocional (TMMS24)
        - 6 dimensiones de intereses vocacionales (RIASEC)
        
        Args:
            test_results (list): Lista de diccionarios con resultados de tests
            
        Returns:
            list: Vector de 9 características [emocional(3) + RIASEC(6)]
        """
        # Initialize with neutral values
        emotional_features = [50, 50, 50]  # attention, clarity, repair
        riasec_features = [50, 50, 50, 50, 50, 50]  # R, I, A, S, E, C
        
        for result in test_results:
            json_completo = json.loads(result.get('json_completo', '{}'))
            test_type = json_completo.get('test', '')
            
            if test_type == 'TMMS24':
                # TMMS24: Atención, Claridad, Reparación
                dimensiones = json_completo.get('dimensiones', {})
                emotional_features[0] = dimensiones.get('ATENCION', {}).get('puntuacion_directa', 50)
                emotional_features[1] = dimensiones.get('CLARIDAD', {}).get('puntuacion_directa', 50)
                emotional_features[2] = dimensiones.get('REPARACION', {}).get('puntuacion_directa', 50)
                
            elif test_type == 'HSPQ':
                # HSPQ: Convert response patterns to RIASEC
                conteo_respuestas = json_completo.get('conteo_respuestas', {})
                total = sum(conteo_respuestas.values())
                if total > 0:
                    # Map A,B,C responses to RIASEC (Artistic, Conventional, Social)
                    riasec_features[2] = (conteo_respuestas.get('A', 0) / total) * 100  # Artistic
                    riasec_features[5] = (conteo_respuestas.get('B', 0) / total) * 100  # Conventional
                    riasec_features[3] = (conteo_respuestas.get('C', 0) / total) * 100  # Social
                
            elif test_type == 'IPPJ':
                # IPPJ: RIASEC vocational interests
                dimensiones = json_completo.get('dimensiones', [])
                for dimension in dimensiones:
                    codigo = dimension.get('codigo', '')
                    porcentaje = dimension.get('porcentaje', 50)
                    
                    riasec_map = {'R': 0, 'I': 1, 'A': 2, 'S': 3, 'E': 4, 'C': 5}
                    if codigo in riasec_map:
                        riasec_features[riasec_map[codigo]] = porcentaje
        
        # Combine all features
        return emotional_features + riasec_features
    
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
        # Extract RIASEC features (indices 3-8)
        student_riasec = features[3:9]
        
        # Create career profile vector
        career_scores = [50] * 6  # Default neutral scores
        riasec_codes = {'R': 0, 'I': 1, 'A': 2, 'S': 3, 'E': 4, 'C': 5}
        
        # Set high scores for career's primary RIASEC codes
        for i, code in enumerate(career_riasec.split('-')):
            if code in riasec_codes:
                career_scores[riasec_codes[code]] = 85  # High score for primary codes
        
        # Calculate cosine similarity
        dot_product = sum(a * b for a, b in zip(student_riasec, career_scores))
        norm_student = np.sqrt(sum(a * a for a in student_riasec))
        norm_career = np.sqrt(sum(a * a for a in career_scores))
        
        if norm_student == 0 or norm_career == 0:
            return 0
        
        similarity = dot_product / (norm_student * norm_career)
        return max(0, similarity * 100)  # Ensure non-negative
    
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
        features = self.extract_features_from_test_results(test_results)
        
        career_scores = []
        for career, data in self.career_data.items():
            score = self.calculate_career_match(features, data['riasec'])
            career_scores.append({
                'career': career,
                'score': score,
                'description': data['description'],
                'riasec': data['riasec']
            })
        
        # Sort by score and return top k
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
        career_recommendations = self.recommend_careers(test_results)
        university_recommendations = self.recommend_universities(career_recommendations)
        
        return {
            'career_recommendations': career_recommendations,
            'university_recommendations': university_recommendations,
            'profile_summary': self._generate_profile_summary(test_results)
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
        features = self.extract_features_from_test_results(test_results)
        
        summary = {
            'emotional_intelligence': {
                'attention': features[0],
                'clarity': features[1],
                'repair': features[2]
            },
            'vocational_interests': {
                'realistic': features[3],
                'investigative': features[4],
                'artistic': features[5],
                'social': features[6],
                'enterprising': features[7],
                'conventional': features[8]
            }
        }
        
        return summary

# Función principal para usar el recomendador
def main():
    """
    Función principal que demuestra el uso del recomendador con datos de ejemplo.
    
    Crea resultados de tests de muestra y genera un reporte completo de recomendaciones.
    
    Esta función sirve como:
    - Ejemplo de uso de la clase SimpleCareerRecommender
    - Prueba de funcionamiento del sistema sin dependencias
    - Validación de formatos de entrada/salida
    """
    # Datos de ejemplo basados en el SQL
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
    
    recommender = SimpleCareerRecommender()
    report = recommender.generate_report(sample_test_results)
    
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

if __name__ == "__main__":
    main()