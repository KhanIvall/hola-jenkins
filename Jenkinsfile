pipeline {
  agent any
  stages {
    stage('Build') {
      steps {
        sh '''
          python3 -m venv .venv
          . .venv/bin/activate
          pip install -r requirements.txt
          python -m py_compile app.py hola.py
        '''
      }
    }
    stage('Test') {
      steps {
        sh '. .venv/bin/activate && python -m unittest discover -v'
      }
    }
    stage('Analyze') {
      steps {
        script {
          def scannerHome = tool 'sonar-scanner'
          withSonarQubeEnv('sonarqube') {
            sh "${scannerHome}/bin/sonar-scanner"
          }
        }
      }
    }
    stage('Security Test') {
      steps {
        sh 'mkdir -p reportes-seguridad'
        withCredentials([string(credentialsId: 'nvd-api-key', variable: 'NVD_API_KEY')]) {
          dependencyCheck odcInstallation: 'dependency-check',
            additionalArguments: '--scan requirements.txt --enableExperimental --format HTML --format XML --out reportes-seguridad --nvdApiKey ' + env.NVD_API_KEY
        }
        dependencyCheckPublisher pattern: 'reportes-seguridad/dependency-check-report.xml'
        sh '''
          . .venv/bin/activate
          FLASK_APP=app.py nohup flask run --host 0.0.0.0 --port 5000 > flask-zap.log 2>&1 &
          sleep 5
          docker rm -f zap || true
          docker run --name zap --network devsecops -u root ghcr.io/zaproxy/zaproxy:stable \
            bash -c "mkdir -p /zap/wrk && zap-baseline.py -t 'http://jenkins:5000/hello?name=TEST' -r zap-report.html -I"
          docker cp zap:/zap/wrk/zap-report.html reportes-seguridad/zap-report.html
          docker rm zap
          pkill -f "flask run" || true
        '''
	        
	sh '''
          . .venv/bin/activate
          pip install pip-audit
          pip-audit -r requirements.txt -f markdown -o reportes-seguridad/pip-audit-report.md || true
          pip-audit -r requirements.txt || true
        '''
      }
    }
    stage('Deploy') {
      steps {
        sh '''
          . .venv/bin/activate
          pkill -f "flask run" || true
          JENKINS_NODE_COOKIE=dontKillMe BUILD_ID=dontKillMe FLASK_APP=app.py nohup flask run --host 0.0.0.0 --port 5000 > flask.log 2>&1 &
          sleep 3
          curl -s "http://localhost:5000/hello?name=TEST"
        '''
      }
    }
  }
  post {
    always {
      archiveArtifacts artifacts: 'reportes-seguridad/*', allowEmptyArchive: true
    }
  }
}
