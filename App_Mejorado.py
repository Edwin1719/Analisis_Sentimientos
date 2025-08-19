"""
Análisis de Sentimientos Mejorado - Aplicación Streamlit
Incluye múltiples métodos: VADER, TextBlob, BERT y comparación de rendimiento
Sin dependencia de APIs externas costosas
"""

import streamlit as st
import pandas as pd
import numpy as np
import time
from typing import Dict, List, Tuple
import warnings
from io import BytesIO
import plotly.express as px
import plotly.graph_objects as go
from st_social_media_links import SocialMediaIcons
warnings.filterwarnings('ignore')

# Importaciones para diferentes métodos de análisis
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from textblob import TextBlob
from transformers import pipeline
import torch

# Cache global para modelos pesados (persiste entre ejecuciones)
@st.cache_resource(show_spinner=False)
def cargar_vader():
    """Carga VADER (muy rápido)"""
    return SentimentIntensityAnalyzer()

@st.cache_resource(show_spinner=False)
def cargar_bert():
    """Carga BERT multilingüe (lento, con cache persistente)"""
    try:
        device = 0 if torch.cuda.is_available() else -1
        return pipeline(
            "sentiment-analysis",
            model="nlptown/bert-base-multilingual-uncased-sentiment",
            device=device
        )
    except Exception as e:
        st.error(f"Error cargando BERT: {e}")
        return None

@st.cache_resource(show_spinner=False) 
def cargar_beto():
    """Carga BETO español (lento, con cache persistente)"""
    try:
        device = 0 if torch.cuda.is_available() else -1
        return pipeline(
            "sentiment-analysis",
            model="finiteautomata/beto-sentiment-analysis",
            device=device
        )
    except Exception as e:
        st.error(f"Error cargando BETO: {e}")
        return None

def inicializar_analizadores_lazy(metodos_seleccionados):
    """Inicializa solo los analizadores seleccionados (carga bajo demanda)"""
    analyzers = {}
    
    if 'VADER' in metodos_seleccionados:
        analyzers['vader'] = cargar_vader()
    
    if 'BERT' in metodos_seleccionados:
        with st.spinner("🧠 Cargando modelo BERT multilingüe..."):
            analyzers['bert'] = cargar_bert()
    
    if 'BETO' in metodos_seleccionados:
        with st.spinner("🇪🇸 Cargando modelo BETO español..."):
            analyzers['beto'] = cargar_beto()
    
    # TextBlob no necesita cache, es instantáneo
    if 'TextBlob' in metodos_seleccionados:
        analyzers['textblob'] = True  # Marcador para usar TextBlob
    
    return analyzers

class AnalisisSentimientosMejorado:
    def __init__(self, analyzers, metodos_activos):
        """Inicializa con analizadores pre-cargados y métodos activos"""
        self.analyzers = analyzers
        self.metodos_activos = metodos_activos
        self.device = 0 if torch.cuda.is_available() else -1
    
    def vader_sentiment(self, texto: str) -> Dict:
        """Análisis con VADER - Optimizado para redes sociales"""
        if 'vader' not in self.analyzers:
            return {'metodo': 'VADER', 'sentimiento': 'No disponible', 'confianza': 0}
            
        scores = self.analyzers['vader'].polarity_scores(texto)
        
        # Clasificación basada en el compound score
        if scores['compound'] >= 0.05:
            sentiment = 'Positivo'
        elif scores['compound'] <= -0.05:
            sentiment = 'Negativo'
        else:
            sentiment = 'Neutro'
        
        return {
            'metodo': 'VADER',
            'sentimiento': sentiment,
            'confianza': abs(scores['compound']),
            'scores': scores
        }
    
    def textblob_sentiment(self, texto: str) -> Dict:
        """Análisis con TextBlob - Simple y multilingüe básico"""
        blob = TextBlob(texto)
        polarity = blob.sentiment.polarity
        
        # Clasificación basada en polaridad
        if polarity > 0.1:
            sentiment = 'Positivo'
        elif polarity < -0.1:
            sentiment = 'Negativo'
        else:
            sentiment = 'Neutro'
        
        return {
            'metodo': 'TextBlob',
            'sentimiento': sentiment,
            'confianza': abs(polarity),
            'polarity': polarity,
            'subjectivity': blob.sentiment.subjectivity
        }
    
    def bert_sentiment(self, texto: str) -> Dict:
        """Análisis con BERT multilingüe - Alta precisión"""
        if 'bert' not in self.analyzers or not self.analyzers['bert']:
            return {'metodo': 'BERT', 'sentimiento': 'No disponible', 'confianza': 0}
        
        try:
            result = self.analyzers['bert'](texto)[0]
            
            # Mapear etiquetas del modelo
            label_map = {
                'LABEL_0': 'Muy Negativo',
                'LABEL_1': 'Negativo', 
                'LABEL_2': 'Neutro',
                'LABEL_3': 'Positivo',
                'LABEL_4': 'Muy Positivo',
                '1 star': 'Muy Negativo',
                '2 stars': 'Negativo',
                '3 stars': 'Neutro', 
                '4 stars': 'Positivo',
                '5 stars': 'Muy Positivo'
            }
            
            sentiment = label_map.get(result['label'], result['label'])
            
            # Simplificar a 3 categorías principales
            if 'Positivo' in sentiment:
                simplified = 'Positivo'
            elif 'Negativo' in sentiment:
                simplified = 'Negativo'
            else:
                simplified = 'Neutro'
            
            return {
                'metodo': 'BERT',
                'sentimiento': simplified,
                'sentimiento_detallado': sentiment,
                'confianza': result['score']
            }
        except Exception as e:
            return {'metodo': 'BERT', 'sentimiento': 'Error', 'confianza': 0, 'error': str(e)}
    
    def spanish_bert_sentiment(self, texto: str) -> Dict:
        """Análisis con BETO - Especializado en español"""
        if 'beto' not in self.analyzers or not self.analyzers['beto']:
            return {'metodo': 'BETO', 'sentimiento': 'No disponible', 'confianza': 0}
        
        try:
            result = self.analyzers['beto'](texto)[0]
            
            # Mapear etiquetas
            label_map = {
                'POS': 'Positivo',
                'NEG': 'Negativo',
                'NEU': 'Neutro'
            }
            
            sentiment = label_map.get(result['label'], result['label'])
            
            return {
                'metodo': 'BETO',
                'sentimiento': sentiment,
                'confianza': result['score']
            }
        except Exception as e:
            return {'metodo': 'BETO', 'sentimiento': 'Error', 'confianza': 0, 'error': str(e)}
    
    def analizar_texto(self, texto: str, idioma: str = 'es') -> Dict:
        """Analiza un texto solo con los métodos seleccionados"""
        resultados = {}
        
        # Solo ejecutar métodos que están activos
        if 'VADER' in self.metodos_activos:
            resultados['vader'] = self.vader_sentiment(texto)
        
        if 'TextBlob' in self.metodos_activos:
            resultados['textblob'] = self.textblob_sentiment(texto)
        
        if 'BERT' in self.metodos_activos:
            resultados['bert'] = self.bert_sentiment(texto)
        
        if 'BETO' in self.metodos_activos and idioma == 'es':
            resultados['beto'] = self.spanish_bert_sentiment(texto)
        
        return resultados
    
    def procesar_lote(self, textos: List[str], idiomas: List[str] = None) -> List[Dict]:
        """Procesa múltiples textos de forma eficiente con barra de progreso"""
        if idiomas is None:
            idiomas = ['es'] * len(textos)
        
        resultados = []
        total = len(textos)
        
        # Crear barra de progreso en Streamlit
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        inicio = time.time()
        
        for i, (texto, idioma) in enumerate(zip(textos, idiomas)):
            # Actualizar progreso
            progress = (i + 1) / total
            progress_bar.progress(progress)
            status_text.text(f"Procesando: {i+1}/{total} textos ({progress*100:.1f}%)")
            
            resultado = self.analizar_texto(texto, idioma)
            resultado['texto_original'] = texto
            resultado['idioma'] = idioma
            resultado['indice'] = i + 1
            resultados.append(resultado)
        
        tiempo_total = time.time() - inicio
        status_text.text(f"✅ Procesamiento completo en {tiempo_total:.2f} segundos - Velocidad: {total/tiempo_total:.1f} textos/segundo")
        
        return resultados
    
    def crear_dataframe_resultados(self, resultados: List[Dict]) -> pd.DataFrame:
        """Convierte resultados a DataFrame estructurado"""
        data = []
        
        for resultado in resultados:
            fila = {
                'Indice': resultado['indice'],
                'Texto': resultado['texto_original'],
                'Idioma': resultado['idioma']
            }
            
            # Añadir resultados de cada método
            for metodo, datos in resultado.items():
                if metodo not in ['texto_original', 'idioma', 'indice'] and isinstance(datos, dict):
                    fila[f'{datos["metodo"]}_Sentimiento'] = datos.get('sentimiento', 'N/A')
                    fila[f'{datos["metodo"]}_Confianza'] = round(datos.get('confianza', 0), 3)
            
            data.append(fila)
        
        return pd.DataFrame(data)
    
    def obtener_consenso(self, resultados: Dict) -> str:
        """Obtiene consenso entre diferentes métodos"""
        sentimientos = []
        confianzas = []
        
        for metodo, datos in resultados.items():
            if metodo not in ['texto_original', 'idioma', 'indice'] and isinstance(datos, dict):
                if datos.get('sentimiento') not in ['Error', 'No disponible', 'N/A']:
                    sentimientos.append(datos['sentimiento'])
                    confianzas.append(datos.get('confianza', 0))
        
        if not sentimientos:
            return 'Indeterminado'
        
        # Voto mayoritario ponderado por confianza
        from collections import Counter
        contador = Counter(sentimientos)
        
        if len(contador) == 1:
            return list(contador.keys())[0]
        
        # Si hay empate, usar el de mayor confianza promedio
        sentimiento_confianza = {}
        for sent, conf in zip(sentimientos, confianzas):
            if sent not in sentimiento_confianza:
                sentimiento_confianza[sent] = []
            sentimiento_confianza[sent].append(conf)
        
        # Calcular confianza promedio por sentimiento
        for sent in sentimiento_confianza:
            sentimiento_confianza[sent] = np.mean(sentimiento_confianza[sent])
        
        # Retornar el sentimiento con mayor confianza promedio
        return max(sentimiento_confianza, key=sentimiento_confianza.get)
    
    def analizar_dataframe(self, df: pd.DataFrame, columna_texto: str = 'Comentario', 
                         columna_idioma: str = 'Idioma') -> pd.DataFrame:
        """Analiza un DataFrame completo"""
        
        # Procesar textos
        textos = df[columna_texto].astype(str).tolist()
        idiomas = df[columna_idioma].tolist() if columna_idioma in df.columns else ['es'] * len(textos)
        
        # Análisis en lotes
        resultados = self.procesar_lote(textos, idiomas)
        
        # Crear DataFrame con resultados
        df_resultados = self.crear_dataframe_resultados(resultados)
        
        # Añadir consenso
        consensos = []
        for resultado in resultados:
            consenso = self.obtener_consenso(resultado)
            consensos.append(consenso)
        
        df_resultados['Consenso'] = consensos
        
        return df_resultados
    
    def generar_reporte_comparativo(self, df_resultados: pd.DataFrame) -> Dict:
        """Genera reporte comparativo de métodos"""
        reporte = {}
        
        # Columnas de sentimientos
        columnas_sentiment = [col for col in df_resultados.columns if col.endswith('_Sentimiento')]
        
        for col in columnas_sentiment:
            metodo = col.replace('_Sentimiento', '')
            distribucion = df_resultados[col].value_counts()
            reporte[metodo] = {
                'distribucion': distribucion.to_dict(),
                'total_analizados': distribucion.sum(),
                'confianza_promedio': df_resultados[f'{metodo}_Confianza'].mean()
            }
        
        return reporte

def crear_graficos_analisis(df_resultados: pd.DataFrame):
    """Crea gráficos para visualizar los resultados"""
    
    # Gráfico de distribución por consenso
    fig_consenso = px.pie(
        values=df_resultados['Consenso'].value_counts().values,
        names=df_resultados['Consenso'].value_counts().index,
        title="Distribución de Sentimientos - Consenso",
        color_discrete_map={
            'Positivo': '#00CC96',
            'Negativo': '#EF553B', 
            'Neutro': '#636EFA',
            'Indeterminado': '#AB63FA'
        }
    )
    
    # Gráfico comparativo de métodos
    columnas_sentiment = [col for col in df_resultados.columns if col.endswith('_Sentimiento')]
    
    if len(columnas_sentiment) > 1:
        comparacion_data = []
        for col in columnas_sentiment:
            metodo = col.replace('_Sentimiento', '')
            distribucion = df_resultados[col].value_counts()
            for sentimiento, count in distribucion.items():
                comparacion_data.append({
                    'Método': metodo,
                    'Sentimiento': sentimiento,
                    'Cantidad': count
                })
        
        df_comparacion = pd.DataFrame(comparacion_data)
        
        fig_comparacion = px.bar(
            df_comparacion,
            x='Método',
            y='Cantidad',
            color='Sentimiento',
            title="Comparación de Métodos de Análisis",
            color_discrete_map={
                'Positivo': '#00CC96',
                'Negativo': '#EF553B',
                'Neutro': '#636EFA'
            }
        )
    else:
        fig_comparacion = None
    
    return fig_consenso, fig_comparacion

def main():
    """Aplicación principal de Streamlit"""
    
    # Configuración de página
    st.set_page_config(
        page_title="Análisis de Sentimientos Mejorado",
        page_icon="😊",
        layout="wide"
    )
    
    # Título principal
    st.title("🚀 Análisis de Sentimientos Mejorado")
    st.markdown("**Múltiples métodos**: VADER, TextBlob, BERT multilingüe y BETO español")
    
    # Sidebar con configuración
    with st.sidebar:
        st.header("⚙️ Configuración de Métodos")
        
        st.markdown("**Selecciona métodos de análisis:**")
        
        # Métodos rápidos (siempre disponibles)
        metodo_vader = st.checkbox("🚀 VADER", value=True, help="Rápido, optimizado para redes sociales")
        metodo_textblob = st.checkbox("🌐 TextBlob", value=True, help="Multilingüe básico, instantáneo")
        
        # Métodos lentos (modelos transformer)
        st.markdown("**Modelos avanzados** *(pueden tardar en cargar)*:")
        metodo_bert = st.checkbox("🧠 BERT", value=False, help="Alta precisión multilingüe (lento)")
        metodo_beto = st.checkbox("🇪🇸 BETO", value=False, help="Especializado en español (lento)")
        
        # Crear lista de métodos seleccionados
        metodos_seleccionados = []
        if metodo_vader:
            metodos_seleccionados.append('VADER')
        if metodo_textblob:
            metodos_seleccionados.append('TextBlob')
        if metodo_bert:
            metodos_seleccionados.append('BERT')
        if metodo_beto:
            metodos_seleccionados.append('BETO')
        
        if not metodos_seleccionados:
            st.error("❌ Selecciona al menos un método")
            st.stop()
        
        # Información sobre los métodos
        st.markdown("---")
        st.markdown("**ℹ️ Información**")
        st.markdown("""
        **Ventajas:**
        - ✅ Sin costos de API
        - ⚡ 100x más rápido
        - 🎯 Consenso inteligente
        - 📊 Análisis comparativo
        
        **Recomendación:** Usa VADER + TextBlob para velocidad máxima, añade BERT/BETO para mayor precisión.
        """)
    
    # Inicializar solo los analizadores seleccionados
    if metodos_seleccionados:
        analyzers = inicializar_analizadores_lazy(metodos_seleccionados)
        analizador = AnalisisSentimientosMejorado(analyzers, metodos_seleccionados)
        
        # Mostrar métodos cargados
        st.success(f"✅ Métodos activos: {', '.join(metodos_seleccionados)}")
    
    # Carga de archivo
    st.header("📁 Cargar Archivo")
    archivo = st.file_uploader(
        "Sube tu archivo CSV o Excel",
        type=["csv", "xlsx"],
        help="El archivo debe tener una columna 'Comentario' con los textos a analizar"
    )
    
    if archivo is not None:
        try:
            # Leer archivo según tipo
            if archivo.name.endswith('.csv'):
                df = pd.read_csv(archivo, delimiter=';', encoding='utf-8')
            else:
                df = pd.read_excel(archivo)
            
            st.success(f"✅ Archivo cargado: {len(df)} filas")
            
            # Mostrar preview del archivo
            with st.expander("👀 Vista previa del archivo"):
                st.dataframe(df.head())
            
            # Verificar columnas necesarias
            if 'Comentario' not in df.columns:
                st.error("❌ El archivo debe tener una columna llamada 'Comentario'")
                st.stop()
            
            # Configuración de análisis
            st.header("⚙️ Configuración")
            
            col1, col2 = st.columns(2)
            with col1:
                incluir_graficos = st.checkbox("📊 Incluir gráficos", value=True)
            with col2:
                mostrar_detalles = st.checkbox("🔍 Mostrar detalles por método", value=False)
            
            # Botón de análisis
            if st.button("🚀 Iniciar Análisis", type="primary", use_container_width=True):
                
                with st.spinner("Analizando sentimientos..."):
                    inicio = time.time()
                    
                    # Realizar análisis
                    df_resultados = analizador.analizar_dataframe(df)
                    
                    tiempo_total = time.time() - inicio
                
                st.success(f"✅ Análisis completado en {tiempo_total:.2f} segundos")
                
                # Mostrar resultados
                st.header("📊 Resultados")
                
                # Métricas principales
                col1, col2, col3, col4 = st.columns(4)
                
                consenso_counts = df_resultados['Consenso'].value_counts()
                
                with col1:
                    st.metric("Total Analizados", len(df_resultados))
                with col2:
                    st.metric("Positivos", consenso_counts.get('Positivo', 0))
                with col3:
                    st.metric("Negativos", consenso_counts.get('Negativo', 0))
                with col4:
                    st.metric("Neutros", consenso_counts.get('Neutro', 0))
                
                # Gráficos
                if incluir_graficos:
                    st.subheader("📈 Visualizaciones")
                    fig_consenso, fig_comparacion = crear_graficos_analisis(df_resultados)
                    
                    col1, col2 = st.columns(2)
                    with col1:
                        st.plotly_chart(fig_consenso, use_container_width=True)
                    
                    if fig_comparacion:
                        with col2:
                            st.plotly_chart(fig_comparacion, use_container_width=True)
                
                # Tabla de resultados
                st.subheader("📋 Resultados Detallados")
                
                if mostrar_detalles:
                    st.dataframe(df_resultados, use_container_width=True)
                else:
                    # Mostrar solo columnas principales
                    columnas_principales = ['Indice', 'Texto', 'Consenso']
                    if 'Idioma' in df_resultados.columns:
                        columnas_principales.insert(-1, 'Idioma')
                    st.dataframe(df_resultados[columnas_principales], use_container_width=True)
                
                # Reporte comparativo
                if mostrar_detalles:
                    st.subheader("📊 Reporte Comparativo")
                    reporte = analizador.generar_reporte_comparativo(df_resultados)
                    
                    for metodo, stats in reporte.items():
                        with st.expander(f"📋 {metodo}"):
                            col1, col2 = st.columns(2)
                            with col1:
                                st.metric("Total Analizados", stats['total_analizados'])
                                st.metric("Confianza Promedio", f"{stats['confianza_promedio']:.3f}")
                            with col2:
                                st.write("**Distribución:**")
                                for sentimiento, cantidad in stats['distribucion'].items():
                                    st.write(f"- {sentimiento}: {cantidad}")
                
                # Descarga de resultados
                st.subheader("⬇️ Descargar Resultados")
                
                # Crear buffer para Excel
                buffer = BytesIO()
                with pd.ExcelWriter(buffer, engine='openpyxl') as writer:
                    df_resultados.to_excel(writer, index=False, sheet_name='Resultados')
                
                col1, col2 = st.columns(2)
                
                with col1:
                    st.download_button(
                        label="📊 Descargar Excel",
                        data=buffer.getvalue(),
                        file_name=f'analisis_sentimientos_{int(time.time())}.xlsx',
                        mime='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
                    )
                
                with col2:
                    csv_data = df_resultados.to_csv(index=False)
                    st.download_button(
                        label="📄 Descargar CSV",
                        data=csv_data,
                        file_name=f'analisis_sentimientos_{int(time.time())}.csv',
                        mime='text/csv'
                    )
                    
        except Exception as e:
            st.error(f"❌ Error procesando archivo: {str(e)}")
    
    # Pie de página
    st.markdown("---")
    st.markdown("""
    **Desarrollador:** Edwin Quintero Alzate<br>
    **Email:** egqa1975@gmail.com
    """, unsafe_allow_html=True)
    
    # Redes sociales
    social_media_links = [
        "https://www.facebook.com/edwin.quinteroalzate",
        "https://www.linkedin.com/in/edwinquintero0329/",
        "https://github.com/Edwin1719"
    ]
    
    try:
        social_media_icons = SocialMediaIcons(social_media_links)
        social_media_icons.render()
    except:
        st.markdown("🔗 [Facebook](https://www.facebook.com/edwin.quinteroalzate) | [LinkedIn](https://www.linkedin.com/in/edwinquintero0329/) | [GitHub](https://github.com/Edwin1719)")

if __name__ == "__main__":
    main()