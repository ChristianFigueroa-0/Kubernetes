# Kubernetes
Esta actividad trata sobre Kubernetes y cómo desplegar una aplicación resiliente (tolerante a fallos) usando manifiestos YAML, réplicas y health checks (liveness y readiness probes).

# Kubernetes: Orquestación de Contenedores y Tolerancia a Fallas

Este proyecto forma parte de la materia **Computación Tolerante a Fallas** y demuestra cómo desplegar una aplicación resiliente en **Kubernetes** utilizando réplicas, balanceo de carga y sondas de salud (*Health Checks*) para lograr autorecuperación (*Self-Healing*).

## ¿Qué es Kubernetes?

**Kubernetes (K8s)** es una plataforma de código abierto para automatizar el despliegue, el escalado y la gestión de aplicaciones en contenedores (como Docker). Permite administrar clústeres de servidores como una sola unidad lógica, garantizando que las aplicaciones se mantengan disponibles incluso si ocurren fallos de hardware o de software.

### Características clave para la Tolerancia a Fallas:
* **Autorecuperación (*Self-Healing*):** Si un contenedor o *Pod* falla, deja de responder o se cierra inesperadamente, Kubernetes lo detecta y lo reinicia o reemplaza automáticamente.
* **Alta Disponibilidad y Réplicas (`replicas`):** Permite ejecutar múltiples copias idénticas de una aplicación distribuidas entre distintos nodos del clúster.
* **Balanceo de Carga (`Service`):** Distribuye el tráfico de red únicamente hacia los contenedores que están saludables.
* **Sondas de Salud (`livenessProbe` y `readinessProbe`):** Permiten a Kubernetes verificar continuamente si la aplicación está viva y lista para recibir peticiones.

## Descripción del Ejemplo Implementado

El proyecto contiene una aplicación web con endpoints de monitoreo (`app.py`) junto con su configuración declarativa de Kubernetes (`deployment.yaml`):

1. **`app.py` (Aplicación Resiliente):** Un microservicio web ligero que expone:
   * `/`: Responde con el estado activo y el nombre del *Pod* que atendió la petición.
   * `/health`: Endpoint de monitoreo utilizado por Kubernetes para comprobar la salud del contenedor.
   * `/crash`: Simula un fallo crítico interno para demostrar cómo Kubernetes detecta el error y reinicia el *Pod* afectado sin interrumpir el servicio global.
2. **`deployment.yaml` (Manifiesto de Kubernetes):**
   * Configura **3 réplicas** de la aplicación para garantizar disponibilidad continua.
   * Define una **`livenessProbe`** que consulta `/health` cada 5 segundos; si falla, Kubernetes reinicia el contenedor automáticamente.
   * Define un **`Service`** tipo `LoadBalancer` que reparte las peticiones entre los *Pods* saludables.

## Cómo desplegar y probar el ejemplo

1. Construye la imagen Docker de la aplicación:
   `docker build -t app-resiliente-k8s:1.0 .`
2. Aplica el manifiesto en tu clúster local (Minikube, Kind o Docker Desktop):
   `kubectl apply -f deployment.yaml`
3. Verifica que las 3 réplicas estén corriendo:
   `kubectl get pods`
4. Simula la caída de un contenedor eliminando un *Pod* (`kubectl delete pod <nombre-del-pod>`) y observa cómo Kubernetes levanta uno nuevo de inmediato para mantener las 3 réplicas activas.
