pipeline {
  agent any
  stages {
    stage('Build') {
      steps {
	echo 'ETAPA 1: BUILD'
        echo 'Build: validando el proyecto'
        sh 'python3 -m py_compile hola.py'
      }
    }
    stage('Test') {
      steps {
	echo 'ETAPA 2: TEST'
        echo 'Test: ejecutando pruebas unitarias'
        sh 'python3 -m unittest discover -v'
      }
    }
    stage('Deploy') {
      steps {
	echo 'ETAPA 3: DEPLOY'
        echo 'Deploy: entorno de prueba (simulado)'
        sh 'mkdir -p deploy && cp hola.py deploy/ && python3 deploy/hola.py'
      }
    }
  }
  
  post{
    success{
      echo 'PIPELINE COMPLETADO CORRECTAMENTE'
    }

    failure{
      echo 'ERROR EN LA EJECUCION DEL PIPELINE'
    }
  }
}
