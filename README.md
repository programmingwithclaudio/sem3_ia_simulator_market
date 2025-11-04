# 🧠 **MONETO — Simulador de Mercado Contextual Basado en IA**

## 1. Descripción General del Proyecto

**Moneto** no es solo un generador de opiniones: es un **simulador de mercado contextual**, diseñado para ayudar a **empresas peruanas y latinoamericanas** a predecir la recepción de productos **antes de su lanzamiento**.
Su objetivo es reducir el riesgo comercial y maximizar las oportunidades de éxito mediante **opiniones simuladas realistas**, derivadas de **modelos de lenguaje e inteligencia contextual** adaptados al entorno local.

### 🎯 Propósito

Permitir a las empresas:

* Evaluar la **aceptación potencial** de nuevos productos.
* Simular **escenarios de percepción del mercado**.
* Obtener **insights accionables** antes de invertir en campañas reales.

---

## 2. Arquitectura Funcional

```mermaid
flowchart TD
    %% ==================== INICIO Y DEFINICIÓN ====================
    A[👤 Cliente/Marketero] --> B[Definir Producto y Mercado]
    B --> C{Tipo de Producto}
    C -->|Producto Nuevo| D[Análisis de Innovación<br/>Posicionamiento único]
    C -->|Producto Existente| E[Benchmark Competitivo<br/>Análisis de diferenciación]
    
    D --> F[Perfilamiento de Cliente Objetivo]
    E --> F
    
    F --> G[📝 Campos Clave:<br/>- Nombre Producto<br/>- Empresa/Marca<br/>- Características principales<br/>- Público objetivo<br/>- Región/mercado]
    
    G --> H[Redis: Guardar Sesión y Contexto]

    %% ==================== CONFIGURACIÓN ANÁLISIS ====================
    H --> I[🎯 Definir Distribución Esperada<br/>% Positivo / Neutro / Negativo]
    I --> J{Selección Motor Matemático}

    %% ==================== MOTORES MATEMÁTICOS OPTIMIZADOS ====================
    J -->|1. 🎯 SMART-MATCH| K[Distribución Inteligente<br/>+ Contexto de mercado real]
    J -->|2. ⚡ DYNAMIC-BALANCE| L[Muestreo Adaptativo<br/>+ Tendencias del sector]
    J -->|3. 🎲 REAL-VADER| M[Feedback Loop Contextual<br/>+ Datos locales peruanos]

    %% ==================== GENERACIÓN CON IA CONTEXTUAL ====================
    K --> N[DeepSeek + Contexto Local<br/>Genera opiniones realistas]
    L --> N
    M --> N
    
    N --> O{¿Cumple con N opiniones<br/>+ criterios de realismo?}
    O -->|No| N
    O -->|Sí| P[🔍 VADER + Análisis Humano<br/>Etiquetado REAL]

    %% ==================== VALIDACIÓN Y AJUSTE ====================
    P --> Q[📊 Score Real vs Esperado<br/>+ Métricas de Calidad]
    Q --> R{¿Δ < 2% + Realismo > 90%?}
    R -->|Sí| S[🎉 Dataset VALIDADO<br/>Opiniones auténticas]
    R -->|No| T[Ajuste de Parámetros<br/>+ Mejora contexto]
    T --> N

    %% ==================== SALIDAS Y VISUALIZACIÓN ====================
    S --> U[📁 CSV + JSON + API REST]
    S --> V[📈 Dashboards Interactivos]
    S --> W[☁️ Nube de Palabras Contextual]
    S --> X[🔗 Power BI / Tableau]
    S --> Y[📋 Reporte Insights Accionables]

    %% ==================== CLASES Y ESTILOS ====================
    class A user-primary
    class N ai-advanced
    class K,L,M,P,T math-optimized
    class H,S,U data-premium
    class V,W,X,Y output-business

    %% ==================== TOOLTIPS MEJORADOS ====================
    click B "Ejemplo Real: 'Chizito de Soya Peruano'<br/>- Mercado: Perú<br/>- Público: Jóvenes 18-25<br/>- Contexto: Snacks saludables"
    click I "Distribución Realista:<br/>- 55% Positivo (entusiastas saludables)<br/>- 30% Neutro (curiosos)<br/>- 15% Negativo (tradicionalistas)"
    click S "dataset_chizito_soya_peru_20241104.csv<br/>- 1000 opiniones validadas<br/>- 92% realismo percibido"
```

---

## 3. Flujo de Trabajo y Etapas Clave

### **1️⃣ Definición del Producto**


#### Explicación y sustentación:

- **Definición del producto:** Se comienza con el cliente definiendo el producto. Es crucial saber si es nuevo o existente para ajustar la generación de opiniones. Para productos nuevos, se perfilan mercados objetivo; para existentes, se analiza la competencia.

- **Campos clave:** Se recopila información básica del producto (nombre, empresa, detalles) que servirá para generar opiniones realistas.

- **Almacenamiento en Redis:** Se usa Redis para guardar la sesión y mantener el estado del proceso.

#### **2️⃣ Configuración Analítica**

* Redis almacena el contexto y mantiene la sesión activa.
* Se define una **distribución objetivo** de sentimientos (por ejemplo: 55% positivo, 30% neutro, 15% negativo).

### **3️⃣ Selección del Motor Matemático**

| Motor                 | Descripción                                                               | Uso Ideal             |
| --------------------- | ------------------------------------------------------------------------- | --------------------- |
| 🎯 **SMART-MATCH**    | Distribución basada en correlación semántica entre mercado y sentimiento. | Estudios predictivos. |
| ⚡ **DYNAMIC-BALANCE** | Ajuste iterativo según desviación de tendencia.                           | Monitoreo continuo.   |
| 🎲 **REAL-VADER**     | Feedback loop con analizador VADER + contexto local.                      | Validación final.     |

### **4️⃣ Generación Contextual (DeepSeek)**

El modelo **DeepSeek** produce opiniones en lenguaje natural considerando:

* Modismos locales (ej. “ta bueno”, “pasadito”, “pa’ probar”)
* Comportamientos de consumo realistas
* Distribución estadística definida

Ejemplo:

```python
opinión_realista = {
    "producto": "Chizito de Soya",
    "contexto": "mercado_peruano",
    "perfil_usuario": "joven_saludable_lima",
    "expresiones_típicas": ["¡qué rico!", "está pasadito", "puede mejorar"],
    "sentimiento": "positivo_contextual"
}
```

### **5️⃣ Validación**

* Análisis de sentimiento con **VADER**.
* Comparación entre la distribución **esperada** y la **real obtenida**.
* Si la diferencia Δ > 2%, el sistema recalibra los parámetros y regenera datos.

### **6️⃣ Salidas del Sistema**

* **Archivos:** CSV / JSON
* **Visualización:** Dashboard, nube de palabras, Power BI, Tableau
* **Reportes:** Insights sobre realismo, aceptación y polaridad de mercado
---
[![ia-moneto.png](https://i.postimg.cc/tgVntjpW/ia-moneto.png)](https://postimg.cc/TyfPfBy3)
[![ia-moneto-dev.png](https://i.postimg.cc/Twf2LMPQ/ia-moneto-dev.png)](https://postimg.cc/p9cM4Szn)
---

## 4. Fundamento Matemático y Cuantitativo

El sistema se basa en **muestreo controlado adaptativo** y **ajuste iterativo por desviación estadística**:

[
\Delta_s = |P_{real}(s) - P_{esperado}(s)|
]

Donde:

* ( P_{real}(s) ): proporción observada de sentimiento ( s )
* ( P_{esperado}(s) ): proporción deseada de sentimiento ( s )
* Si ( \Delta_s > 0.02 ) (2%), se activa una recalibración iterativa.

**Métrica de Realismo (R):**
[
R = \frac{N_{opiniones_auténticas}}{N_{total}} \times 100
]

Se considera un dataset **válido** si:

* ( R > 90% )
* ( \Delta < 2% )
* Tiempo promedio < 5 segundos/opinión

---

## 5. Indicadores de Desempeño

| Métrica                  | Objetivo        | Estado Actual      | Importancia |
| ------------------------ | --------------- | ------------------ | ----------- |
| Realismo Percibido       | > 90%           | ✅ Cumplido         | 🎯 Crítico  |
| Velocidad de Generación  | < 5 seg/opinión | ⚡ Alto rendimiento | Alta        |
| Precisión de Sentimiento | Δ < 2%          | 📊 Óptimo          | Crítica     |
| Satisfacción del Cliente | ≥ 4.8/5         | 💎 Alta            | Principal   |

---

## 6. Ventajas Competitivas

### 🌎 **Contexto Local Auténtico**

* Modismos y expresiones peruanas.
* Modelos entrenados con corpus latinoamericano.
* Adaptación cultural en opiniones generadas.

### 🤖 **Inteligencia Contextual**

* Uso combinado de **DeepSeek + Redis + VADER**.
* Integración semántica entre producto, sentimiento y entorno de mercado.

### 🔁 **Validación en Tiempo Real**

* Feedback humano + analizador de sentimientos.
* Ajuste adaptativo automático hasta lograr equilibrio estadístico.

---

## 7. Tecnologías Implementadas

| Tecnología       | Versión | Uso                                           |
| ---------------- | ------- | --------------------------------------------- |
| **Python**       | 3.12.10 | Backend y motores matemáticos                 |
| **Redis**        | 5.0     | Almacenamiento en memoria y sesión contextual |
| **Gradio**       | 4.4     | Interfaz interactiva                          |
| **DeepSeek LLM** | -       | Generación contextual de opiniones            |
| **VADER (NLTK)** | -       | Validación de sentimiento                     |
| **Windows 10**   | -       | Entorno de desarrollo y despliegue            |

---

## 8. Sustento Metodológico (Enfoque Cuantitativo)

El modelo sigue una **metodología cuantitativa aplicada**:

1. **Población:** conjunto de consumidores peruanos (92 registros históricos como base).
2. **Muestra simulada:** 1000 opiniones generadas y validadas.
3. **Instrumentos:** motores de IA, analizador VADER, métricas estadísticas.
4. **Variables:**

   * Variable dependiente: *Sentimiento del consumidor*.
   * Variable independiente: *Tipo de producto, contexto y perfil*.
5. **Análisis estadístico:** media, varianza y desviación estándar de las proporciones obtenidas.
