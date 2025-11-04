"""
Sistema Completo de Generación de Opiniones con IA
Compatibilidad: Redis 3+, Python 3.12.1, Windows 10
"""

import os
import json
import csv
import redis
import random
import time
from datetime import datetime
from typing import Dict, List, Tuple
import gradio as gr
from dotenv import load_dotenv
from openai import OpenAI
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

# ==================== CONFIGURACIÓN ====================
load_dotenv()

DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")
if not DEEPSEEK_API_KEY:
    raise ValueError("❌ DEEPSEEK_API_KEY no encontrada en .env")

REDIS_CONFIG = {
    'host': 'localhost',
    'port': 6379,
    'db': 0,
    'decode_responses': True
}

# Cliente DeepSeek
client = OpenAI(
    api_key=DEEPSEEK_API_KEY,
    base_url="https://api.deepseek.com"
)

# Analizador de sentimientos VADER
vader = SentimentIntensityAnalyzer()

# Cliente Redis
redis_client = redis.Redis(**REDIS_CONFIG)

# ==================== ESTRATEGIAS MATEMÁTICAS ====================

class OpinionStrategy:
    """Clase base para estrategias de generación"""
    
    @staticmethod
    def smart_match(target_dist: Dict[str, float], total: int, current_counts: Dict[str, int]) -> str:
        """
        🎯 SMART-MATCH: Distribución inteligente con ajuste adaptativo
        """
        generated = sum(current_counts.values())
        remaining = total - generated
        
        if remaining <= 0:
            return random.choice(['positivo', 'neutro', 'negativo'])
        
        # Calcular desviación de la distribución objetivo
        target_counts = {k: int(v * total) for k, v in target_dist.items()}
        deviations = {k: target_counts[k] - current_counts.get(k, 0) for k in target_counts}
        
        # Seleccionar el sentimiento con mayor desviación positiva
        max_dev = max(deviations.values())
        if max_dev <= 0:
            return random.choice(['positivo', 'neutro', 'negativo'])
        
        candidates = [k for k, v in deviations.items() if v == max_dev]
        return random.choice(candidates)
    
    @staticmethod
    def dynamic_balance(target_dist: Dict[str, float], total: int, current_counts: Dict[str, int]) -> str:
        """
        ⚡ DYNAMIC-BALANCE: Muestreo adaptativo con probabilidades dinámicas
        """
        generated = sum(current_counts.values())
        remaining = total - generated
        
        if remaining <= 0:
            return random.choice(['positivo', 'neutro', 'negativo'])
        
        # Calcular probabilidades ajustadas
        target_counts = {k: int(v * total) for k, v in target_dist.items()}
        adjusted_probs = {}
        
        for sentiment in target_dist:
            current = current_counts.get(sentiment, 0)
            target = target_counts[sentiment]
            gap = max(0, target - current)
            adjusted_probs[sentiment] = gap
        
        total_prob = sum(adjusted_probs.values())
        if total_prob == 0:
            return random.choice(['positivo', 'neutro', 'negativo'])
        
        # Normalizar probabilidades
        for k in adjusted_probs:
            adjusted_probs[k] /= total_prob
        
        # Selección ponderada
        return random.choices(
            list(adjusted_probs.keys()),
            weights=list(adjusted_probs.values()),
            k=1
        )[0]
    
    @staticmethod
    def real_vader(target_dist: Dict[str, float], total: int, current_counts: Dict[str, int]) -> str:
        """
        🎲 REAL-VADER: Feedback loop con análisis contextual
        """
        generated = sum(current_counts.values())
        progress = generated / total if total > 0 else 0
        
        # En las primeras 30% de opiniones, ser más aleatorio
        if progress < 0.3:
            weights = [target_dist['positivo'], target_dist['neutro'], target_dist['negativo']]
            return random.choices(['positivo', 'neutro', 'negativo'], weights=weights, k=1)[0]
        
        # Después, usar estrategia smart-match
        return OpinionStrategy.smart_match(target_dist, total, current_counts)


# ==================== GENERADOR DE OPINIONES ====================

class OpinionGenerator:
    """Generador de opiniones con IA contextual"""
    
    def __init__(self):
        self.session_key = None
    
    def create_session(self, product_data: Dict) -> str:
        """Crear sesión en Redis"""
        session_id = f"session:{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        self.session_key = session_id
        
        redis_client.hset(session_id, mapping={
            'product_name': product_data['product_name'],
            'company': product_data['company'],
            'features': product_data['features'],
            'target_audience': product_data['target_audience'],
            'market': product_data['market'],
            'created_at': datetime.now().isoformat()
        })
        
        return session_id
    
    def generate_opinion(self, product_data: Dict, sentiment: str, context: str = "") -> str:
        """Generar opinión con DeepSeek"""
        
        sentiment_prompts = {
            'positivo': "Genera una opinión POSITIVA realista y natural sobre este producto. La opinión debe sonar como escrita por un cliente satisfecho real.",
            'neutro': "Genera una opinión NEUTRAL realista sobre este producto. La opinión debe mostrar una perspectiva balanceada, mencionando aspectos buenos y malos.",
            'negativo': "Genera una opinión NEGATIVA realista sobre este producto. La opinión debe sonar como escrita por un cliente insatisfecho, pero de manera constructiva."
        }
        
        prompt = f"""Eres un cliente {product_data['target_audience']} del mercado {product_data['market']}.

Producto: {product_data['product_name']} de {product_data['company']}
Características: {product_data['features']}

{sentiment_prompts[sentiment]}

Contexto adicional: {context}

IMPORTANTE:
- Escribe en español peruano natural (máximo 150 palabras)
- Sé específico sobre las características del producto
- Incluye detalles realistas de uso
- Usa lenguaje coloquial pero comprensible
- NO uses frases exageradas o marketeras

Opinión:"""

        try:
            response = client.chat.completions.create(
                model="deepseek-chat",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.9,
                max_tokens=200
            )
            
            opinion = response.choices[0].message.content.strip()
            return opinion
            
        except Exception as e:
            print(f"⚠️  Error generando opinión: {e}")
            return f"Opinión de ejemplo para {product_data['product_name']}"
    
    def analyze_sentiment(self, text: str) -> Tuple[str, float]:
        """Analizar sentimiento con VADER"""
        scores = vader.polarity_scores(text)
        compound = scores['compound']
        
        if compound >= 0.05:
            sentiment = 'positivo'
        elif compound <= -0.05:
            sentiment = 'negativo'
        else:
            sentiment = 'neutro'
        
        return sentiment, compound
    
    def generate_dataset(
        self,
        product_data: Dict,
        target_dist: Dict[str, float],
        total_opinions: int,
        strategy: str,
        progress_callback=None
    ) -> Tuple[List[Dict], Dict]:
        """Generar dataset completo de opiniones"""
        
        session_id = self.create_session(product_data)
        opinions = []
        current_counts = {'positivo': 0, 'neutro': 0, 'negativo': 0}
        attempts = 0
        max_attempts = total_opinions * 3
        
        strategy_func = {
            'SMART-MATCH': OpinionStrategy.smart_match,
            'DYNAMIC-BALANCE': OpinionStrategy.dynamic_balance,
            'REAL-VADER': OpinionStrategy.real_vader
        }[strategy]
        
        print(f"\n🚀 Iniciando generación con estrategia {strategy}")
        print(f"📊 Distribución objetivo: {target_dist}")
        print(f"🎯 Total opiniones: {total_opinions}\n")
        
        while len(opinions) < total_opinions and attempts < max_attempts:
            attempts += 1
            
            # Seleccionar sentimiento según estrategia
            target_sentiment = strategy_func(target_dist, total_opinions, current_counts)
            
            # Generar opinión
            opinion_text = self.generate_opinion(product_data, target_sentiment)
            
            # Analizar sentimiento real
            real_sentiment, score = self.analyze_sentiment(opinion_text)
            
            # Guardar opinión
            opinion_data = {
                'id': len(opinions) + 1,
                'text': opinion_text,
                'target_sentiment': target_sentiment,
                'real_sentiment': real_sentiment,
                'vader_score': round(score, 4),
                'match': target_sentiment == real_sentiment,
                'timestamp': datetime.now().isoformat()
            }
            
            opinions.append(opinion_data)
            current_counts[real_sentiment] = current_counts.get(real_sentiment, 0) + 1
            
            # Actualizar progreso
            if progress_callback:
                progress = len(opinions) / total_opinions
                progress_callback(progress, f"Generadas {len(opinions)}/{total_opinions} opiniones")
            
            # Mostrar progreso cada 10 opiniones
            if len(opinions) % 10 == 0:
                print(f"✓ {len(opinions)}/{total_opinions} - " + 
                      f"Pos: {current_counts['positivo']} | " +
                      f"Neu: {current_counts['neutro']} | " +
                      f"Neg: {current_counts['negativo']}")
        
        # Calcular métricas finales
        real_dist = {k: v/len(opinions) for k, v in current_counts.items()}
        delta = sum(abs(real_dist[k] - target_dist[k]) for k in target_dist) / 3
        
        match_rate = sum(1 for op in opinions if op['match']) / len(opinions)
        
        metrics = {
            'total_opinions': len(opinions),
            'target_distribution': target_dist,
            'real_distribution': real_dist,
            'delta_percent': round(delta * 100, 2),
            'match_rate': round(match_rate * 100, 2),
            'attempts': attempts,
            'session_id': session_id
        }
        
        # Guardar en Redis
        redis_client.set(f"{session_id}:metrics", json.dumps(metrics))
        redis_client.set(f"{session_id}:opinions", json.dumps(opinions))
        
        return opinions, metrics


# ==================== INTERFAZ GRADIO ====================

def process_generation(
    product_name, company, features, target_audience, market,
    pos_percent, neu_percent, neg_percent,
    total_opinions, strategy
):
    """Procesar generación de opiniones"""
    
    try:
        # Validar distribución
        total_percent = pos_percent + neu_percent + neg_percent
        if abs(total_percent - 100) > 0.1:
            return "❌ Error: La suma de porcentajes debe ser 100%", None, None
        
        # Preparar datos
        product_data = {
            'product_name': product_name,
            'company': company,
            'features': features,
            'target_audience': target_audience,
            'market': market
        }
        
        target_dist = {
            'positivo': pos_percent / 100,
            'neutro': neu_percent / 100,
            'negativo': neg_percent / 100
        }
        
        # Generar dataset
        generator = OpinionGenerator()
        opinions, metrics = generator.generate_dataset(
            product_data,
            target_dist,
            int(total_opinions),
            strategy
        )
        
        # Generar CSV
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        csv_filename = f"dataset_{product_name.replace(' ', '_')}_{timestamp}.csv"
        
        with open(csv_filename, 'w', newline='', encoding='utf-8-sig') as f:
            writer = csv.DictWriter(f, fieldnames=['id', 'text', 'target_sentiment', 
                                                   'real_sentiment', 'vader_score', 'match'])
            writer.writeheader()
            for op in opinions:
                writer.writerow({k: op[k] for k in ['id', 'text', 'target_sentiment', 
                                                     'real_sentiment', 'vader_score', 'match']})
        
        # Guardar CSV en Redis como binario
        with open(csv_filename, 'rb') as f:
            csv_binary = f.read()
            redis_client.set(f"{metrics['session_id']}:csv", csv_binary)
        
        # Crear reporte
        report = f"""
✅ **GENERACIÓN COMPLETADA**

📊 **Métricas del Dataset:**
- Total opiniones generadas: {metrics['total_opinions']}
- Estrategia utilizada: {strategy}
- Intentos necesarios: {metrics['attempts']}

🎯 **Distribución Objetivo vs Real:**
- Positivas: {target_dist['positivo']*100:.1f}% → {metrics['real_distribution']['positivo']*100:.1f}%
- Neutras: {target_dist['neutro']*100:.1f}% → {metrics['real_distribution']['neutro']*100:.1f}%
- Negativas: {target_dist['negativo']*100:.1f}% → {metrics['real_distribution']['negativo']*100:.1f}%

📈 **Calidad:**
- Delta: {metrics['delta_percent']}%
- Tasa de coincidencia: {metrics['match_rate']}%

💾 **Archivos generados:**
- CSV: `{csv_filename}`
- Session ID: `{metrics['session_id']}`
"""
        
        return report, csv_filename, json.dumps(metrics, indent=2)
        
    except Exception as e:
        return f"❌ Error: {str(e)}", None, None


# ==================== INTERFAZ GRADIO ====================

with gr.Blocks(title="Generador de Opiniones con IA", theme=gr.themes.Soft()) as demo:
    gr.Markdown("""
    # 🚀 Sistema Generador de Opiniones con IA
    ### Genera datasets realistas de opiniones para análisis de marketing
    """)
    
    with gr.Row():
        with gr.Column():
            gr.Markdown("### 📝 Información del Producto")
            product_name = gr.Textbox(label="Nombre del Producto", placeholder="Ej: Chizito de Soya")
            company = gr.Textbox(label="Empresa/Marca", placeholder="Ej: Snacks Saludables Perú")
            features = gr.Textbox(
                label="Características Principales",
                placeholder="Ej: snack saludable, alto en proteínas, sabor a queso",
                lines=3
            )
            target_audience = gr.Textbox(
                label="Público Objetivo",
                placeholder="Ej: Jóvenes 18-25 años interesados en alimentación saludable"
            )
            market = gr.Textbox(label="Región/Mercado", placeholder="Ej: Lima, Perú")
        
        with gr.Column():
            gr.Markdown("### 🎯 Configuración de Análisis")
            
            pos_percent = gr.Slider(0, 100, value=55, step=1, label="% Opiniones Positivas")
            neu_percent = gr.Slider(0, 100, value=30, step=1, label="% Opiniones Neutras")
            neg_percent = gr.Slider(0, 100, value=15, step=1, label="% Opiniones Negativas")
            
            total_opinions = gr.Number(label="Total de Opiniones", value=50, minimum=10, maximum=1000)
            
            strategy = gr.Radio(
                choices=['SMART-MATCH', 'DYNAMIC-BALANCE', 'REAL-VADER'],
                label="Estrategia Matemática",
                value='SMART-MATCH',
                info="Selecciona el motor de generación"
            )
    
    generate_btn = gr.Button("🚀 Generar Dataset", variant="primary", size="lg")
    
    with gr.Row():
        report_output = gr.Markdown(label="Reporte")
    
    with gr.Row():
        csv_output = gr.File(label="📥 Descargar CSV")
        metrics_output = gr.JSON(label="Métricas Detalladas")
    
    generate_btn.click(
        fn=process_generation,
        inputs=[
            product_name, company, features, target_audience, market,
            pos_percent, neu_percent, neg_percent,
            total_opinions, strategy
        ],
        outputs=[report_output, csv_output, metrics_output]
    )
    
    gr.Markdown("""
    ---
    ### 💡 Guía de Uso:
    
    **Estrategias Disponibles:**
    - 🎯 **SMART-MATCH**: Ajuste adaptativo en tiempo real para alcanzar distribución exacta
    - ⚡ **DYNAMIC-BALANCE**: Muestreo probabilístico con pesos dinámicos
    - 🎲 **REAL-VADER**: Feedback loop con validación VADER progresiva
    
    **Notas:**
    - El CSV se almacena en Redis y está disponible para descarga
    - Los datos persisten en Redis para análisis posterior
    - Puedes compartir este enlace para que otros generen datasets
    """)

if __name__ == "__main__":
    print("🔌 Conectando a Redis...")
    try:
        redis_client.ping()
        print("✅ Redis conectado correctamente")
    except:
        print("❌ Error: No se pudo conectar a Redis. Asegúrate de que esté ejecutándose.")
        exit(1)
    
    print("🚀 Iniciando interfaz Gradio...")
    demo.launch(share=True, server_name="0.0.0.0", server_port=7860)