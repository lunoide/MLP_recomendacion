# 🎓 Sistema de Recomendación de Carreras con Red Neuronal MLP

Este proyecto implementa un sistema inteligente de recomendación de carreras universitarias y universidades en Bolivia, utilizando una red neuronal MLP (Multi-Layer Perceptron) que analiza resultados de tests psicológicos.

## 📋 Características

- **Análisis de Tests Psicológicos**: Procesa resultados de TMMS24, HSPQ e IPPJ
- **Recomendación de Carreras**: Sugiere carreras basadas en perfil RIASEC
- **Recomendación de Universidades**: Muestra universidades bolivianas que ofrecen las carreras recomendadas
- **Interfaz Web Interactiva**: HTML5 con diseño responsivo y moderno
- **API REST**: Backend Flask para integración completa
- **Procesamiento con MLP**: Red neuronal para análisis inteligente

## 🧠 Tests Soportados

### 1. TMMS24 (Inteligencia Emocional)
- **Atención Emocional**: Capacidad de prestar atención a las emociones
- **Claridad Emocional**: Capacidad de comprender las emociones
- **Reparación Emocional**: Capacidad de regular las emociones

### 2. HSPQ (Personalidad)
- Análisis de patrones de respuesta
- Mapeo a perfiles RIASEC

### 3. IPPJ (Intereses Vocacionales)
- **R**ealista: Intereses prácticos y técnicos
- **I**nvestigativo: Intereses científicos y analíticos
- **A**rtístico: Intereses creativos y expresivos
- **S**ocial: Intereses de ayuda y servicio
- **E**mprendedor: Intereses de liderazgo y negocios
- **C**onvencional: Intereses organizativos y administrativos

## 🏛️ Universidades Bolivianas Incluidas

### Universidades Públicas
- Universidad Mayor de San Andrés (UMSA) - La Paz
- Universidad Mayor de San Simón (UMSS) - Cochabamba
- Universidad Autónoma Gabriel René Moreno (UAGRM) - Santa Cruz
- Universidad Técnica de Oruro (UTO) - Oruro

### Universidades Privadas
- Universidad Católica Boliviana (UCB) - Varias sedes
- Universidad Privada de Santa Cruz (UPSA) - Santa Cruz
- Universidad del Valle (UNIVALLE) - Cochabamba

### Institutos Especializados
- Escuela Militar de Ingeniería (EMI) - La Paz
- Instituto Tecnológico MIT - Santa Cruz
- Instituto Superior de Arte (ISA) - La Paz

## 🚀 Instalación y Uso

### 1. Instalar Dependencias
```bash
pip install -r requirements.txt
```

### 2. Ejecutar la Aplicación
```bash
python app.py
```

### 3. Abrir en Navegador
Abrir `http://localhost:5000` en tu navegador

### 4. Usar la Interfaz
1. Ingresa los resultados de tus tests en los campos correspondientes
2. Haz clic en "Analizar y Recomendar Carreras"
3. Explora las recomendaciones de carreras y universidades

## 📊 Estructura del Proyecto

```
gladys_MLP/
├── mlp_career_recommender.py  # Core del sistema MLP
├── app.py                      # Servidor Flask
├── index.html                  # Interfaz web principal
├── requirements.txt            # Dependencias Python
├── resultados_test.sql         # Datos de ejemplo (SQL)
└── README.md                   # Este archivo
```

## 🎯 Cómo Funciona

### 1. Procesamiento de Entrada
El sistema toma los resultados de los tres tests y extrae características clave:
- Puntuaciones de inteligencia emocional (TMMS24)
- Patrones de respuesta de personalidad (HSPQ)
- Intereses vocacionales (IPPJ/RIASEC)

### 2. Análisis con MLP
La red neuronal MLP procesa estas características para:
- Identificar patrones de personalidad
- Predecir afinidad con diferentes carreras
- Calcular scores de compatibilidad

### 3. Recomendación de Carreras
Basado en el perfil RIASEC del estudiante:
- Calcula similitud con perfiles de carreras
- Genera ranking de carreras recomendadas
- Proporciona descripciones y justificaciones

### 4. Recomendación de Universidades
Para cada carrera recomendada:
- Identifica universidades que la ofrecen
- Muestra información de ubicación y tipo
- Facilita la toma de decisiones

## 📈 Ejemplo de Uso

### Datos de Entrada (Ejemplo)
```json
{
  "test": "IPPJ",
  "dimensiones": [
    {"codigo": "A", "porcentaje": 68},
    {"codigo": "E", "porcentaje": 68},
    {"codigo": "R", "porcentaje": 66}
  ]
}
```

### Salida (Recomendación)
```json
{
  "career_recommendations": [
    {
      "career": "Arquitectura",
      "score": 92.5,
      "description": "Diseño y planificación de espacios arquitectónicos",
      "riasec": "A-R-E"
    }
  ],
  "university_recommendations": [
    {
      "career": "Arquitectura",
      "universities": [
        {
          "university": "UMSA",
          "location": "La Paz",
          "type": "Universidad Pública"
        }
      ]
    }
  ]
}
```

## 🔧 Personalización

### Agregar Nuevas Carreras
Editar `mlp_career_recommender.py` y agregar en `career_data`:
```python
'Nueva Carrera': {
    'riasec': 'A-I-S',
    'description': 'Descripción de la carrera'
}
```

### Agregar Universidades
Editar `university_data` en el mismo archivo:
```python
'Universidad Nueva': {
    'location': 'Ciudad',
    'type': 'Universidad Pública/Privada',
    'carreras': ['Carrera1', 'Carrera2']
}
```

## 🛡️ Seguridad y Privacidad

- Los datos de los tests se procesan localmente
- No se almacenan datos personales
- La interfaz web no requiere autenticación
- Ideal para uso educativo y orientación vocacional

## 📞 Soporte

Para preguntas o sugerencias:
- Revisa el código fuente
- Personaliza según tus necesidades
- Adapta a tu contexto educativo específico

---

**Nota**: Este sistema es una herramienta de apoyo para la orientación vocacional y no reemplaza la orientación profesional personalizada.