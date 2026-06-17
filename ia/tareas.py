"""
Módulo de Asistente de Tareas
Gestiona y ejecuta tareas automáticas
"""

from datetime import datetime, timedelta
from loguru import logger
from .config import Config

class AsistenteTareas:
    """
    Asistente que gestiona y ejecuta tareas
    """
    
    def __init__(self):
        """Inicializa el asistente de tareas"""
        self.config = Config()
        self.tareas = []
        self.tareas_completadas = []
        logger.info("⚙️ Asistente de Tareas inicializado")
    
    def mostrar_menu(self):
        """Muestra el menú del asistente de tareas"""
        while True:
            print("\n" + "="*60)
            print("⚙️  ASISTENTE DE TAREAS")
            print("="*60)
            print("1. ➕ Crear nueva tarea")
            print("2. 📋 Ver tareas pendientes")
            print("3. ✅ Marcar tarea como completada")
            print("4. 🗑️  Eliminar tarea")
            print("5. 📊 Ver estadísticas")
            print("6. 🔄 Ejecutar todas las tareas")
            print("7. 🚪 Volver atrás")
            print("="*60)
            
            opcion = input("\n👉 Selecciona una opción (1-7): ").strip()
            
            if opcion == "1":
                self.crear_tarea()
            elif opcion == "2":
                self.listar_tareas()
            elif opcion == "3":
                self.completar_tarea()
            elif opcion == "4":
                self.eliminar_tarea()
            elif opcion == "5":
                self.mostrar_estadisticas()
            elif opcion == "6":
                self.ejecutar_todas()
            elif opcion == "7":
                break
            else:
                print("❌ Opción no válida")
    
    def crear_tarea(self):
        """Crea una nueva tarea"""
        print("\n📝 CREAR NUEVA TAREA")
        
        titulo = input("Título de la tarea: ").strip()
        descripcion = input("Descripción (opcional): ").strip()
        prioridad = input("Prioridad (baja/media/alta) [media]: ").strip().lower() or "media"
        
        tarea = {
            "id": len(self.tareas) + 1,
            "titulo": titulo,
            "descripcion": descripcion,
            "prioridad": prioridad,
            "estado": "pendiente",
            "creada": datetime.now(),
            "completada": None
        }
        
        self.tareas.append(tarea)
        logger.info(f"✅ Tarea creada: {titulo}")
        print(f"\n✅ Tarea '{titulo}' creada exitosamente (ID: {tarea['id']})")
    
    def listar_tareas(self):
        """Lista todas las tareas pendientes"""
        if not self.tareas:
            print("\n✅ No hay tareas pendientes")
            return
        
        print("\n" + "="*60)
        print("📋 TAREAS PENDIENTES")
        print("="*60)
        
        for tarea in self.tareas:
            if tarea["estado"] == "pendiente":
                icono_prioridad = {"baja": "🟢", "media": "🟡", "alta": "🔴"}.get(tarea["prioridad"], "⚪")
                print(f"\n{icono_prioridad} ID: {tarea['id']} | {tarea['titulo']}")
                if tarea["descripcion"]:
                    print(f"   Descripción: {tarea['descripcion']}")
                print(f"   Prioridad: {tarea['prioridad'].upper()}")
                print(f"   Creada: {tarea['creada'].strftime('%Y-%m-%d %H:%M')}")
        
        print("\n" + "="*60)
    
    def completar_tarea(self):
        """Marca una tarea como completada"""
        self.listar_tareas()
        
        try:
            tarea_id = int(input("\n🔍 ID de la tarea a completar: "))
            
            for tarea in self.tareas:
                if tarea["id"] == tarea_id:
                    tarea["estado"] = "completada"
                    tarea["completada"] = datetime.now()
                    self.tareas_completadas.append(tarea)
                    print(f"\n✅ Tarea '{tarea['titulo']}' completada")
                    logger.info(f"Tarea completada: {tarea['titulo']}")
                    return
            
            print("❌ Tarea no encontrada")
        except ValueError:
            print("❌ ID inválido")
    
    def eliminar_tarea(self):
        """Elimina una tarea"""
        self.listar_tareas()
        
        try:
            tarea_id = int(input("\n🗑️  ID de la tarea a eliminar: "))
            
            self.tareas = [t for t in self.tareas if t["id"] != tarea_id]
            print("✅ Tarea eliminada")
            logger.info(f"Tarea eliminada: ID {tarea_id}")
        except ValueError:
            print("❌ ID inválido")
    
    def mostrar_estadisticas(self):
        """Muestra estadísticas de tareas"""
        total = len(self.tareas)
        pendientes = len([t for t in self.tareas if t["estado"] == "pendiente"])
        completadas = len(self.tareas_completadas)
        
        print("\n" + "="*60)
        print("📊 ESTADÍSTICAS")
        print("="*60)
        print(f"📌 Total de tareas: {total}")
        print(f"⏳ Tareas pendientes: {pendientes}")
        print(f"✅ Tareas completadas: {completadas}")
        if total > 0:
            porcentaje = (completadas / (completadas + pendientes) * 100) if (completadas + pendientes) > 0 else 0
            print(f"📈 Progreso: {porcentaje:.1f}%")
        print("="*60)
    
    def ejecutar_todas(self):
        """Ejecuta todas las tareas pendientes"""
        tareas_pendientes = [t for t in self.tareas if t["estado"] == "pendiente"]
        
        if not tareas_pendientes:
            print("\n✅ No hay tareas pendientes para ejecutar")
            return
        
        print("\n🚀 EJECUTANDO TAREAS...\n")
        
        for tarea in tareas_pendientes:
            print(f"⏳ Ejecutando: {tarea['titulo']}...")
            # Simular ejecución
            logger.info(f"Ejecutando tarea: {tarea['titulo']}")
            print(f"✅ Completada: {tarea['titulo']}\n")
            tarea["estado"] = "completada"
            tarea["completada"] = datetime.now()
        
        print(f"🎉 Se completaron {len(tareas_pendientes)} tareas")
