# 🤝 Guía de Contribución

¡Gracias por tu interés en contribuir al proyecto **Análisis de Sentimientos Mejorado**! Todas las contribuciones son bienvenidas y valoradas.

## 📋 Tabla de Contenidos

- [Código de Conducta](#código-de-conducta)
- [Cómo Contribuir](#cómo-contribuir)
- [Tipos de Contribuciones](#tipos-de-contribuciones)
- [Proceso de Desarrollo](#proceso-de-desarrollo)
- [Estándares de Código](#estándares-de-código)
- [Reportar Bugs](#reportar-bugs)
- [Solicitar Características](#solicitar-características)
- [Pull Requests](#pull-requests)
- [Configuración del Entorno de Desarrollo](#configuración-del-entorno-de-desarrollo)

## 📜 Código de Conducta

Este proyecto se adhiere al [Contributor Covenant](https://www.contributor-covenant.org/). Al participar, se espera que mantengas este código de conducta.

### Nuestros Valores
- **Respeto**: Trata a todos con respeto y profesionalismo
- **Inclusión**: Fomentamos un ambiente inclusivo y diverso
- **Colaboración**: Trabajamos juntos para mejorar el proyecto
- **Aprendizaje**: Valoramos el aprendizaje mutuo y el crecimiento

## 🚀 Cómo Contribuir

### 1. Fork del Proyecto
```bash
# Fork en GitHub, luego clona tu fork
git clone https://github.com/TU_USUARIO/analisis-sentimientos-mejorado.git
cd analisis-sentimientos-mejorado
```

### 2. Configura el Remoto Original
```bash
git remote add upstream https://github.com/Edwin1719/analisis-sentimientos-mejorado.git
```

### 3. Crea una Branch
```bash
git checkout -b feature/nueva-caracteristica
# o
git checkout -b fix/correccion-bug
```

### 4. Realiza tus Cambios
- Escribe código limpio y bien documentado
- Añade tests si es necesario
- Actualiza la documentación

### 5. Commit y Push
```bash
git add .
git commit -m "feat: añadir nueva característica X"
git push origin feature/nueva-caracteristica
```

### 6. Crea un Pull Request
Abre un PR desde tu fork hacia la rama `main` del repositorio original.

## 🎯 Tipos de Contribuciones

### 🐛 Corrección de Bugs
- Identifica y corrige errores en el código
- Mejora el manejo de excepciones
- Optimiza el rendimiento

### ✨ Nuevas Características
- Añade nuevos métodos de análisis de sentimientos
- Mejora la interfaz de usuario
- Implementa nuevas funcionalidades

### 📖 Documentación
- Mejora el README
- Añade ejemplos de uso
- Traduce documentación

### 🧪 Tests
- Añade tests unitarios
- Mejora la cobertura de tests
- Crea tests de integración

### 🎨 Mejoras de UI/UX
- Mejora el diseño de Streamlit
- Añade visualizaciones
- Optimiza la experiencia del usuario

## 🔧 Proceso de Desarrollo

### Configuración del Entorno
```bash
# Crear entorno virtual
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate

# Instalar dependencias de desarrollo
pip install -r requirements.txt
pip install -e ".[dev]"  # Instala el paquete en modo desarrollo

# Instalar pre-commit hooks (opcional)
pre-commit install
```

### Estructura de Branches
- `main`: Rama principal estable
- `develop`: Rama de desarrollo (próximas características)
- `feature/*`: Nuevas características
- `fix/*`: Correcciones de bugs
- `docs/*`: Mejoras de documentación

### Workflow de Desarrollo
1. **Actualiza tu fork**
   ```bash
   git checkout main
   git pull upstream main
   git push origin main
   ```

2. **Crea tu branch**
   ```bash
   git checkout -b feature/mi-nueva-caracteristica
   ```

3. **Desarrolla y testea**
   ```bash
   # Ejecuta tests
   pytest tests/
   
   # Verifica el código
   flake8 .
   black .
   ```

4. **Commit con mensajes descriptivos**
   ```bash
   git commit -m "feat: añadir análisis de emociones detallado"
   ```

## 📏 Estándares de Código

### Estilo de Código
- **Formatting**: Usamos [Black](https://black.readthedocs.io/) para formateo automático
- **Linting**: [Flake8](https://flake8.pycqa.org/) para verificación de estilo
- **Type Hints**: Usa type hints cuando sea posible
- **Docstrings**: Usa docstrings estilo Google

### Ejemplo de Función Bien Documentada
```python
def analizar_sentimiento(texto: str, metodo: str = "vader") -> Dict[str, Any]:
    """
    Analiza el sentimiento de un texto usando el método especificado.
    
    Args:
        texto (str): El texto a analizar
        metodo (str): Método de análisis ('vader', 'textblob', 'bert')
        
    Returns:
        Dict[str, Any]: Resultado del análisis con sentimiento y confianza
        
    Raises:
        ValueError: Si el método no es válido
        
    Example:
        >>> resultado = analizar_sentimiento("Me gusta este producto", "vader")
        >>> print(resultado['sentimiento'])
        'Positivo'
    """
    # Implementación aquí
    pass
```

### Convenciones de Naming
- **Variables**: `snake_case`
- **Funciones**: `snake_case`
- **Clases**: `PascalCase`
- **Constantes**: `UPPER_SNAKE_CASE`
- **Archivos**: `snake_case.py`

### Mensajes de Commit
Usa [Conventional Commits](https://www.conventionalcommits.org/):

```bash
feat: añadir soporte para análisis en francés
fix: corregir error en carga de modelo BERT
docs: actualizar guía de instalación
style: formatear código con black
refactor: reestructurar clase de análisis
test: añadir tests para consenso de sentimientos
chore: actualizar dependencias
```

## 🐛 Reportar Bugs

### Antes de Reportar
1. Busca en [issues existentes](https://github.com/Edwin1719/analisis-sentimientos-mejorado/issues)
2. Reproduce el bug en la última versión
3. Verifica que no sea un problema de configuración

### Template de Bug Report
```markdown
**Descripción del Bug**
Descripción clara y concisa del problema.

**Pasos para Reproducir**
1. Ve a '...'
2. Haz clic en '...'
3. Desplázate hacia abajo hasta '...'
4. Ve el error

**Comportamiento Esperado**
Descripción clara de lo que esperabas que pasara.

**Screenshots**
Si aplica, añade screenshots para explicar el problema.

**Información del Sistema:**
- OS: [ej. Windows 10, macOS, Ubuntu 20.04]
- Python: [ej. 3.9.7]
- Streamlit: [ej. 1.32.0]
- Navegador: [ej. Chrome 91, Firefox 89]

**Contexto Adicional**
Cualquier otra información relevante sobre el problema.
```

## 💡 Solicitar Características

### Template de Feature Request
```markdown
**¿Tu solicitud está relacionada con un problema?**
Descripción clara del problema. Ej. Me frustra cuando [...]

**Describe la solución que te gustaría**
Descripción clara de lo que quieres que pase.

**Describe alternativas que hayas considerado**
Descripción de soluciones o características alternativas.

**Contexto adicional**
Cualquier otra información o screenshots sobre la solicitud.
```

## 🔍 Pull Requests

### Checklist antes de enviar PR
- [ ] He leído la guía de contribución
- [ ] Mi código sigue el estilo del proyecto
- [ ] He realizado una auto-revisión de mi código
- [ ] He comentado mi código, especialmente en áreas difíciles
- [ ] He hecho cambios correspondientes en la documentación
- [ ] Mis cambios no generan nuevas advertencias
- [ ] He añadido tests que prueban que mi fix es efectivo o que mi característica funciona
- [ ] Tests nuevos y existentes pasan localmente
- [ ] Cualquier cambio dependiente ha sido merged y publicado

### Template de PR
```markdown
## Descripción
Breve descripción de los cambios realizados.

## Tipo de cambio
- [ ] Bug fix (cambio que corrige un problema)
- [ ] Nueva característica (cambio que añade funcionalidad)
- [ ] Breaking change (fix o característica que causaría que funcionalidad existente no funcione como se esperaba)
- [ ] Esta actualización requiere una actualización de documentación

## ¿Cómo se ha probado?
Describe las pruebas que ejecutaste para verificar tus cambios.

## Checklist:
- [ ] Mi código sigue las guías de estilo de este proyecto
- [ ] He realizado una auto-revisión de mi propio código
- [ ] He comentado mi código, particularmente en áreas difíciles de entender
- [ ] He hecho cambios correspondientes a la documentación
- [ ] Mis cambios no generan nuevas advertencias
- [ ] He añadido tests que prueban que mi fix es efectivo o que mi característica funciona
- [ ] Tests nuevos y existentes pasan localmente con mis cambios
```

## 🧪 Tests

### Ejecutar Tests
```bash
# Todos los tests
pytest

# Tests con cobertura
pytest --cov=.

# Tests específicos
pytest tests/test_sentiment_analysis.py

# Tests en modo verbose
pytest -v
```

### Escribir Tests
```python
import pytest
from App_Mejorado import AnalisisSentimientosMejorado

class TestAnalisisSentimientos:
    def test_vader_sentiment_positive(self):
        """Test que VADER detecta sentimiento positivo correctamente."""
        analyzer = AnalisisSentimientosMejorado({'vader': SentimentIntensityAnalyzer()}, ['VADER'])
        resultado = analyzer.vader_sentiment("Me encanta este producto")
        assert resultado['sentimiento'] == 'Positivo'
        assert resultado['confianza'] > 0.5
```

## 🎯 Áreas que Necesitan Contribución

### Prioridad Alta
- [ ] Tests unitarios para todos los métodos
- [ ] Soporte para más idiomas
- [ ] Optimización de rendimiento
- [ ] Documentación de API

### Prioridad Media
- [ ] Interfaz web mejorada
- [ ] Exportación a más formatos
- [ ] Análisis de emociones específicas
- [ ] Integración con APIs externas

### Prioridad Baja
- [ ] Temas personalizables
- [ ] Modo offline completo
- [ ] Análisis histórico

## 📞 Contacto

Si tienes preguntas sobre cómo contribuir:

- 📧 **Email**: egqa1975@gmail.com
- 🔗 **LinkedIn**: [Edwin Quintero](https://www.linkedin.com/in/edwinquintero0329/)
- 🐱 **GitHub Issues**: [Crear Issue](https://github.com/Edwin1719/analisis-sentimientos-mejorado/issues/new)
- 💬 **Discussions**: [GitHub Discussions](https://github.com/Edwin1719/analisis-sentimientos-mejorado/discussions)

## 🙏 Reconocimientos

Todos los contribuidores serán reconocidos en:
- README.md del proyecto
- Archivo CONTRIBUTORS.md
- Notas de release cuando aplique

¡Gracias por hacer que este proyecto sea mejor! 🚀