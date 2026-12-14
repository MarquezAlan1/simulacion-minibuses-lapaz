# Simulación Basada en Agentes de la Congestión Vehicular por Paradas Informales de Minibuses (Centro de La Paz)

**Universidad Católica Boliviana "San Pablo"** — Facultad de Ingeniería — Carrera de Ingeniería de Sistemas  
**Asignatura:** Modelado, Dinámica de Sistemas y Simulación (`SIS-216`)  
**Estudiante:** Alan Ivan Marquez Ancasi  
**Fecha de defensa:** 14 de diciembre de 2026

## Descripción del Proyecto
Modelo Basado en Agentes (ABM) desarrollado en **NetLogo 7.0.4** bajo el **Protocolo ODD** para analizar cómo las paradas informales de minibuses (57,1 % de participación modal y capacidad de 14 pasajeros según referencias de movilidad urbana de La Paz) afectan la velocidad promedio, el tiempo de cruce en un corredor de 1 km (100 × 2 celdas), el flujo vehicular horario y el porcentaje de vehículos detenidos, evaluando como mejora el uso de **4 bahías / paradas fijas cada 250 m**.

## Contenido del Repositorio
- `informe_final_SIS216.pdf`: Documento técnico completo con Introducción, Datos, Protocolo ODD, Validación Estadística, Escenarios, Mejoras y Conclusiones.
- `corredor_lapaz.nlogo`: Modelo de simulación en NetLogo 7.0.4 y configuración experimental de *BehaviorSpace*.
- `data/experimento_lapaz.csv`: Resultados tabulados de las corridas experimentales (`N = 20` réplicas por combinación).
- `analisis_proyecto.py`: Script en Python (`pandas`, `numpy`, `scipy`, `matplotlib`) para validación estadística, prueba *t*, métricas por escenario y generación de gráficas.
- `img/`: Gráficas comparativas y capturas de ejecución en NetLogo.

## Cómo Ejecutar
1. **Simulación en NetLogo:** Abre `corredor_lapaz.nlogo` en NetLogo 7.0.4, presiona `setup` y luego `go`. Alterna `modo_paradas_fijas?` (`Off` / `On`) y ajusta `prob_parada_informal` o `total_vehiculos`.
2. **Análisis estadístico en Python:**
   ```bash
   python3 analisis_proyecto.py

## Video defensa 
- https://drive.google.com/file/d/1RyE1ihYWqesJeW3-Aw7juyWsgse4iisG/view?usp=drive_link
