
pipeline {
    agent any

    options {
        timestamps()
        disableConcurrentBuilds()
        skipDefaultCheckout()
        timeout(time: 15, unit: 'MINUTES')
        buildDiscarder(logRotator(numToKeepStr: '10'))
    }

    triggers {
        pollSCM('* * * * *')
    }

    environment {
        VENV = '.venv'
        APP_URL = 'http://127.0.0.1:5001'
    }

    stages {

        stage('Checkout') {
            steps {
                deleteDir()
                checkout scm
            }
        }

        stage('Environment Validation') {
            steps {
                sh '''
                    python3 --version
                    git --version
                '''
            }
        }

        stage('Install Dependencies') {
            steps {
                sh '''
                    python3 -m venv $VENV
                    $VENV/bin/python -m pip install --upgrade pip
                    $VENV/bin/python -m pip install -r requirements.txt
                '''
            }
        }

        stage('Code Validation') {
            steps {
                sh '''
                    $VENV/bin/python -m compileall app.py tests scripts
                '''
            }
        }

        stage('Automated Tests') {
            steps {
                sh '''
                    mkdir -p reports
                    $VENV/bin/python -m pytest -v \
                        --junitxml=reports/test-results.xml
                '''
            }

            post {
                always {
                    junit 'reports/test-results.xml'
                }
            }
        }

        stage('Smoke Test') {
            steps {
                sh '''
                    export DATABASE_PATH="$WORKSPACE/data/smoke.db"

                    $VENV/bin/gunicorn \
                        --bind 127.0.0.1:5001 \
                        "app:create_app()" > smoke.log 2>&1 &

                    APP_PID=$!

                    trap 'kill "$APP_PID" 2>/dev/null || true' EXIT

                    $VENV/bin/python scripts/smoke_test.py
                '''
            }
        }

        stage('Package Application') {
            steps {
                sh '''
                    mkdir -p dist

                    tar -czf dist/incident-tracker-${BUILD_NUMBER}.tar.gz \
                        app.py requirements.txt tests scripts Jenkinsfile README.md
                '''

                archiveArtifacts artifacts: 'dist/*.tar.gz',
                                 fingerprint: true
            }
        }
    }

    post {
        success {
            echo 'SUCCESS: All pipeline stages completed.'
        }

        failure {
            echo 'FAILURE: Check the console output and test reports.'
            archiveArtifacts artifacts: 'smoke.log',
                             allowEmptyArchive: true
        }

        always {
            echo 'Pipeline execution completed.'
        }
    }
}
