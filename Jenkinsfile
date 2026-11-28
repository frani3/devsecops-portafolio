pipeline {
    agent any
    stages {
        stage('Build') {
            steps {
                sh 'python3 -m venv venv'
                sh '. venv/bin/activate && pip install -r requirements.txt'
            }
        }
        stage('Test') {
            steps {
                sh '. venv/bin/activate && python -m pytest -v'
            }
        }
        stage('Deploy') {
            steps {
                sh 'pkill -f "python app.py" || true'
                sh """. venv/bin/activate
                      JENKINS_NODE_COOKIE=dontKillMe nohup python app.py > app.log 2>&1 &
                      sleep 5
                      curl -s "http://localhost:5000/hello?name=TEST" """
            }
        }
    }
}
