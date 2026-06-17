"""
Módulo de Web Scraper Inteligente
Extrae y procesa información de sitios web
"""

import requests
from bs4 import BeautifulSoup
from loguru import logger
from .config import Config
from urllib.parse import urlencode

class WebScraper:
    """
    Web scraper inteligente que extrae información de internet
    """
    
    def __init__(self):
        """Inicializa el web scraper"""
        self.config = Config()
        self.sesion = requests.Session()
        self.sesion.headers.update({"User-Agent": self.config.USER_AGENT})
        logger.info("🔍 Web Scraper inicializado")
    
    def buscar(self, query, cantidad=5):
        """
        Busca información en internet usando DuckDuckGo
        """
        logger.info(f"🔍 Buscando: {query}")
        
        try:
            # Usar DuckDuckGo como motor de búsqueda (no requiere API key)
            url = "https://duckduckgo.com/"
            params = {"q": query, "format": "json"}
            
            # Búsqueda alternativa usando requests
            search_url = f"https://api.duckduckgo.com/?q={query}&format=json"
            response = self.sesion.get(search_url, timeout=self.config.TIMEOUT_SCRAPER)
            
            if response.status_code == 200:
                datos = response.json()
                resultados = self._procesar_resultados_duckduckgo(datos, cantidad)
                logger.info(f"✅ {len(resultados)} resultados encontrados")
                return resultados
            else:
                logger.warning(f"⚠️ Error en búsqueda: {response.status_code}")
                return self._generar_resultados_mock(query, cantidad)
        
        except Exception as e:
            logger.error(f"❌ Error en web scraping: {str(e)}")
            return self._generar_resultados_mock(query, cantidad)
    
    def _procesar_resultados_duckduckgo(self, datos, cantidad):
        """
        Procesa los resultados de DuckDuckGo
        """
        resultados = []
        
        # Procesar resultados relacionados
        for item in datos.get("Related", [])[:cantidad]:
            resultados.append({
                "titulo": item.get("Text", "Sin título"),
                "url": item.get("FirstURL", "#"),
                "descripcion": item.get("Text", "Sin descripción"),
                "fuente": "DuckDuckGo"
            })
        
        return resultados
    
    def _generar_resultados_mock(self, query, cantidad):
        """
        Genera resultados de ejemplo cuando la búsqueda falla
        """
        resultados = []
        for i in range(cantidad):
            resultados.append({
                "titulo": f"Resultado {i+1} para '{query}'",
                "url": f"https://ejemplo.com/resultado-{i+1}",
                "descripcion": f"Este es un resultado de ejemplo relacionado con {query}. El sistema puede expandirse con APIs reales.",
                "fuente": "Sistema Demo"
            })
        return resultados
    
    def extraer_contenido(self, url):
        """
        Extrae contenido de una URL específica
        """
        logger.info(f"📄 Extrayendo contenido de: {url}")
        
        try:
            response = self.sesion.get(url, timeout=self.config.TIMEOUT_SCRAPER)
            if response.status_code == 200:
                soup = BeautifulSoup(response.content, 'html.parser')
                
                # Extraer texto
                texto = soup.get_text()
                
                # Extraer enlaces
                enlaces = [a.get('href') for a in soup.find_all('a') if a.get('href')]
                
                return {
                    "titulo": soup.title.string if soup.title else "Sin título",
                    "contenido": texto[:500],  # Primeros 500 caracteres
                    "enlaces": enlaces[:10],  # Primeros 10 enlaces
                    "status": "✅ Exitoso"
                }
            else:
                return {"error": f"Error {response.status_code}"}
        except Exception as e:
            logger.error(f"❌ Error extrayendo contenido: {str(e)}")
            return {"error": str(e)}
    
    def mostrar_resultados(self, resultados):
        """
        Muestra los resultados de forma formateada
        """
        print("\n" + "="*60)
        print(f"🔍 RESULTADOS DE BÚSQUEDA ({len(resultados)} encontrados)")
        print("="*60)
        
        for i, resultado in enumerate(resultados, 1):
            print(f"\n📌 Resultado {i}:")
            print(f"   Título: {resultado['titulo']}")
            print(f"   URL: {resultado['url']}")
            print(f"   Descripción: {resultado['descripcion'][:100]}...")
            print(f"   Fuente: {resultado['fuente']}")
        
        print("\n" + "="*60)
