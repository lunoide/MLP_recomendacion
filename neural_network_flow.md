# Flujo de la Red Neuronal MLP para Recomendación de Carreras

## Arquitectura General del Sistema

```mermaid
graph TD
    A[Tests Psicológicos] --> B[Extracción de Características]
    B --> C[Vector de 9 Dimensiones]
    C --> D{Opción de Procesamiento}
    D -->|MLP| E[Red Neuronal MLP]
    D -->|Similitud| F[Coseno Similitud]
    E --> G[Probabilidades por Carrera]
    F --> H[Puntuaciones de Similitud]
    G --> I[Top 5 Carreras]
    H --> I
    I --> J[Universidades Disponibles]
    J --> K[Reporte Final]
```

## Arquitectura de la Red Neuronal MLP

### Capas de la Red

1. **Capa de Entrada**: 9 neuronas
   - 3 características de inteligencia emocional (TMMS24)
   - 6 características RIASEC (IPPJ/HSPQ)

2. **Capas Ocultas**: 
   - Primera capa oculta: 64 neuronas con activación ReLU
   - Segunda capa oculta: 32 neuronas con activación ReLU
   - Dropout: 0.2 para prevención de sobreajuste

3. **Capa de Salida**: 20 neuronas con activación Softmax
   - Cada neurona representa una carrera universitaria
   - Softmax convierte salidas en probabilidades (0-1)

### Proceso de Entrenamiento

```
Entrada (9D) → Dense(64, ReLU) → Dense(32, ReLU) → Dropout(0.2) → Dense(20, Softmax)
```

### Funciones de Activación

- **ReLU (Rectified Linear Unit)**: `f(x) = max(0, x)`
  - Introduce no linealidad
  - Previene problema de desvanecimiento del gradiente
  - Computacionalmente eficiente

- **Softmax**: `σ(z)ᵢ = e^(zᵢ) / Σⱼe^(zⱼ)`
  - Convierte salidas en distribución de probabilidad
  - Garantiza que Σ(probabilidades) = 1
  - Ideal para clasificación multiclase

## Flujo de Datos Detallado

### 1. Extracción de Características

```python
# TMMS24 (Inteligencia Emocional)
features = [
    atencion,      # 0-100
    claridad,      # 0-100  
    reparacion,    # 0-100
    
    # RIASEC (Intereses Vocacionales)
    realistic,     # 0-100
    investigative,   # 0-100
    artistic,       # 0-100
    social,         # 0-100
    enterprising,   # 0-100
    conventional    # 0-100
]
```

### 2. Normalización

- **StandardScaler**: Resta media y divide por desviación estándar
- **LabelEncoder**: Convierte etiquetas de carreras a números enteros
- Resultado: Datos con media ≈ 0 y desviación estándar ≈ 1

### 3. Propagación Hacia Adelante

```
X_normalized → W₁·X + b₁ → ReLU → W₂·H₁ + b₂ → ReLU → W₃·H₂ + b₃ → Softmax → Probabilidades
```

### 4. Cálculo de Pérdida

- **Función de Pérdida**: Cross-Entropy
- **Fórmula**: `L = -Σ yᵢ·log(pᵢ)`
- Donde yᵢ es la etiqueta verdadera y pᵢ es la probabilidad predicha

### 5. Optimización

- **Algoritmo**: Adam (Adaptive Moment Estimation)
- **Tasa de Aprendizaje**: 0.001
- **Momentum**: β₁=0.9, β₂=0.999

## Alternativa: Similitud de Coseno

Cuando no se usa MLP, el sistema calcula similitud coseno:

```python
def cosine_similarity(student_profile, career_profile):
    dot_product = Σ(aᵢ × bᵢ)
    norm_a = √(Σaᵢ²)
    norm_b = √(Σbᵢ²)
    return dot_product / (norm_a × norm_b)
```

### Ventajas del MLP vs Similitud de Coseno

**MLP:**
- ✅ Aprende patrones complejos no lineales
- ✅ Puede capturar interacciones entre características
- ✅ Se adapta a datos de entrenamiento
- ❌ Requiere datos etiquetados para entrenar
- ❌ Más complejo de implementar y mantener

**Similitud de Coseno:**
- ✅ Simple y rápida de implementar
- ✅ No requiere entrenamiento
- ✅ Interpretable y transparente
- ❌ Solo captura similitud lineal
- ❌ No aprende de datos históricos

## Proceso de Recomendación

### 1. Input: Tests Psicológicos

- **TMMS24**: Mide inteligencia emocional (3 dimensiones)
- **HSPQ**: Evalúa personalidad (convierte a RIASEC)
- **IPPJ**: Test de intereses vocacionales (6 dimensiones RIASEC)

### 2. Procesamiento

1. Extraer características de cada test
2. Combinar en vector de 9 dimensiones
3. Normalizar valores (0-100 → escalado)
4. Aplicar MLP o similitud coseno
5. Obtener puntuaciones para 20 carreras

### 3. Output: Top 5 Carreras

```json
{
  "career_recommendations": [
    {
      "career": "Ingeniería de Sistemas",
      "score": 92.5,
      "description": "Desarrollo de software y sistemas computacionales",
      "riasec": "I-R-C"
    }
  ]
}
```

## Consideraciones de Implementación

### Prevención de Sobreajuste

- **Dropout**: 20% de neuronas desactivadas aleatoriamente durante entrenamiento
- **Early Stopping**: Detener entrenamiento si validación no mejora
- **Validación Cruzada**: Dividir datos en k-pliegues

### Métricas de Evaluación

- **Exactitud (Accuracy)**: Predicciones correctas / Total
- **Precisión (Precision)**: Verdaderos positivos / (Verdaderos positivos + Falsos positivos)
- **Recall**: Verdaderos positivos / (Verdaderos positivos + Falsos negativos)
- **F1-Score**: Media harmónica de precisión y recall

### Optimización de Hiperparámetros

- **Grid Search**: Probar combinaciones de hiperparámetros
- **Random Search**: Muestrear aleatoriamente del espacio de hiperparámetros
- **Bayesian Optimization**: Usar modelos probabilísticos para encontrar mejores hiperparámetros

## Conclusión

La red neuronal MLP ofrece una solución robusta para la recomendación de carreras universitarias, capturando patrones complejos en los datos psicométricos. La alternativa de similitud coseno proporciona una solución más simple cuando no se dispone de datos de entrenamiento suficientes.