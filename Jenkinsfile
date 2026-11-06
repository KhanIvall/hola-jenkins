pipeline {
  agent any
  stages {
    stages('Build') {
      steps {
        echo 'Build: validando el proyecto'
        sh 'python3 -m py_compile hola.py'
      }
    }
    stage('Test') {
      steps {
        echo 'Test: ejecutando el script'
        sh 'python3 hola.py'
      }
    }
    stage('Deploy') {
      steps {
        echo 'Deploy: entorno de prueba (simulado)'
        sh 'mkdir -p deploy && cp hola.py deploy/ && ls -la deploy'
      }
    }
  }
}
