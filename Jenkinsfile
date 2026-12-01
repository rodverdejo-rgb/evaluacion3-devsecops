pipeline {
    agent any

    stages {
        stage('1. Construccion (Build)') {
            steps {
                echo 'Construyendo imagen Docker de la aplicacion...'
                sh 'docker build -t app-devsecops:latest .'
            }
        }

        stage('2. Despliegue Temporal para Pruebas') {
            steps {
                echo 'Levantando contenedor para escaneo de seguridad...'
                sh 'docker rm -f app-test || true'
                sh 'docker run -d --name app-test -p 5000:5000 app-devsecops:latest'
                sh 'sleep 5'
            }
        }

        stage('3. Pruebas de Seguridad (OWASP ZAP)') {
            steps {
                echo 'Ejecutando escaneo automatizado con OWASP ZAP...'
                sh 'docker run --rm --network host ghcr.io/zaproxy/zaproxy:stable zap-baseline.py -t http://127.0.0.1:5000 || true'
            }
        }

        stage('4. Despliegue a Produccion') {
            steps {
                echo 'Desplegando aplicacion en entorno de produccion...'
                sh 'docker rm -f app-test || true'
                sh 'docker rm -f app-produccion || true'
                sh 'docker run -d --name app-produccion --restart unless-stopped -p 5000:5000 app-devsecops:latest'
            }
        }
    }
}
